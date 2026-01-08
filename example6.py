import numpy as np
import pmcx
import matplotlib.pyplot as plt

# Verify GPU is working
pmcx.gpuinfo()

# ============================================================================
# Example 6: Heterogeneous Brain with Activation Region
# ============================================================================
print("\n" + "="*60)
print("Example 6: Brain activation simulation")
print("="*60)

# Create head with localized activation
vol6 = np.ones((80, 80, 60), dtype='uint8')
vol6[:, :, 0:5] = 1    # scalp
vol6[:, :, 5:10] = 2   # skull
vol6[:, :, 10:12] = 3  # CSF
vol6[:, :, 12:] = 4    # baseline brain

# Add activated region (increased blood flow = increased absorption)
# Spherical activation at depth
center = [40, 40, 20]
radius = 8
for x in range(vol6.shape[0]):
    for y in range(vol6.shape[1]):
        for z in range(vol6.shape[2]):
            dist = np.sqrt((x-center[0])**2 + (y-center[1])**2 + (z-center[2])**2)
            if dist < radius and z > 12:
                vol6[x, y, z] = 5  # activated region

# Baseline measurement
cfg_baseline = {
    'nphoton': 5000000,
    'vol': vol6,
    'tstart': 0,
    'tend': 5e-9,
    'tstep': 5e-10,
    'srcpos': [30, 40, 20],
    'srcdir': [0, 0, 1],
    'detpos': np.array([[30, 40, 0, 3]]),
    'prop': [
        [0, 0, 1, 1],
        [0.018, 7.0, 0.9, 1.4],
        [0.016, 8.0, 0.9, 1.56],
        [0.004, 0.3, 0.9, 1.33],
        [0.019, 9.0, 0.9, 1.37],     # baseline brain
        [0.019, 9.0, 0.9, 1.37]      # activated (same initially)
    ],
    'issavedet': 1
}

print("Baseline simulation...")
result_baseline = pmcx.run(cfg_baseline)
flux_baseline = result_baseline['flux'].sum(axis=3)

# Activated measurement (increase absorption by 5%)
cfg_activated = cfg_baseline.copy()
cfg_activated['prop'] = [
    [0, 0, 1, 1],
    [0.018, 7.0, 0.9, 1.4],
    [0.016, 8.0, 0.9, 1.56],
    [0.004, 0.3, 0.9, 1.33],
    [0.019, 9.0, 0.9, 1.37],         # baseline brain
    [0.019 * 1.05, 9.0, 0.9, 1.37]   # activated: +5% absorption
]

print("Activated simulation...")
result_activated = pmcx.run(cfg_activated)
flux_activated = result_activated['flux'].sum(axis=3)

# Calculate change
flux_change = (flux_activated - flux_baseline) / flux_baseline * 100  # percent change

# Visualize
fig, axes = plt.subplots(2, 2, figsize=(12, 10))

# Anatomy
axes[0, 0].imshow(vol6[:, 40, :].T, cmap='tab10', aspect='auto')
axes[0, 0].set_title('Anatomy (with activation region)')
axes[0, 0].set_xlabel('X (mm)')
axes[0, 0].set_ylabel('Z depth (mm)')
axes[0, 0].plot([30, 50], [0, 0], 'r*', markersize=15)

# Baseline fluence
im1 = axes[0, 1].imshow(flux_baseline[:, 40, :].T, cmap='hot', aspect='auto')
plt.colorbar(im1, ax=axes[0, 1])
axes[0, 1].set_title('Baseline Fluence')
axes[0, 1].set_xlabel('X (mm)')
axes[0, 1].set_ylabel('Z depth (mm)')

# Activated fluence
im2 = axes[1, 0].imshow(flux_activated[:, 40, :].T, cmap='hot', aspect='auto')
plt.colorbar(im2, ax=axes[1, 0])
axes[1, 0].set_title('Activated Fluence')
axes[1, 0].set_xlabel('X (mm)')
axes[1, 0].set_ylabel('Z depth (mm)')

# Percent change
im3 = axes[1, 1].imshow(flux_change[:, 40, :].T, cmap='RdBu_r', aspect='auto', 
                        vmin=-5, vmax=5)
plt.colorbar(im3, ax=axes[1, 1], label='% Change')
axes[1, 1].set_title('Activation-induced Change')
axes[1, 1].set_xlabel('X (mm)')
axes[1, 1].set_ylabel('Z depth (mm)')

plt.tight_layout()
plt.savefig('example6_activation.png', dpi=150, bbox_inches='tight')
plt.show()

# Calculate detected photon change
if 'detphoton' in result_baseline and 'detphoton' in result_activated:
    det_base = result_baseline['detphoton']
    det_act = result_activated['detphoton']
    
    n_base = len(det_base['data']) if isinstance(det_base, dict) else len(det_base)
    n_act = len(det_act['data']) if isinstance(det_act, dict) else len(det_act)
    
    percent_change = (n_act - n_base) / n_base * 100
    print(f"\nDetected photons - Baseline: {n_base}, Activated: {n_act}")
    print(f"Change: {percent_change:.2f}%")