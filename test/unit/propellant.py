import unittest
from copy import deepcopy

import motorlib.propellant
from uilib.defaults import (
    DEFAULT_PROPELLANTS,
    KNDX_PROPS,
    KNDX_WORKBOOK_PROPS,
    KNSB_PROPS,
    KNSO_WORKBOOK_PROPS,
    KNPSB_PROPS
)
from uilib.fileIO import appVersion, doMigration, fileTypes

class TestPropellantMethods(unittest.TestCase):
    def test_proper_propellant_ranges(self):
        props = {
            'name': 'TestProp',
            'density': 1650,
            'tabs': [
                {
                    'minPressure': 0,
                    'maxPressure': 6.895e+06,
                    'a': 1.467e-05,
                    'n': 0.382,
                    't': 3500,
                    'm': 23.67,
                    'k': 1.25
                }
            ]
        }
        testProp = motorlib.propellant.Propellant(props)
        self.assertEqual(len(testProp.getErrors()), 0)

    def test_backwards_pressure_ranges(self):
        props = {
            'name': 'TestProp',
            'density': 1650,
            'tabs': [
                {
                    'minPressure': 6.895e+06,
                    'maxPressure': 0,
                    'a': 1.467e-05,
                    'n': 0.382,
                    't': 3500,
                    'm': 23.67,
                    'k': 1.25
                }, {
                    'minPressure': 6.895e+06,
                    'maxPressure': 1.379e+07,
                    'a': 1.467e-05,
                    'n': 0.382,
                    't': 3500,
                    'm': 23.67,
                    'k': 1.25
                }
            ]
        }
        testProp = motorlib.propellant.Propellant(props)
        self.assertIn('Tab #1 has reversed pressure limits.', [err.description for err in testProp.getErrors()])

    def test_overlapping_pressure_ranges(self):
        props = {
            'name': 'TestProp',
            'density': 1650,
            'tabs': [
                {      
                    'minPressure': 0,
                    'maxPressure': 6.895e+06,
                    'a': 1.467e-05,
                    'n': 0.382,
                    't': 3500,
                    'm': 23.67,
                    'k': 1.25
                }, {
                    'minPressure': 6e+06,
                    'maxPressure': 1.379e+07,
                    'a': 1.467e-05,
                    'n': 0.382,
                    't': 3500,
                    'm': 23.67,
                    'k': 1.25
                }
            ]
        }
        testProp = motorlib.propellant.Propellant(props)
        self.assertIn('Tabs #1 and #2 have overlapping ranges.', [err.description for err in testProp.getErrors()])

    def test_get_combustion_properties_in_range(self):
        props = {
            'name': 'TestProp',
            'density': 1650,
            'tabs': [
                {
                    'minPressure': 0,
                    'maxPressure': 6.895e+06,
                    'a': 1.467e-05,
                    'n': 0.382,
                    't': 3500,
                    'm': 23.67,
                    'k': 1.25
                }, {
                    'minPressure': 6.895e+06,
                    'maxPressure': 1.379e+07,
                    'a': 1e-05,
                    'n': 0.3,
                    't': 3500,
                    'm': 23.67,
                    'k': 1.25
                }
            ]
        }
        testProp = motorlib.propellant.Propellant(props)
        self.assertEqual(testProp.getCombustionProperties(8e5), (1.467e-05, 0.382, 1.25, 3500, 23.67))
        self.assertEqual(testProp.getCombustionProperties(8e6), (1e-05, 0.3, 1.25, 3500, 23.67))

    def test_get_combustion_properties_out_of_range(self):
        props = {
            'name': 'TestProp',
            'density': 1650,
            'tabs': [
                {
                    'minPressure': 0,
                    'maxPressure': 6.895e+06,
                    'a': 1.467e-05,
                    'n': 0.382,
                    't': 3500,
                    'm': 23.67,
                    'k': 1.25
                }, {
                    'minPressure': 7e+06,
                    'maxPressure': 1.379e+07,
                    'a': 1e-05,
                    'n': 0.3,
                    't': 3500,
                    'm': 23.67,
                    'k': 1.25
                }
            ]
        }
        testProp = motorlib.propellant.Propellant(props)
        self.assertEqual(testProp.getCombustionProperties(6.9e5), (1.467e-05, 0.382, 1.25, 3500, 23.67))
        self.assertEqual(testProp.getCombustionProperties(8e10), (1e-05, 0.3, 1.25, 3500, 23.67))

    def test_knpsb_default_matches_nakka_workbook(self):
        testProp = motorlib.propellant.Propellant(KNPSB_PROPS)

        self.assertIn(KNPSB_PROPS, DEFAULT_PROPELLANTS)
        self.assertEqual(testProp.getMinimumValidPressure(), 3500000)
        self.assertAlmostEqual(testProp.getMaximumValidPressure(), 5183138.827626922)
        self.assertAlmostEqual(testProp.getBurnRate(3.5e6), 0.014272507277947825)
        self.assertEqual(
            testProp.getCombustionProperties(4e6),
            (1.110401265559026e-06, 0.6279, 1.162, 1744.662, 37.27)
        )
        self.assertEqual(testProp.getErrors(), [])

    def test_strand_burner_workbook_variants_are_preserved_separately(self):
        workbookProps = [KNDX_WORKBOOK_PROPS, KNSO_WORKBOOK_PROPS]

        for props in workbookProps:
            self.assertIn(props, DEFAULT_PROPELLANTS)
            self.assertEqual(motorlib.propellant.Propellant(props).getErrors(), [])

        self.assertIn(KNDX_PROPS, DEFAULT_PROPELLANTS)
        self.assertIn(KNSB_PROPS, DEFAULT_PROPELLANTS)
        self.assertNotEqual(KNDX_PROPS, KNDX_WORKBOOK_PROPS)
        self.assertNotEqual(KNSB_PROPS, KNSO_WORKBOOK_PROPS)

        self.assertEqual(KNDX_WORKBOOK_PROPS['density'], 1879)
        self.assertEqual(KNDX_WORKBOOK_PROPS['tabs'][0]['minPressure'], 100000)
        self.assertEqual(KNDX_WORKBOOK_PROPS['tabs'][-1]['n'], 0.4417)
        self.assertEqual(KNSO_WORKBOOK_PROPS['density'], 1841)
        self.assertEqual(KNSO_WORKBOOK_PROPS['tabs'][0]['minPressure'], 101000)
        self.assertEqual(KNSO_WORKBOOK_PROPS['tabs'][-1]['n'], 0.0638)

    def test_propellant_migration_adds_new_defaults_without_overwriting(self):
        editedKndx = deepcopy(KNDX_PROPS)
        editedKndx['density'] = 1700
        customPropellant = {
            'name': 'Custom Propellant',
            'density': 1600,
            'tabs': []
        }

        migratedFile = doMigration({
            'version': (0, 6, 2),
            'type': fileTypes.PROPELLANTS,
            'data': [editedKndx, customPropellant]
        })
        migrated = migratedFile['data']
        migratedByName = {propellant['name']: propellant for propellant in migrated}

        self.assertEqual(migratedFile['version'], appVersion)
        self.assertEqual(migratedByName[KNDX_PROPS['name']]['density'], 1700)
        self.assertEqual(migratedByName[customPropellant['name']], customPropellant)
        defaultNames = {propellant['name'] for propellant in DEFAULT_PROPELLANTS}
        self.assertEqual(set(migratedByName), defaultNames | {'Custom Propellant'})

if __name__ == '__main__':
    unittest.main()
