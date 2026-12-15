import unittest
import motorlib.motor
import motorlib.grains
import motorlib.propellant
import motorlib.simResult

class TestMotorMethods(unittest.TestCase):

    def test_calcKN(self):
        tm = motorlib.motor.Motor()
        tc = motorlib.motor.MotorConfig()

        bg = motorlib.grains.BatesGrain()
        bg.setProperties({
            'diameter': 0.083058,
            'length': 0.1397,
            'coreDiameter': 0.05,
            'inhibitedEnds': 'Neither'
        })

        tm.grains.append(bg)
        bg.simulationSetup(tc)
        tm.nozzle.setProperties({'throat': 0.01428})

        self.assertAlmostEqual(tm.calcKN([0], 0), 180, 0)
        self.assertAlmostEqual(tm.calcKN([0.0025], 0), 183, 0)
        self.assertAlmostEqual(tm.calcKN([0.005], 0), 185, 0)

    def test_calcPressure(self):
        tm = motorlib.motor.Motor()
        tc = motorlib.motor.MotorConfig()

        bg = motorlib.grains.BatesGrain()
        bg.setProperties({
            'diameter': 0.083058,
            'length': 0.1397,
            'coreDiameter': 0.05,
            'inhibitedEnds': 'Neither'
        })

        tm.grains.append(bg)
        bg.simulationSetup(tc)

        tm.nozzle.setProperties({'throat': 0.01428})
        tm.propellant = motorlib.propellant.Propellant()
        tm.propellant.setProperties({
            'name': 'KNSU',
            'density': 1890,
            'tabs': [
                {
                    'a': 0.000101,
                    'n': 0.319,
                    't': 1720,
                    'm': 41.98,
                    'k': 1.133
                }
            ]
        })
        self.assertAlmostEqual(tm.calcIdealPressure([0], 0), 4050196, 0)

    def test_pressure_range_check_ignores_burnout_sample(self):
        motor = self._motor_with_pressure_range()
        result = motorlib.simResult.SimulationResult(motor)
        for pressure, force in ((5e6, 1000), (5000, 0)):
            result.channels['pressure'].addData(pressure)
            result.channels['force'].addData(force)

        self.assertEqual(motor._getOperatingPressureErrors(result, 0.1), [])

    def test_pressure_range_check_keeps_active_burn_warning(self):
        motor = self._motor_with_pressure_range()
        result = motorlib.simResult.SimulationResult(motor)
        result.channels['pressure'].addData(0.5e6)
        result.channels['force'].addData(1000)

        self.assertEqual(
            len(motor._getOperatingPressureErrors(result, 0.1)),
            1,
        )

    def test_thrust_extrema_exclude_shutdown_from_minimum(self):
        motor = motorlib.motor.Motor()
        result = motorlib.simResult.SimulationResult(motor)
        for force in (0, 10, 100, 25, 0):
            result.channels['force'].addData(force)

        self.assertEqual(result.getMaxForce(), 100)
        self.assertEqual(result.getMinForce(), 10)

    @staticmethod
    def _motor_with_pressure_range():
        motor = motorlib.motor.Motor()
        motor.propellant = motorlib.propellant.Propellant()
        motor.propellant.setProperties(
            {
                'name': 'Test',
                'density': 1800,
                'tabs': [
                    {
                        'minPressure': 1e6,
                        'maxPressure': 10e6,
                        'a': 1e-5,
                        'n': 0.3,
                        't': 1700,
                        'm': 40,
                        'k': 1.1,
                    }
                ],
            }
        )
        return motor

if __name__ == '__main__':
    unittest.main()
