import numpy as np
import pmcx
import matplotlib.pyplot as plt

# Verify GPU is working
pmcx.gpuinfo()

# ============================================================================
# Example 2: Two-Layer Medium (Scalp + Brain)
# ============================================================================
print("\n" + "="*60)
print("Example 2: Two-layer medium")
print("="*60)

# Create volume with two layers
vol = np.ones((60, 60, 60), dtype='uint8')
vol[:, :, 0:10] = 1   # scalp (10mm thick)
vol[:, :, 10:] = 2    # brain

cfg2 = {
    'nphoton': 1000000,
    'vol': vol,
    'tstart': 0,
    'tend': 5e-9,
    'tstep': 5e-10,
    'srcpos': [30, 30, 0],
    'srcdir': [0, 0, 1],
    'prop': [
        [0, 0, 1, 1],              # air
        [0.018, 7.0, 0.9, 1.4],    # scalp
        [0.019, 9.0, 0.9, 1.37]    # brain (gray matter)
    ]
}

result2 = pmcx.run(cfg2)
flux2 = result2['flux'].sum(axis=3)  # sum over time

plt.figure(figsize=(12, 4))

plt.subplot(131)
plt.imshow(vol[:, :, 30].T, cmap='tab10', alpha=0.3)
plt.imshow(flux2[:, :, 30].T, cmap='hot', alpha=0.7)
plt.colorbar(label='Fluence')
plt.title('XY plane with tissue boundary')
plt.xlabel('X')
plt.ylabel('Y')

plt.subplot(132)
plt.imshow(vol[:, 30, :].T, cmap='tab10', alpha=0.3)
plt.imshow(flux2[:, 30, :].T, cmap='hot', alpha=0.7)
plt.colorbar(label='Fluence')
plt.title('XZ plane - see layer transition')
plt.xlabel('X')
plt.ylabel('Z')
plt.axhline(y=10, color='cyan', linestyle='--', label='Tissue boundary')
plt.legend()

plt.subplot(133)
# Compare fluence along Z-axis
z_profile = flux2[30, 30, :]
plt.plot(z_profile)
plt.axvline(x=10, color='red', linestyle='--', label='Tissue boundary')
plt.xlabel('Z position (mm)')
plt.ylabel('Fluence')
plt.title('Fluence penetration')
plt.legend()
plt.grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig('example2_twolayer.png', dpi=150, bbox_inches='tight')
plt.show()