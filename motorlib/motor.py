"""Contains the motor class and a supporting configuration property collection."""

from typing import Dict, Union, List
import math
import numpy as np
from scipy.optimize import newton

from . import geometry
from .constants import atmosphericPressure, gasConstant
from .grains import (
    BottomHemisphericalGrain,
    EndBurningGrain,
    TopHemisphericalGrain,
    grainTypes,
)
from .nozzle import Nozzle
from .propellant import Propellant
from .properties import FloatProperty, IntProperty, PropertyCollection
from .simResult import SimAlert, SimAlertLevel, SimAlertType, SimulationResult
from .grain import Grain


class MotorConfig(PropertyCollection):
    """Contains the settings required for simulation, including environmental conditions and details about
    how to run the simulation."""

    def __init__(self) -> None:
        super().__init__()
        # Limits
        self.props["maxPressure"] = FloatProperty(
            "Maximum Allowed Pressure", "Pa", 0, 7e7
        )
        self.props["maxMassFlux"] = FloatProperty(
            "Maximum Allowed Mass Flux", "kg/(m^2*s)", 0, 1e4
        )
        self.props["maxMachNumber"] = FloatProperty(
            "Maximum Allowed Core Mach Number", "", 0.00, 1e2
        )
        self.props["minPortThroat"] = FloatProperty(
            "Minimum Allowed Port/Throat Ratio", "", 1, 4
        )
        self.props["flowSeparationWarnPercent"] = FloatProperty(
            "Flow Separation Warning Threshold", "", 0.00, 1
        )
        # Simulation
        self.props["burnoutWebThres"] = FloatProperty(
            "Web Burnout Threshold", "m", 2.54e-5, 3.175e-3
        )
        self.props["burnoutThrustThres"] = FloatProperty(
            "Thrust Burnout Threshold", "%", 0.01, 10
        )
        self.props["timestep"] = FloatProperty("Simulation Timestep", "s", 0.0001, 0.1)
        self.props["ambPressure"] = FloatProperty(
            "Ambient Pressure", "Pa", 0.0001, 102000
        )
        self.props["mapDim"] = IntProperty("Grain Map Dimension", "", 250, 2000)
        self.props["sepPressureRatio"] = FloatProperty(
            "Separation Pressure Ratio", "", 0.001, 1
        )


class Motor:
    """The motor class stores a number of grains, a nozzle instance, a propellant, and a configuration that it uses
    to run simulations. Simulations return a simRes object that includes any warnings or errors associated with the
    simulation and the data. The propellant field may be None if the motor has no propellant set, and the grains list
    is allowed to be empty. The nozzle field and config must be filled, even if they are empty property collections."""

    def __init__(self, propDict: Union[Dict, None] = None) -> None:
        self.grains: List[Grain] = []
        self.propellant = None
        self.nozzle = Nozzle()
        self.config = MotorConfig()

        if propDict is not None:
            self.applyDict(propDict)

    def getDict(self) -> Dict:
        """Returns a serializable representation of the motor. The dictionary has keys 'nozzle', 'propellant',
        'grains', and 'config', which hold to the properties of their corresponding fields. Grains is a list
        of dicts, each containing a type and properties. Propellant may be None if the motor has no propellant
        set."""
        motorData = {}
        motorData["nozzle"] = self.nozzle.getProperties()
        if self.propellant is not None:
            motorData["propellant"] = self.propellant.getProperties()
        else:
            motorData["propellant"] = None
        motorData["grains"] = [
            {"type": grain.geomName, "properties": grain.getProperties()}
            for grain in self.grains
        ]
        motorData["config"] = self.config.getProperties()
        return motorData

    def applyDict(self, dictionary):
        """Makes the motor copy properties from the dictionary that is passed in, which must be formatted like
        the result passed out by 'getDict'"""
        self.nozzle.setProperties(dictionary["nozzle"])
        if dictionary["propellant"] is not None:
            self.propellant = Propellant(dictionary["propellant"])
        else:
            self.propellant = None
        self.grains = []
        for entry in dictionary["grains"]:
            self.grains.append(grainTypes[entry["type"]]())
            self.grains[-1].setProperties(entry["properties"])
        self.config.setProperties(dictionary["config"])

    def getCapsulePlacementErrors(self, checkInterfaces=False):
        """Return errors and warnings for hemispherical capsule grain placement."""
        alerts = []
        topIndices = [
            gid
            for gid, grain in enumerate(self.grains)
            if isinstance(grain, TopHemisphericalGrain)
        ]
        bottomIndices = [
            gid
            for gid, grain in enumerate(self.grains)
            if isinstance(grain, BottomHemisphericalGrain)
        ]

        def add(level, description, location="Motor"):
            alerts.append(
                SimAlert(level, SimAlertType.GEOMETRY, description, location)
            )

        for gid in topIndices:
            if gid != 0:
                add(
                    SimAlertLevel.ERROR,
                    "Top Hemispherical Grain must be the first grain",
                    "Grain {}".format(gid + 1),
                )
        for gid in bottomIndices:
            if gid != len(self.grains) - 1:
                add(
                    SimAlertLevel.ERROR,
                    "Bottom Hemispherical Grain must be the last grain",
                    "Grain {}".format(gid + 1),
                )

        if len(topIndices) > 1:
            add(SimAlertLevel.ERROR, "A capsule may only have one top hemispherical grain")
        if len(bottomIndices) > 1:
            add(
                SimAlertLevel.ERROR,
                "A capsule may only have one bottom hemispherical grain",
            )
        if topIndices and len(self.grains) < 2:
            add(
                SimAlertLevel.ERROR,
                "A top hemispherical grain requires a following grain",
            )
        if bottomIndices and len(self.grains) < 2:
            add(
                SimAlertLevel.ERROR,
                "A bottom hemispherical grain requires a preceding grain",
            )
        if (
            topIndices
            and bottomIndices
            and len(self.grains) < 3
        ):
            add(
                SimAlertLevel.ERROR,
                "Top and bottom hemispherical grains require at least one grain between them",
            )

        if not topIndices and not bottomIndices:
            return alerts

        capsArePositioned = (
            (not topIndices or topIndices == [0])
            and (
                not bottomIndices
                or bottomIndices == [len(self.grains) - 1]
            )
        )
        if (
            not capsArePositioned
            or len(topIndices) > 1
            or len(bottomIndices) > 1
        ):
            return alerts

        cap = self.grains[topIndices[0] if topIndices else bottomIndices[0]]
        referenceDiameter = cap.getProperty("diameter")
        for gid, grain in enumerate(self.grains):
            if not math.isclose(
                grain.getProperty("diameter"),
                referenceDiameter,
                rel_tol=0,
                abs_tol=1e-6,
            ):
                add(
                    SimAlertLevel.ERROR,
                    "All capsule grains must have matching outer diameters",
                    "Grain {}".format(gid + 1),
                )

        interfaces = []
        if topIndices and len(self.grains) >= 2:
            top = self.grains[0]
            firstMiddle = self.grains[1]
            firstInhibition = (
                firstMiddle.getProperty("inhibitedEnds")
                if "inhibitedEnds" in firstMiddle.props
                else None
            )
            if firstInhibition not in ("Top", "Both"):
                add(
                    SimAlertLevel.ERROR,
                    "The forward face of the grain after a top cap must be inhibited",
                    "Grain 2",
                )
            if checkInterfaces:
                interfaces.append(
                    ("top", top.getMatingPortArea(0), firstMiddle.getPortArea(0), 2)
                )

        if bottomIndices and len(self.grains) >= 2:
            lastMiddle = self.grains[-2]
            bottom = self.grains[-1]
            lastInhibition = (
                lastMiddle.getProperty("inhibitedEnds")
                if "inhibitedEnds" in lastMiddle.props
                else None
            )
            if lastInhibition not in ("Bottom", "Both"):
                add(
                    SimAlertLevel.ERROR,
                    "The aft face of the grain before a bottom cap must be inhibited",
                    "Grain {}".format(len(self.grains) - 1),
                )
            if checkInterfaces:
                interfaces.append(
                    (
                        "bottom",
                        bottom.getMatingPortArea(0),
                        lastMiddle.getPortArea(0),
                        len(self.grains) - 1,
                    )
                )

        if not checkInterfaces:
            return alerts

        for name, capArea, middleArea, middleNumber in interfaces:
            if middleArea is None or middleArea <= 0:
                add(
                    SimAlertLevel.ERROR,
                    "The grain adjacent to the {} cap must have an open port".format(
                        name
                    ),
                    "Grain {}".format(middleNumber),
                )
                continue
            if capArea + 1e-12 < middleArea:
                add(
                    SimAlertLevel.ERROR,
                    "The {} cap port must not obstruct the adjacent grain port".format(
                        name.capitalize()
                    ),
                    "Grain {}".format(middleNumber),
                )
            elif not math.isclose(capArea, middleArea, rel_tol=0.05):
                add(
                    SimAlertLevel.WARNING,
                    "The {} cap and adjacent grain port areas differ by more than 5%".format(
                        name
                    ),
                    "Grain {}".format(middleNumber),
                )
        return alerts

    def calcBurningSurfaceArea(self, regDepth):
        burnoutThres = self.config.getProperty("burnoutWebThres")
        gWithReg = zip(self.grains, regDepth)
        perGrain = [
            gr.getSurfaceAreaAtRegression(reg) * int(gr.isWebLeft(reg, burnoutThres))
            for gr, reg in gWithReg
        ]
        return sum(perGrain)

    def calcKN(self, regDepth, dThroat):
        """Returns the motor's Kn when it has each grain has regressed by its value in regDepth, which should be a list
        with the same number of elements as there are grains in the motor."""
        burningSurfaceArea = self.calcBurningSurfaceArea(regDepth)
        nozzleArea = self.nozzle.getThroatArea(dThroat)
        return burningSurfaceArea / nozzleArea

    def calcIdealPressure(self, regDepth, dThroat, kn=None):
        """Returns the steady-state pressure of the motor at a given reg. Kn is calculated automatically, but it can
        optionally be passed in to save time on motors where calculating surface area is expensive."""
        if kn is None:
            kn = self.calcKN(regDepth, dThroat)
        return self.propellant.getPressureFromKn(kn)

    def calcForce(self, chamberPres, dThroat, exitPres=None):
        """Calculates the force of the motor at a given regression depth per grain. Calculates exit pressure by
        default, but can also use a value passed in."""
        _, _, gamma, _, _ = self.propellant.getCombustionProperties(chamberPres)
        ambPressure = self.config.getProperty("ambPressure")
        thrustCoeff = self.nozzle.getAdjustedThrustCoeff(
            chamberPres, ambPressure, gamma, dThroat, exitPres
        )
        thrust = thrustCoeff * self.nozzle.getThroatArea(dThroat) * chamberPres
        return max(thrust, 0)

    def calcFreeVolume(self, regDepth):
        """Calculates the volume inside of the motor not occupied by proppellant for a set of regression depths."""
        return sum(
            [grain.getFreeVolume(reg) for grain, reg in zip(self.grains, regDepth)]
        )

    def _getOperatingPressureErrors(self, simRes, burnoutThrustThres):
        """Return pressure-range errors from points where the motor is actively producing thrust."""
        forceThreshold = (
            burnoutThrustThres
            * 0.01
            * simRes.channels["force"].getMax()
        )
        for pressure, force in zip(
            simRes.channels["pressure"].getData(),
            simRes.channels["force"].getData(),
        ):
            if force > forceThreshold:
                errors = self.propellant.getPressureErrors(pressure)
                if errors:
                    return errors
        return []

    def calcTotalVolume(self):
        """Calculates the bounding-cylinder volume of the combustion chamber."""
        return sum([grain.getGrainBoundingVolume() for grain in self.grains])

    def calcMachNumber(self, chamberPres, massFlux):
        """Calculates the mach number in the core of a grain for a given chamber pressure and mass flux."""
        _, _, gamma, T, molarMass = self.propellant.getCombustionProperties(chamberPres)

        if (
            chamberPres <= atmosphericPressure
        ):  # Mach calculation gets weird at low chamber pressures
            return 0

        def machFunc(M, chamberPres, massFlux, gamma, T, molarMass, gasConstant):
            A = chamberPres * (gamma * molarMass / (gasConstant * T)) ** 0.5
            B = 1.0 + ((gamma - 1.0) / 2.0) * M**2
            C = -(gamma + 1.0) / (2.0 * (gamma - 1.0))
            return A * M * (B**C) - massFlux

        def machFuncDerivative(
            M, chamberPres, massFlux, gamma, T, molarMass, gasConstant
        ):
            A = chamberPres * (gamma * molarMass / gasConstant / T) ** 0.5
            B = 1.0 + ((gamma - 1.0) / 2.0) * M**2
            C = -(gamma + 1.0) / (2.0 * (gamma - 1.0))
            dB_dM = (gamma - 1.0) * M
            return A * (B**C + M * C * (B ** (C - 1.0)) * dB_dM)

        maxMassFlux = (
            machFunc(1.0, chamberPres, massFlux, gamma, T, molarMass, gasConstant)
            + massFlux
        )

        if massFlux >= maxMassFlux:  # Boom
            return 1.0

        x0 = np.arcsin(massFlux / maxMassFlux) * 2 / np.pi
        M = newton(
            machFunc,
            fprime=machFuncDerivative,
            x0=x0,
            args=(chamberPres, massFlux, gamma, T, molarMass, gasConstant),
        )

        return max(M, 0)

    def runSimulation(self, callback=None) -> SimulationResult:
        """Runs a simulation of the motor and returns a simRes instance with the results. Constraints are checked,
        including the number of grains, if the motor has a propellant set, and if the grains have geometry errors. If
        all of these tests are passed, the motor's operation is simulated by calculating Kn, using this value to get
        pressure, and using pressure to determine thrust and other statistics. The next timestep is then prepared by
        using the pressure to determine how the motor will regress in the given timestep at the current pressure.
        This process is repeated and regression tracked until all grains have burned out, when the results and any
        warnings are returned."""
        burnoutWebThres = self.config.getProperty("burnoutWebThres")
        burnoutThrustThres = self.config.getProperty("burnoutThrustThres")
        dTime = self.config.getProperty("timestep")

        simRes = SimulationResult(self)

        # Check for geometry errors
        if len(self.grains) == 0:
            aText = "Motor must have at least one propellant grain"
            simRes.addAlert(
                SimAlert(SimAlertLevel.ERROR, SimAlertType.CONSTRAINT, aText, "Motor")
            )
        for gid, grain in enumerate(self.grains):
            if (
                isinstance(grain, EndBurningGrain) and gid != 0
            ):  # Endburners have to be at the foward end
                aText = "End burning grains must be the forward-most grain in the motor"
                simRes.addAlert(
                    SimAlert(
                        SimAlertLevel.ERROR,
                        SimAlertType.CONSTRAINT,
                        aText,
                        "Grain {}".format(gid + 1),
                    )
                )
            for alert in grain.getGeometryErrors():
                alert.location = "Grain {}".format(gid + 1)
                simRes.addAlert(alert)
        for alert in self.getCapsulePlacementErrors():
            simRes.addAlert(alert)
        for alert in self.nozzle.getGeometryErrors():
            simRes.addAlert(alert)

        # Make sure the motor has a propellant set
        if self.propellant is None:
            alert = SimAlert(
                SimAlertLevel.ERROR,
                SimAlertType.CONSTRAINT,
                "Motor must have a propellant set",
                "Motor",
            )
            simRes.addAlert(alert)
        else:
            for alert in self.propellant.getErrors():
                simRes.addAlert(alert)

        # If any errors occurred, stop simulation and return an empty sim with errors
        if len(simRes.getAlertsByLevel(SimAlertLevel.ERROR)) > 0:
            return simRes

        # Pull the required numbers from the propellant
        density = self.propellant.getProperty("density")

        # Precalculate these are they don't change
        motorVolume = self.calcTotalVolume()

        # Generate coremaps for perforated grains
        for grain in self.grains:
            grain.simulationSetup(self.config)

        for alert in self.getCapsulePlacementErrors(checkInterfaces=True):
            simRes.addAlert(alert)
        if len(simRes.getAlertsByLevel(SimAlertLevel.ERROR)) > 0:
            return simRes

        # Setup initial values
        perGrainReg = [0 for grain in self.grains]

        # At t = 0, the motor has ignited
        simRes.channels["time"].addData(0)
        simRes.channels["kn"].addData(self.calcKN(perGrainReg, 0))
        simRes.channels["pressure"].addData(
            self.calcIdealPressure(perGrainReg, 0, None)
        )
        simRes.channels["force"].addData(0)
        simRes.channels["mass"].addData(
            [grain.getVolumeAtRegression(0) * density for grain in self.grains]
        )
        simRes.channels["volumeLoading"].addData(
            100 * (1 - (self.calcFreeVolume(perGrainReg) / motorVolume))
        )
        simRes.channels["massFlow"].addData([0 for grain in self.grains])
        simRes.channels["massFlux"].addData([0 for grain in self.grains])
        simRes.channels["regression"].addData([0 for grains in self.grains])
        simRes.channels["web"].addData([grain.getWebLeft(0) for grain in self.grains])
        simRes.channels["exitPressure"].addData(0)
        simRes.channels["dThroat"].addData(0)
        simRes.channels["machNumber"].addData([0 for grain in self.grains])

        # Check port/throat ratio and add a warning if it is not large enough
        aftPort = self.grains[-1].getPortArea(0)
        if aftPort is not None:
            minAllowed = self.config.getProperty("minPortThroat")
            ratio = aftPort / geometry.circleArea(
                self.nozzle.props["throat"].getValue()
            )
            if ratio < minAllowed:
                description = (
                    "Initial port/throat ratio of {:.3f} was less than {:.3f}".format(
                        ratio, minAllowed
                    )
                )
                simRes.addAlert(
                    SimAlert(
                        SimAlertLevel.WARNING,
                        SimAlertType.CONSTRAINT,
                        description,
                        "N/A",
                    )
                )

        # Perform timesteps
        while simRes.shouldContinueSim(burnoutThrustThres):
            # Calculate regression
            massFlow = 0
            perGrainMass = [0 for grain in self.grains]
            perGrainMassFlow = [0 for grain in self.grains]
            perGrainMassFlux = [0 for grain in self.grains]
            perGrainWeb = [0 for grain in self.grains]
            for gid, grain in enumerate(self.grains):
                if grain.getWebLeft(perGrainReg[gid]) > burnoutWebThres:
                    # Calculate regression at the current pressure
                    reg = dTime * self.propellant.getBurnRate(
                        simRes.channels["pressure"].getLast()
                    )
                    # Find the mass flux through the grain based on the mass flow fed into from grains above it
                    perGrainMassFlux[gid] = grain.getPeakMassFlux(
                        massFlow, dTime, perGrainReg[gid], reg, density
                    )
                    # Find the mass of the grain after regression
                    perGrainMass[gid] = (
                        grain.getVolumeAtRegression(perGrainReg[gid]) * density
                    )
                    # Add the change in grain mass to the mass flow
                    massFlow += (
                        simRes.channels["mass"].getLast()[gid] - perGrainMass[gid]
                    ) / dTime
                    # Apply the regression
                    perGrainReg[gid] += reg
                    perGrainWeb[gid] = grain.getWebLeft(perGrainReg[gid])
                perGrainMassFlow[gid] = massFlow
            simRes.channels["regression"].addData(perGrainReg[:])
            simRes.channels["web"].addData(perGrainWeb)

            simRes.channels["volumeLoading"].addData(
                100 * (1 - (self.calcFreeVolume(perGrainReg) / motorVolume))
            )
            simRes.channels["mass"].addData(perGrainMass)
            simRes.channels["massFlow"].addData(perGrainMassFlow)
            simRes.channels["massFlux"].addData(perGrainMassFlux)

            # Calculate KN
            dThroat = simRes.channels["dThroat"].getLast()
            simRes.channels["kn"].addData(self.calcKN(perGrainReg, dThroat))

            # Calculate Pressure
            lastKn = simRes.channels["kn"].getLast()
            pressure = self.calcIdealPressure(perGrainReg, dThroat, lastKn)
            simRes.channels["pressure"].addData(pressure)

            # Calculate Mach Number
            perGrainMachNumber = [0 for grain in self.grains]
            for gid, grain in enumerate(self.grains):
                perGrainMachNumber[gid] = self.calcMachNumber(
                    pressure, perGrainMassFlux[gid]
                )
            simRes.channels["machNumber"].addData(perGrainMachNumber)

            # Calculate Exit Pressure
            _, _, gamma, _, _ = self.propellant.getCombustionProperties(pressure)
            exitPressure = self.nozzle.getExitPressure(gamma, pressure)
            simRes.channels["exitPressure"].addData(exitPressure)

            # Calculate force
            force = self.calcForce(
                simRes.channels["pressure"].getLast(), dThroat, exitPressure
            )
            simRes.channels["force"].addData(force)

            simRes.channels["time"].addData(simRes.channels["time"].getLast() + dTime)

            # Calculate any slag deposition or erosion of the throat
            if pressure == 0:
                slagRate = 0
            else:
                slagRate = (1 / pressure) * self.nozzle.getProperty("slagCoeff")
            erosionRate = pressure * self.nozzle.getProperty("erosionCoeff")
            change = dTime * ((-2 * slagRate) + (2 * erosionRate))
            simRes.channels["dThroat"].addData(dThroat + change)

            if callback is not None:
                # Uses the grain with the largest percentage of its web left
                progress = max(
                    [
                        g.getWebLeft(r) / g.getWebLeft(0)
                        for g, r in zip(self.grains, perGrainReg)
                    ]
                )
                if callback(
                    1 - progress
                ):  # If the callback returns true, it is time to cancel
                    return simRes

        simRes.success = True

        if simRes.getPeakMassFlux() > self.config.getProperty("maxMassFlux"):
            desc = "Peak mass flux exceeded configured limit"
            alert = SimAlert(
                SimAlertLevel.WARNING, SimAlertType.CONSTRAINT, desc, "Motor"
            )
            simRes.addAlert(alert)

        if simRes.getMaxPressure() > self.config.getProperty("maxPressure"):
            desc = "Max pressure exceeded configured limit"
            alert = SimAlert(
                SimAlertLevel.WARNING, SimAlertType.CONSTRAINT, desc, "Motor"
            )
            simRes.addAlert(alert)

        if simRes.getPeakMachNumber() >= 1.0:
            desc = "Max core Mach number exceeded allowable subsonic limit (M>1.0)"
            alert = SimAlert(
                SimAlertLevel.WARNING, SimAlertType.CONSTRAINT, desc, "Motor"
            )
            simRes.addAlert(alert)
        elif simRes.getPeakMachNumber() > self.config.getProperty("maxMachNumber"):
            desc = "Max core Mach number exceeded configured limit"
            alert = SimAlert(
                SimAlertLevel.WARNING, SimAlertType.CONSTRAINT, desc, "Motor"
            )
            simRes.addAlert(alert)

        if simRes.getPercentBelowThreshold(
            "exitPressure",
            self.config.getProperty("ambPressure")
            * self.config.getProperty("sepPressureRatio"),
        ) > self.config.getProperty("flowSeparationWarnPercent"):
            desc = "Low exit pressure, nozzle flow may separate"
            alert = SimAlert(SimAlertLevel.WARNING, SimAlertType.VALUE, desc, "Nozzle")
            simRes.addAlert(alert)

        if simRes.getAverageForce() < burnoutThrustThres:
            desc = "Motor did not generate thrust. Check Kn, chamber pressure and expansion ratio."
            alert = SimAlert(SimAlertLevel.ERROR, SimAlertType.VALUE, desc, "Motor")
            simRes.addAlert(alert)

        # Ignore the final sub-threshold point used to detect burnout. Its low
        # pressure is not part of the motor's active operating range.
        pressureErrors = self._getOperatingPressureErrors(
            simRes, burnoutThrustThres
        )
        if pressureErrors:
            simRes.addAlert(pressureErrors[0])

        return simRes

    def getQuickResults(self):
        results = {
            "volumeLoading": 0,
            "initialKn": 0,
            "propellantMass": 0,
            "portRatio": 0,
            "length": 0,
            "diameter": 0,
        }

        simRes = SimulationResult(self)

        if any(
            alert.level == SimAlertLevel.ERROR
            for alert in self.getCapsulePlacementErrors()
        ):
            return results

        density = (
            self.propellant.getProperty("density")
            if self.propellant is not None
            else None
        )
        throatArea = self.nozzle.getThroatArea()
        motorVolume = self.calcTotalVolume()

        if motorVolume == 0:
            return results

        # Generate coremaps for perforated grains
        for grain in self.grains:
            for alert in grain.getGeometryErrors():
                if alert.level == SimAlertLevel.ERROR:
                    return results

            grain.simulationSetup(self.config)

        if any(
            alert.level == SimAlertLevel.ERROR
            for alert in self.getCapsulePlacementErrors(checkInterfaces=True)
        ):
            return results

        perGrainReg = [0 for grain in self.grains]

        results["volumeLoading"] = 100 * (
            1 - (self.calcFreeVolume(perGrainReg) / motorVolume)
        )
        if throatArea != 0:
            results["initialKn"] = self.calcKN(perGrainReg, 0)
            results["portRatio"] = simRes.getPortRatio()
        if density is not None:
            results["propellantMass"] = sum(
                [grain.getVolumeAtRegression(0) * density for grain in self.grains]
            )
        results["length"] = simRes.getPropellantLength()
        results["diameter"] = simRes.getMaxPropellantDiameter()

        return results
