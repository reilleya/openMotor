"""Provides default properties for the UI."""

DEFAULT_PREFERENCES = {
    'general': {
        'maxPressure': 1500 * 6895,
        'maxMassFlux': 2 / 0.001422,
        'maxMachNumber': 0.7,
        'minPortThroat': 2,
        'burnoutWebThres': 0.001 / 39.37,
        'burnoutThrustThres': 0.1,
        'timestep': 0.03,
        'ambPressure': 101325,
        'igniterPressure': 150 * 6895, # Deprecated, but needed for migration
        'mapDim': 750,
        'sepPressureRatio' : 0.4, # This is a good default value known as the Summerfield Criteria https://ntrs.nasa.gov/api/citations/19840011402/downloads/19840011402.pdf
        'flowSeparationWarnPercent': 0.05
    },
    'units': {
        'm': 'in',
        'm^3': 'in^3',
        'm/s': 'ft/s',
        'Pa': 'psi',
        'kg': 'lb',
        'kg/m^3': 'lb/in^3',
        'kg/s': 'lb/s',
        'kg/(m^2*s)': 'lb/(in^2*s)',
        '(m*Pa)/s': '(in*psi)/s',
        'm/(s*Pa)': 'thou/(s*psi)',
        'm/(s*Pa^n)': 'in/(s*psi^n)'
    }
}

CL_PROPS = {
            'name': 'MIT - Cherry Limeade',
            'density': 1670,
            'tabs': [
                {
                    'minPressure': 0,
                    'maxPressure': 6.895e+06,
                    'a': 3.517054143255937e-05,
                    'n': 0.3273,
                    't': 2800,
                    'm': 23.67,
                    'k': 1.21
                }
            ]
}
OW_PROPS = {
            'name': 'MIT - Ocean Water',
            'density': 1650,
            'tabs': [
                {
                    'minPressure': 0,
                    'maxPressure': 6.895e+06,
                    'a': 1.467e-05,
                    'n': 0.382,
                    't': 2600,
                    'm': 23.67,
                    'k': 1.25
                }
            ]
}
KNDX_PROPS = {
            'name': 'Nakka - KNDX',
            'density': 1785,
            'tabs': [
                {
                    'minPressure': 103425,
                    'maxPressure': 779135,
                    'a': 1.7096289148678155e-06,
                    'n': 0.619,
                    't': 1625.0,
                    'm': 42.39,
                    'k': 1.1308
                },
                {
                    'minPressure': 779135,
                    'maxPressure': 2571835,
                    'a': 0.008553459092346196,
                    'n': -0.009,
                    't': 1625.0,
                    'm': 42.39,
                    'k': 1.1308
                },
                {
                    'minPressure': 2571835,
                    'maxPressure': 5929700,
                    'a': 2.90330733578913e-07,
                    'n': 0.688,
                    't': 1625.0,
                    'm': 42.39,
                    'k': 1.1308
                },
                {
                    'minPressure': 5929700,
                    'maxPressure': 8501535,
                    'a': 0.1330457207587796,
                    'n': -0.148,
                    't': 1625.0,
                    'm': 42.39,
                    'k': 1.1308
                },
                {
                    'minPressure': 8501535,
                    'maxPressure': 11204375,
                    'a': 1.0537671694797537e-05,
                    'n': 0.444,
                    't': 1625.0,
                    'm': 42.39,
                    'k': 1.1308
                }
            ]
}
KNSB_PROPS = {
            'name': 'Nakka - KNSB',
            'density': 1750,
            'tabs': [
                {
                    'minPressure': 103425,
                    'maxPressure': 806715,
                    'a': 1.9253259619746373e-06,
                    'n': 0.625,
                    't': 1520.0,
                    'm': 39.9,
                    'k': 1.1361
                },
                {
                    'minPressure': 806715,
                    'maxPressure': 1503110,
                    'a': 0.6656608561590813,
                    'n': -0.313,
                    't': 1520.0,
                    'm': 39.9,
                    'k': 1.1361
                },
                {
                    'minPressure': 1503110,
                    'maxPressure': 3792250,
                    'a': 0.009528121181782798,
                    'n': -0.0145,
                    't': 1520.0,
                    'm': 39.9,
                    'k': 1.1361
                },
                {
                    'minPressure': 3792250,
                    'maxPressure': 7032900,
                    'a': 2.709667768835332e-06,
                    'n': 0.5245,
                    't': 1520.0,
                    'm': 39.9,
                    'k': 1.1361
                },
                {
                    'minPressure': 7032900,
                    'maxPressure': 10673460,
                    'a': 0.00417677261069904,
                    'n': 0.059,
                    't': 1520.0,
                    'm': 39.9,
                    'k': 1.1361
                }
            ]
}
# Exact ideal-property variants from Nakka's SRM_APM-C.2-ST1 workbook.
# https://www.nakka-rocketry.net/ptburn_files/SRM_APM-C.2-ST1.xls
KNDX_WORKBOOK_PROPS = {
            'name': 'Nakka SRM Workbook - KNDX 65/35 (Ideal)',
            'density': 1879,
            'tabs': [
                {
                    'minPressure': 100000,
                    'maxPressure': 779135,
                    'a': 1.7076156858347895e-06,
                    'n': 0.6193,
                    't': 1710,
                    'm': 42.39,
                    'k': 1.1308
                },
                {
                    'minPressure': 779135,
                    'maxPressure': 2571835,
                    'a': 0.00851740089467594,
                    'n': -0.0087,
                    't': 1710,
                    'm': 42.39,
                    'k': 1.1308
                },
                {
                    'minPressure': 2571835,
                    'maxPressure': 5929700,
                    'a': 2.852533333105628e-07,
                    'n': 0.6882,
                    't': 1710,
                    'm': 42.39,
                    'k': 1.1308
                },
                {
                    'minPressure': 5929700,
                    'maxPressure': 8501535,
                    'a': 0.13311718942504505,
                    'n': -0.1481,
                    't': 1710,
                    'm': 42.39,
                    'k': 1.1308
                },
                {
                    'minPressure': 8501535,
                    'maxPressure': 11204375,
                    'a': 1.068551067006067e-05,
                    'n': 0.4417,
                    't': 1710,
                    'm': 42.39,
                    'k': 1.1308
                }
            ]
}
KNSO_WORKBOOK_PROPS = {
            'name': 'Nakka SRM Workbook - KNSO 65/35 (Ideal)',
            'density': 1841,
            'tabs': [
                {
                    'minPressure': 101000,
                    'maxPressure': 806715,
                    'a': 1.9120336792343647e-06,
                    'n': 0.6247,
                    't': 1600,
                    'm': 39.9,
                    'k': 1.1361
                },
                {
                    'minPressure': 806715,
                    'maxPressure': 1503110,
                    'a': 0.6727701154586423,
                    'n': -0.3142,
                    't': 1600,
                    'm': 39.9,
                    'k': 1.1361
                },
                {
                    'minPressure': 1503110,
                    'maxPressure': 3792250,
                    'a': 0.009397005065395023,
                    'n': -0.013,
                    't': 1600,
                    'm': 39.9,
                    'k': 1.1361
                },
                {
                    'minPressure': 3792250,
                    'maxPressure': 7032900,
                    'a': 2.3956184854793427e-06,
                    'n': 0.5354,
                    't': 1600,
                    'm': 39.9,
                    'k': 1.1361
                },
                {
                    'minPressure': 7032900,
                    'maxPressure': 10673460,
                    'a': 0.003998264004313806,
                    'n': 0.0638,
                    't': 1600,
                    'm': 39.9,
                    'k': 1.1361
                }
            ]
}
WL_PROPS = {
            'name': 'RCS - White Lightning',
            'density': 1820.230130676801,
            'tabs': [
                {
                    'minPressure': 0.0,
                    'maxPressure': 10342500,
                    'a': 5.710516747228669e-06,
                    'n': 0.45,
                    't': 2339.0,
                    'm': 27.125,
                    'k': 1.243
                }
            ]
}
BT_PROPS = {
            'name': 'RCS - Blue Thunder',
            'density': 1625.0868456817973,
            'tabs': [
                {
                    'minPressure': 0.0,
                    'maxPressure': 10342500,
                    'a': 6.994600946367753e-05,
                    'n': 0.321,
                    't': 2616.5,
                    'm': 22.959,
                    'k': 1.235
                }
            ]
}
KNSU_PROPS = {
            'name': 'Nakka - KNSU',
            'density': 1800,
            'tabs': [
                {
                    'minPressure': 0.0,
                    'maxPressure': 10342500,
                    'a': 0.00010073115141607291,
                    'n': 0.319,
                    't': 1720,
                    'm': 41.98,
                    'k': 1.133
                }
            ]
}
KNPSB_PROPS = {
            'name': 'Nakka - KNPSB-1.0',
            # APM-C.2-ST1 used a 0.99 density ratio against the 1923 kg/m^3
            # theoretical density listed in Nakka's SRM workbook.
            'density': 1903.77,
            'tabs': [
                {
                    # The fit was derived from the portion of the static-test data
                    # above 3.5 MPa, up to the measured 5.183 MPa peak pressure.
                    'minPressure': 3500000,
                    'maxPressure': 5183138.827626922,
                    'a': 1.110401265559026e-06,
                    'n': 0.6279,
                    't': 1744.662,
                    'm': 37.27,
                    'k': 1.162
                }
            ]
}
BJ_PROPS = {
            'name': 'RCS - Black Jack',
            'density': 2085.95715705,
            'tabs': [
                {
                    'minPressure': 0,
                    'maxPressure': 10342500,
                    'a': 0.00123560472,
                    'n': 0.05600000,
                    't': 1428.99, 
                    'm': 30.561,
                    'k': 1.247
                }
            ]
}
R_PROPS = {
            'name': 'RCS - Redline',
            'density': 1729.99366130,
            'tabs': [
                {
                    'minPressure': 0,
                    'maxPressure': 10342500,
                    'a': 0.00002969528,
                    'n': 0.366,
                    't': 2238.589, 
                    'm': 26.502,
                    'k': 1.225
                }
            ]
}
BM_PROPS = {
            'name': 'RCS - Black Max',
            'density': 2021.18619437,
            'tabs': [
                {
                    'minPressure': 0,
                    'maxPressure': 10342500,
                    'a': 0.00001507051,
                    'n': 0.398,
                    't': 1462.331, 
                    'm': 27.627,
                    'k': 1.275
                }
            ]
}
WN_PROPS = {
            'name': 'RCS - Warp 9',
            'density': 1641.41798584,
            'tabs': [
                {
                    'minPressure': 0,
                    'maxPressure': 10342500,
                    'a': 0.00024721816,
                    'n': 0.287,
                    't': 2780.64, 
                    'm': 23.669,
                    'k': 1.229
                }
            ]
}
MG_PROPS = {
            'name': 'RCS - Mojave Green',
            'density': 1807.77417632,
            'tabs': [
                {
                    'minPressure': 0,
                    'maxPressure': 10342500,
                    'a': 0.00000813177,
                    'n': 0.462,
                    't': 2913.486, 
                    'm': 29.784,
                    'k': 1.209
                }
            ]
}
C_PROPS = {
            'name': 'RCS - Classic',
            'density': 1646.95396556,
            'tabs': [
                {
                    'minPressure': 0,
                    'maxPressure': 10342500,
                    'a': 0.00004444896,
                    'n': 0.323,
                    't': 2887.981, 
                    'm': 24.145,
                    'k': 1.225
                }
            ]
}
M_PROPS = {
            'name': 'RCS - Metalstorm',
            'density': 1819.39973372,
            'tabs': [
                {
                    'minPressure': 0,
                    'maxPressure': 10342500,
                    'a': 0.00000571052,
                    'n': 0.45,
                    't': 2558.168, 
                    'm': 29.153,
                    'k': 1.21
                }
            ]
}
MD_PROPS = {
            'name': 'RCS - Metalstorm DM',
            'density': 1697.88497895,
            'tabs': [
                {
                    'minPressure': 0,
                    'maxPressure': 10342500,
                    'a': 0.00004643358,
                    'n': 0.334,
                    't': 1895.29, 
                    'm': 23.262,
                    'k': 1.257
                }
            ]
}
PX_PROPS = {
            'name': 'RCS - Propellant X (K1103X)',
            'density': 1746.60160045,
            'tabs': [
                {
                    'minPressure': 0,
                    'maxPressure': 10342500,
                    'a': 0.00004614321,
                    'n': 0.358,
                    't': 3442.461, 
                    'm': 27.704,
                    'k': 1.177
                }
            ]
}
ST_PROPS = {
            'name': 'RCS - Super Thunder',
            'density': 1644.18597570,
            'tabs': [
                {
                    'minPressure': 0,
                    'maxPressure': 10342500,
                    'a': 0.00027247858,
                    'n': 0.277,
                    't': 2737.657, 
                    'm': 23.767,
                    'k': 1.223
                }
            ]
}
SWL_PROPS = {
            'name': 'RCS - Slow White Lightning',
            'density': 1815.80134690,
            'tabs': [
                {
                    'minPressure': 0,
                    'maxPressure': 10342500,
                    'a': 0.00002147703,
                    'n': 0.346,
                    't': 2364.133, 
                    'm': 27.022,
                    'k': 1.245
                }
            ]
}
NBT_PROPS = {
            'name': 'RCS - New Blue Thunder',
            'density': 1702.59056171,
            'tabs': [
                {
                    'minPressure': 0,
                    'maxPressure': 10342500,
                    'a': 0.00001470602,
                    'n': 0.410,
                    't': 3184.414, 
                    'm': 26.005,
                    'k': 1.203
                }
            ]
}
SSWL_PROPS = {
            'name': 'RCS - Slower White Lightning',
            'density': 1815.80134690,
            'tabs': [
                {
                    'minPressure': 0,
                    'maxPressure': 10342500,
                    'a': 0.00007994681,
                    'n': 0.244,
                    't': 2364.133, 
                    'm': 27.022,
                    'k': 1.245
                }
            ]
}


DEFAULT_PROPELLANTS = [CL_PROPS, OW_PROPS, KNDX_PROPS, KNSB_PROPS,
                       KNDX_WORKBOOK_PROPS, KNSO_WORKBOOK_PROPS, KNSU_PROPS, KNPSB_PROPS,
                       WL_PROPS, BT_PROPS, BJ_PROPS, R_PROPS, BM_PROPS, WN_PROPS, MG_PROPS, C_PROPS, M_PROPS, MD_PROPS, PX_PROPS, ST_PROPS, SWL_PROPS, NBT_PROPS, SSWL_PROPS]
