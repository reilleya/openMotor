from PyQt6.QtWidgets import QDialog, QMessageBox, QApplication
from PyQt6.QtCore import pyqtSignal
from ..helpers import FLAGS_NO_ICON
from PyQt6.QtCore import Qt

import motorlib.propellant

from ..views.PropMenu_ui import Ui_PropellantDialog
from ..logger import logger
from ..i18n import tr

class PropellantMenu(QDialog):

    propellantEdited = pyqtSignal(dict)
    closed = pyqtSignal()

    def __init__(self, manager):
        QDialog.__init__(self)
        self.ui = Ui_PropellantDialog()
        self.ui.setupUi(self)

        self.manager = manager

        self.setWindowIcon(QApplication.instance().icon)

        self.setupPropList()
        self.ui.listWidgetPropellants.currentItemChanged.connect(self.propSelected)

        self.ui.propEditor.changeApplied.connect(self.propEdited)
        self.ui.propEditor.closed.connect(self.editorClosed)

        self.ui.pushButtonNewPropellant.pressed.connect(self.newPropellant)
        self.ui.pushButtonDelete.pressed.connect(self.deleteProp)
        self.ui.pushButtonEdit.pressed.connect(self.editProp)
        self.ui.pushButtonCopy.pressed.connect(self.copyProp)

        self.ui.listWidgetPropellants.doubleClicked.connect(self.editProp)

        self.ui.propEditor.addButtons()

        self.setupButtons()

        self.editingPropellant = False

    def show(self):
        self.setupButtons()
        super().show()

    def setupButtons(self):
        self.ui.pushButtonEdit.setEnabled(False)
        self.ui.pushButtonDelete.setEnabled(False)
        self.ui.pushButtonCopy.setEnabled(False)

    def setupPropList(self):
        self.ui.listWidgetPropellants.clear()
        self.ui.listWidgetPropellants.addItems(self.manager.getNames())

    def copyProp(self):
        propProperties = self.manager.propellants[self.ui.listWidgetPropellants.currentRow()].getProperties()
        propProperties['name'] = self.manager.getUniquePropellantName('{} (Copy)'.format(propProperties['name']))
        newProp = motorlib.propellant.Propellant(propProperties)
        self.addNewPropellantAndEdit(newProp)

    def newPropellant(self):
        newProp = motorlib.propellant.Propellant()
        newProp.setProperty('name', self.manager.getUniquePropellantName('New Propellant'))
        newPropTab = motorlib.propellant.PropellantTab()
        newProp.props['tabs'].addTab(newPropTab)
        self.addNewPropellantAndEdit(newProp)

    def addNewPropellantAndEdit(self, newProp):
        self.manager.propellants.append(newProp)
        self.setupPropList()
        self.setupButtons()
        self.manager.savePropellants()
        self.ui.listWidgetPropellants.setCurrentRow(len(self.manager.propellants) - 1)
        self.editProp()

    def deleteProp(self):
        propellantName = self.manager.propellants[self.ui.listWidgetPropellants.currentRow()].getProperty('name')
        warning = 'Are you sure you would like to delete the propellant "{}"? This action cannot be undone.'
        if not QApplication.instance().promptYesNo(warning.format(propellantName)):
            return

        del self.manager.propellants[self.ui.listWidgetPropellants.currentRow()]
        self.manager.savePropellants()
        self.setupPropList()
        self.setupButtons()

    def editProp(self):
        prop = self.manager.propellants[self.ui.listWidgetPropellants.currentRow()]
        self.ui.propEditor.loadProperties(prop)
        self.toggleButtons(True)
        self.editingPropellant = True

    def propEdited(self, propDict):
        # If the name they choose matches an existing propellant, don't apply that change
        propNames = self.manager.getNames()
        if propDict['name'] in propNames:
            if propNames.index(propDict['name']) != self.ui.listWidgetPropellants.currentRow():
                logger.warn("Can't duplicate a propellant name!")
                del propDict['name']

        self.manager.propellants[self.ui.listWidgetPropellants.currentRow()].setProperties(propDict)
        self.setupPropList()
        self.manager.savePropellants()

    def propSelected(self):
        self.ui.pushButtonEdit.setEnabled(True)
        self.ui.pushButtonDelete.setEnabled(True)
        self.ui.pushButtonCopy.setEnabled(True)

    def editorClosed(self):
        self.editingPropellant = False
        self.toggleButtons(False)

    def toggleButtons(self, editing):
        self.ui.listWidgetPropellants.setEnabled(not editing)
        self.ui.pushButtonNewPropellant.setEnabled(not editing)
        self.ui.pushButtonEdit.setEnabled(not editing)
        self.ui.pushButtonDelete.setEnabled(not editing)
        self.ui.pushButtonCopy.setEnabled(not editing)

    def closeEvent(self, event=None):
        if not self.unsavedCheck():
            if event is not None:
                if not isinstance(event, bool):
                    event.ignore()
            return
        self.toggleButtons(False)
        self.ui.propEditor.cleanup()
        self.closed.emit()

    def unsavedCheck(self):
        if not self.editingPropellant:
            return True

        msg = QMessageBox()
        msg.setWindowFlags(FLAGS_NO_ICON);
        msg.setText(tr("Close without saving current propellant?"))
        msg.setWindowTitle(tr("Close without saving?"))
        msg.setStandardButtons(
            QMessageBox.StandardButton.Save
            | QMessageBox.StandardButton.Discard
            | QMessageBox.StandardButton.Cancel
        )

        res = msg.exec()
        if res == QMessageBox.StandardButton.Save:
            self.propEdited(self.ui.propEditor.getProperties())
            return True
        return res == QMessageBox.StandardButton.Discard

    def keyPressEvent(self, event):
        if event.key() == Qt.Key.Key_Delete or event.key() == Qt.Key.Key_Backspace:
            if len(self.ui.listWidgetPropellants.selectedItems()) != 0:
                self.deleteProp()
