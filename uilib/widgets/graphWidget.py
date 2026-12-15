from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure


def selectGrains(data, grains):
    # Returns the data corresponding to specific grains from data structured like [[G1, G2], [G1, G2], [G1, G2]...]
    out = []
    for frame in data:
        out.append([])
        for grain in grains:
            out[-1].append(frame[grain])
    return out


class GraphWidget(FigureCanvas):
    def __init__(self, parent):
        super(GraphWidget, self).__init__(Figure())
        self.setParent(None)
        self.setupPlot()
        self.preferences = None

    def setPreferences(self, pref):
        self.preferences = pref

    def setupPlot(self):
        self.figure = Figure()
        self.canvas = FigureCanvas(self.figure)
        self.plot = self.figure.add_subplot(111)
        self.figure.tight_layout()

    def getPlotSeries(self, simResult, xChannel, yChannels, grains):
        xAxisUnit = self.preferences.getUnit(simResult.channels[xChannel].unit)
        xAxisChannel = simResult.channels[xChannel]
        xIsMultiValue = xAxisChannel.valueType in (list, tuple)
        xData = xAxisChannel.getData(xAxisUnit)
        xLabel = "{} - {}".format(xAxisChannel.name, xAxisUnit)
        series = []

        for channelName in yChannels:
            channel = simResult.channels[channelName]
            yUnit = self.preferences.getUnit(channel.unit)
            if channel.valueType in (int, float):
                label = "{} - {}".format(channel.name, yUnit) if yUnit else channel.name
                series.append(
                    {
                        "x": xData,
                        "y": channel.getData(yUnit),
                        "label": label,
                        "channel": channelName,
                        "x_unit": xAxisUnit,
                        "y_unit": yUnit,
                    }
                )
            elif grains:
                yData = channel.getData(yUnit)
                for grain in grains:
                    label = "{} - Grain {}".format(channel.name, grain + 1)
                    if yUnit:
                        label += " - {}".format(yUnit)
                    series.append(
                        {
                            "x": (
                                [frame[grain] for frame in xData]
                                if xIsMultiValue
                                else xData
                            ),
                            "y": [frame[grain] for frame in yData],
                            "label": label,
                            "channel": channelName,
                            "x_unit": xAxisUnit,
                            "y_unit": yUnit,
                        }
                    )
        return xLabel, series

    def plotData(self, simResult, xChannel, yChannels, grains):
        self.plot.clear()
        xLabel, series = self.getPlotSeries(
            simResult, xChannel, yChannels, grains
        )
        for curve in series:
            self.plot.plot(curve["x"], curve["y"], label=curve["label"])
        if series:
            self.plot.legend()
        self.plot.set_xlabel(xLabel)
        self.plot.grid(True)
        return xLabel, series

    def saveImage(self, simResult, xChannel, yChannels, grains, path):
        self.plotData(simResult, xChannel, yChannels, grains)
        self.plot.set_title(simResult.getFullDesignation())
        self.figure.savefig(path, bbox_inches="tight")
        # Clear, but don't draw to not wipe away the graph in the UI
        self.plot.clear()

    def showData(self, simResult, xChannel, yChannels, grains):
        self.plotData(simResult, xChannel, yChannels, grains)
        self.draw()

    def resetPlot(self):
        self.plot.clear()
        self.draw()
