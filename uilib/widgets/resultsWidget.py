from PyQt6.QtWidgets import (
    QFileDialog,
    QWidget,
    QHeaderView,
    QLabel,
    QMessageBox,
    QPushButton,
    QSlider,
    QTableWidgetItem,
    QVBoxLayout,
)
from PyQt6.QtCore import Qt
from pathlib import Path
import numpy as np

import motorlib
from motorlib.matlab import buildMatlabScript, matlabFunctionName
from motorlib.simResult import singleValueChannels, multiValueChannels, alertLevelNames, alertTypeNames
from motorlib.constants import standardGravity

from .grainImageWidget import GrainImageWidget
from .motorCrossSectionWidget import MotorCrossSectionWidget

from ..views.ResultsWidget_ui import Ui_ResultsWidget

class ResultsWidget(QWidget):
    # These channels are extracted from the simResult and put into the grain table in this order that should match
    # the labels in the .ui file
    grainTableFields = ('mass', 'massFlow', 'massFlux', 'web')

    def __init__(self, parent):
        super().__init__(parent)
        self.ui = Ui_ResultsWidget()
        self.ui.setupUi(self)
        self.preferences = None
        self.simResult = None
        self.cachedChecks = None

        excludes = ['kn', 'pressure', 'force', 'mass', 'massFlow', 'massFlux', 'exitPressure', 'dThroat', 'volumeLoading', 'machNumber']
        self.ui.channelSelectorX.setupChecks(False, default='time', exclude=excludes)
        self.ui.channelSelectorX.setTitle('X Axis')
        self.ui.channelSelectorY.setupChecks(True, default=['kn', 'pressure', 'force'], exclude=['time'])
        self.ui.channelSelectorY.setTitle('Y Axis')
        self.ui.channelSelectorX.checksChanged.connect(self.xSelectionChanged)
        self.ui.channelSelectorY.checksChanged.connect(self.drawGraphs)
        self.ui.grainSelector.checksChanged.connect(self.drawGraphs)
        self.exportGraphButton = QPushButton("Export Displayed Curves (.m)")
        graphControlsLayout = self.ui.scrollAreaWidgetContents.layout()
        graphControlsLayout.insertWidget(
            graphControlsLayout.count() - 1,
            self.exportGraphButton,
        )
        self.exportGraphButton.setEnabled(False)
        self.exportGraphButton.clicked.connect(self.exportDisplayedCurves)

        self.ui.horizontalSliderTime.valueChanged.connect(self.updateGrainTab)
        self.ui.tableWidgetGrains.setRowHeight(0, 128)

        self.crossSectionTab = QWidget()
        crossSectionLayout = QVBoxLayout(self.crossSectionTab)
        self.crossSectionWidget = MotorCrossSectionWidget(
            self.crossSectionTab
        )
        crossSectionLayout.addWidget(self.crossSectionWidget)
        self.crossSectionSlider = QSlider(Qt.Orientation.Horizontal)
        crossSectionLayout.addWidget(self.crossSectionSlider)
        self.crossSectionSlider.valueChanged.connect(
            self.ui.horizontalSliderTime.setValue
        )
        self.ui.horizontalSliderTime.valueChanged.connect(
            self.crossSectionSlider.setValue
        )
        self.ui.tabWidget.insertTab(
            self.ui.tabWidget.indexOf(self.ui.tabAlerts),
            self.crossSectionTab,
            "Longitudinal Section",
        )

        header = self.ui.tableWidgetAlerts.horizontalHeader()
        header.setSectionResizeMode(0, QHeaderView.ResizeMode.ResizeToContents)
        header.setSectionResizeMode(1, QHeaderView.ResizeMode.ResizeToContents)
        header.setSectionResizeMode(2, QHeaderView.ResizeMode.ResizeToContents)
        header.setSectionResizeMode(3, QHeaderView.ResizeMode.Stretch)

        self.grainImageWidgets = []
        self.grainImages = []
        self.grainLabels = []

    def setPreferences(self, pref):
        self.preferences = pref
        self.ui.widgetGraph.setPreferences(pref)

    def setupGrainChecks(self, numGrains, restoreCachedChecks):
        self.ui.grainSelector.resetChecks()
        self.ui.grainSelector.setupChecks(numGrains, True)
        if restoreCachedChecks and self.cachedChecks is not None and len(self.cachedChecks) > 0 and max(self.cachedChecks or []) < self.ui.grainSelector.getNumberChecks():
            self.ui.grainSelector.setChecks(self.cachedChecks)
        else:
            self.cachedChecks = None

    def showData(self, simResult):
        self.simResult = simResult
        self.exportGraphButton.setEnabled(True)

        self.setupGrainChecks(len(simResult.motor.grains), True)

        self.drawGraphs()

        self.cleanupGrainTab()
        self.ui.horizontalSliderTime.setMaximum(len(simResult.channels['time'].getData()) - 1)
        self.crossSectionSlider.setMaximum(
            len(simResult.channels['time'].getData()) - 1
        )
        self.ui.tableWidgetGrains.setColumnCount(len(simResult.motor.grains))
        for _ in range(len(self.grainImageWidgets)):
            del self.grainImageWidgets[-1]
        for gid, grain in enumerate(simResult.motor.grains):
            self.grainImageWidgets.append(GrainImageWidget())
            self.grainLabels.append({})
            self.ui.tableWidgetGrains.setCellWidget(0, gid, self.grainImageWidgets[-1])
            if isinstance(grain, motorlib.grain.PerforatedGrain):
                self.grainImages.append(grain.getRegressionData(128, coreBlack=False)[1])
            else:
                self.grainImages.append(None)
            for fid, field in enumerate(self.grainTableFields):
                self.grainLabels[gid][field] = QLabel(field)
                self.ui.tableWidgetGrains.setCellWidget(1 + fid, gid, self.grainLabels[gid][field])
        self.updateGrainTab()

        self.ui.tableWidgetAlerts.setRowCount(0) # Clear the table
        self.ui.tableWidgetAlerts.setRowCount(len(simResult.alerts))
        for row, alert in enumerate(simResult.alerts):
            self.ui.tableWidgetAlerts.setItem(row, 0, QTableWidgetItem(alertLevelNames[alert.level]))
            self.ui.tableWidgetAlerts.setItem(row, 1, QTableWidgetItem(alertTypeNames[alert.type]))
            self.ui.tableWidgetAlerts.setItem(row, 2, QTableWidgetItem(alert.location))
            self.ui.tableWidgetAlerts.setItem(row, 3, QTableWidgetItem(alert.description))

    def xSelectionChanged(self):
        if self.ui.channelSelectorX.getSelectedChannels()[0] in multiValueChannels:
            self.ui.channelSelectorY.unselect(singleValueChannels)
            self.ui.channelSelectorY.toggleEnabled(singleValueChannels, False)
        else:
            self.ui.channelSelectorY.toggleEnabled(singleValueChannels, True)
        self.drawGraphs()

    def drawGraphs(self):
        if self.simResult is None:
            return
        xCheck = self.ui.channelSelectorX.getSelectedChannels()[0]
        yChecks = self.ui.channelSelectorY.getSelectedChannels()
        grains = self.ui.grainSelector.getSelectedGrains()
        self.ui.widgetGraph.showData(self.simResult, xCheck, yChecks, grains)

    def exportDisplayedCurves(self):
        if self.simResult is None:
            return
        xChannel = self.ui.channelSelectorX.getSelectedChannels()[0]
        yChannels = self.ui.channelSelectorY.getSelectedChannels()
        grains = self.ui.grainSelector.getSelectedGrains()
        xLabel, series = self.ui.widgetGraph.getPlotSeries(
            self.simResult, xChannel, yChannels, grains
        )
        if not series:
            QMessageBox.warning(
                self,
                "Export displayed curves",
                "Select at least one curve to export.",
            )
            return

        defaultName = matlabFunctionName(
            self.simResult.getDesignation().lower() + "_curves"
        )
        path = QFileDialog.getSaveFileName(
            self,
            "Export Displayed Curves",
            defaultName + ".m",
            "MATLAB Function (*.m)",
        )[0]
        if not path:
            return
        outputPath = Path(path)
        functionName = matlabFunctionName(outputPath.stem)
        outputPath = outputPath.with_name(functionName + ".m")
        script = buildMatlabScript(
            functionName,
            self.simResult.getFullDesignation(),
            xLabel,
            series,
        )
        try:
            outputPath.write_text(script, encoding="utf-8")
        except OSError as error:
            QMessageBox.critical(
                self,
                "Export failed",
                str(error),
            )

    def updateGrainTab(self):
        if self.simResult is not None:
            index = self.ui.horizontalSliderTime.value()
            regressions = self.simResult.channels[
                'regression'
            ].getPoint(index)
            self.crossSectionWidget.showData(
                self.simResult.motor, regressions
            )
            for gid, grain in enumerate(self.simResult.motor.grains):
                if self.grainImages[gid] is not None:
                    regDist = self.simResult.channels['regression'].getPoint(index)[gid]
                    webRemaining = self.simResult.channels['web'].getPoint(index)[gid]
                    hasWebLeft = webRemaining > self.simResult.motor.config.getProperty('burnoutWebThres')
                    mapDist = regDist / (0.5 * grain.props['diameter'].getValue())
                    image = np.logical_and(self.grainImages[gid] > mapDist, hasWebLeft)
                    self.grainImageWidgets[gid].showImage(image)
                else:
                    self.grainImageWidgets[gid].setText('-')
                self.ui.tableWidgetGrains.horizontalHeader().setSectionResizeMode(gid, QHeaderView.ResizeMode.ResizeToContents)
                for field in self.grainTableFields:
                    fromUnit = self.simResult.channels[field].unit
                    toUnit = self.preferences.getUnit(fromUnit)
                    val = motorlib.units.convert(self.simResult.channels[field].getPoint(index)[gid], fromUnit, toUnit)
                    self.grainLabels[gid][field].setText('{:.3f} {}'.format(val, toUnit))

            currentTime = self.simResult.channels['time'].getPoint(index)
            remainingTime = self.simResult.channels['time'].getLast() - currentTime
            self.ui.labelTimeProgress.setText('{:.3f} s'.format(currentTime))
            self.ui.labelTimeRemaining.setText('{:.3f} s'.format(remainingTime))

            currentImpulse = self.simResult.getImpulse(index)
            remainingImpulse = self.simResult.getImpulse() - currentImpulse
            impUnit = self.preferences.getUnit('Ns')
            self.ui.labelImpulseProgress.setText(motorlib.units.convFormat(currentImpulse, 'Ns', impUnit))
            self.ui.labelImpulseRemaining.setText(motorlib.units.convFormat(remainingImpulse, 'Ns', impUnit))

            currentMass = self.simResult.getPropellantMass(index)
            remainingMass = self.simResult.getPropellantMass() - currentMass
            massUnit = self.preferences.getUnit('kg')
            self.ui.labelMassProgress.setText(motorlib.units.convFormat(remainingMass, 'kg', massUnit))
            self.ui.labelMassRemaining.setText(motorlib.units.convFormat(currentMass, 'kg', massUnit))

            currentISP = self.simResult.getISP(index)
            self.ui.labelISPProgress.setText('{:.3f} s'.format(currentISP))
            if currentMass != 0:
                remainingISP = remainingImpulse / (currentMass * standardGravity)
                self.ui.labelISPRemaining.setText('{:.3f} s'.format(remainingISP))
            else:
                self.ui.labelISPRemaining.setText('-')

    def resetPlot(self):
        self.cachedChecks = self.ui.grainSelector.getSelectedGrains()
        self.simResult = None
        self.exportGraphButton.setEnabled(False)
        self.ui.grainSelector.resetChecks()
        self.ui.widgetGraph.resetPlot()
        self.crossSectionWidget.resetPlot()
        self.cleanupGrainTab()

    def cleanupGrainTab(self):
        self.ui.horizontalSliderTime.setValue(0)
        for _ in range(len(self.grainImageWidgets)):
            del self.grainImageWidgets[-1]
            del self.grainImages[-1]
        self.ui.tableWidgetGrains.setColumnCount(0)
        self.ui.labelTimeProgress.setText('-')
        self.ui.labelTimeRemaining.setText('-')
        self.ui.labelImpulseProgress.setText('-')
        self.ui.labelImpulseRemaining.setText('-')
        self.ui.labelMassProgress.setText('-')
        self.ui.labelMassRemaining.setText('-')
        self.ui.labelISPProgress.setText('-')
        self.ui.labelISPRemaining.setText('-')
