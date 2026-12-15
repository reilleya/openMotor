import unittest

from motorlib.matlab import buildMatlabScript, matlabFunctionName


class GraphExportMethods(unittest.TestCase):

    def test_matlab_function_name_is_valid(self):
        self.assertEqual(
            matlabFunctionName("155 M motor curves"),
            "openmotor_155_M_motor_curves",
        )

    def test_matlab_export_contains_all_curves(self):
        script = buildMatlabScript(
            "motor_curves",
            "M1234",
            "Time - s",
            [
                {
                    "x": [0, 1],
                    "y": [0, 100],
                    "label": "Thrust - N",
                    "channel": "force",
                    "x_unit": "s",
                    "y_unit": "N",
                },
                {
                    "x": [0, 1],
                    "y": [1e6, 2e6],
                    "label": "Chamber Pressure - Pa",
                    "channel": "pressure",
                    "x_unit": "s",
                    "y_unit": "Pa",
                },
            ],
        )

        self.assertIn(
            "function [curve, fig, curves] = motor_curves(opts)",
            script,
        )
        self.assertIn("curves(1).data = single([ ...", script)
        self.assertIn("curves(2).data = single([ ...", script)
        self.assertEqual(script.count("]);"), 2)
        self.assertIn("curve = curves(1).data;", script)
        self.assertIn("'Thrust - N'", script)
        self.assertIn("exportgraphics", script)

    def test_matlab_export_selects_thrust_as_primary_curve(self):
        script = buildMatlabScript(
            "motor_curves",
            "M1234",
            "Time - s",
            [
                {
                    "x": [0, 1],
                    "y": [100, 200],
                    "label": "Pressure",
                    "channel": "pressure",
                    "x_unit": "s",
                    "y_unit": "Pa",
                },
                {
                    "x": [0, 1],
                    "y": [0, 10],
                    "label": "Thrust",
                    "channel": "force",
                    "x_unit": "s",
                    "y_unit": "N",
                },
            ],
        )

        self.assertIn("curve = curves(2).data;", script)
