

vol7 = np.ones((80, 80, 60), dtype='uint8')
vol7[:, :, 0:5] = 1
vol7[:, :, 5:10] = 2
vol7[:, :, 10:12] = 3
vol7[:, :, 12:] = 4

# Optical properties at 830nm (near-infrared, less absorption)
cfg_830 = {
    'nphoton': 3000000,
    'vol': vol7,
    'tstart': 0,
    'tend': 5e-9,
    'tstep': 5e-10,
    'srcpos': [30, 40, 0],
    'srcdir': [0, 0, 1],
    'detpos': np.array([[50, 40, 0, 3]]),
    'prop': [
        [0, 0, 1, 1],
        [0.018, 7.0, 0.9, 1.4],      # scalp @ 830nm
        [0.016, 8.0, 0.9, 1.56],     # skull
        [0.004, 0.3, 0.9, 1.33],     # CSF
        [0.019, 9.0, 0.9, 1.37]      # brain @ 830nm
    ],
    'issavedet': 1
}

# Optical properties at 690nm (red, more absorption from Hb)
cfg_690 = {
    'nphoton': 3000000,
    'vol': vol7,
    'tstart': 0,
    'tend': 5e-9,
    'tstep': 5e-10,
    'srcpos': [30, 40, 0],
    'srcdir': [0, 0, 1],
    'detpos': np.array([[50, 40, 0, 3]]),
    'prop': [
        [0, 0, 1, 1],
        [0.024, 6.5, 0.9, 1.4],      # scalp @ 690nm (higher absorption)
        [0.020, 7.5, 0.9, 1.56],     # skull
        [0.006, 0.3, 0.9, 1.33],     # CSF
        [0.027, 8.5, 0.9, 1.37]      # brain @ 690nm (higher absorption)
    ],
    'issavedet': 1
}