import numpy as np
import pmcx
import matplotlib.pyplot as plt

pmcx.gpuinfo()

# ============================================================================
# Example 5: Multiple Source-Detector Pairs (fNIRS Montage)
# ============================================================================
print("\n" + "="*60)
print("Example 5: fNIRS montage with multiple channels")
print("="*60)

# Create realistic head model
vol5 = np.ones((100, 100, 60), dtype='uint8')
vol5[:, :, 0:5] = 1    # scalp (5mm)
vol5[:, :, 5:10] = 2   # skull (5mm)
vol5[:, :, 10:12] = 3  # CSF (2mm)
vol5[:, :, 12:] = 4    # brain

# Define a 3x3 optode grid (sources and detectors interspersed)
# S = source, D = detector pattern:
#  S - D - S
#  |   |   |
#  D - S - D
#  |   |   |
#  S - D - S

# TODO : Load from C++
sources = np.array([
    [30, 30, 0],   # S1
    [70, 30, 0],   # S2
    [50, 50, 0],   # S3 (center)
    [30, 70, 0],   # S4
    [70, 70, 0],   # S5
])

detectors = np.array([
    [50, 30, 0, 3],   # D1
    [30, 50, 0, 3],   # D2
    [70, 50, 0, 3],   # D3
    [50, 70, 0, 3],   # D4
])

# Simulate each source separately
all_flux = []
channel_info = []

for src_idx, src_pos in enumerate(sources):
    print(f"\nSimulating source {src_idx+1}/{len(sources)} at position {src_pos}")
    
    cfg = {
        'nphoton': 3000000,
        'vol': vol5,
        'tstart': 0,
        'tend': 5e-9,
        'tstep': 5e-10,
        'srcpos': src_pos,
        'srcdir': [0, 0, 1],
        'detpos': detectors,
        'prop': [
            [0, 0, 1, 1],
            [0.018, 7.0, 0.9, 1.4],
            [0.016, 8.0, 0.9, 1.56],
            [0.004, 0.3, 0.9, 1.33],
            [0.019, 9.0, 0.9, 1.37]
        ],
        'issavedet': 1
    }
    
    result = pmcx.run(cfg)
    flux = result['flux'].sum(axis=3)
    all_flux.append(flux)
    
    # Check which detectors received photons
    if 'detphoton' in result and result['detphoton'] is not None:
        det_data = result['detphoton']['data'] if isinstance(result['detphoton'], dict) else result['detphoton']
        if len(det_data) > 0:
            detected_dets = np.unique(det_data[:, 0].astype(int))
            for det_idx in detected_dets:
                det_photons = det_data[det_data[:, 0] == det_idx]
                channel_info.append({
                    'source': src_idx,
                    'detector': det_idx,
                    'n_photons': len(det_photons),
                    'mean_path': np.mean(det_photons[:, 2]),
                    'std_path': np.std(det_photons[:, 2])
                })

# Visualize all sources
fig, axes = plt.subplots(2, 3, figsize=(15, 10))
axes = axes.flatten()

for src_idx, flux in enumerate(all_flux):
    ax = axes[src_idx]
    
    # Show XZ cross-section through source
    src_x = int(sources[src_idx][0])
    img = ax.imshow(flux[:, src_x, :].T, cmap='hot', aspect='auto')
    plt.colorbar(img, ax=ax, label='Fluence')
    ax.set_title(f'Source {src_idx+1} at X={src_x}')
    ax.set_xlabel('Y position (mm)')
    ax.set_ylabel('Z depth (mm)')
    
    # Mark detectors on this slice
    for det in detectors:
        if abs(det[1] - src_x) < 5:  # if detector is near this slice
            ax.plot(det[0], 0, 'c*', markersize=10)

# Channel quality plot
if axes.size > len(all_flux):
    ax = axes[len(all_flux)]
    ax.axis('off')
    
    # Display channel information
    if channel_info:
        channel_text = "Channel Quality:\n\n"
        for ch in channel_info[:10]:  # first 10 channels
            channel_text += f"S{ch['source']+1}→D{ch['detector']+1}: {ch['n_photons']} photons, "
            channel_text += f"path={ch['mean_path']:.1f}±{ch['std_path']:.1f}mm\n"
        ax.text(0.1, 0.5, channel_text, fontsize=9, family='monospace', 
                verticalalignment='center')

plt.tight_layout()
plt.savefig('example5_montage.png', dpi=150, bbox_inches='tight')
plt.show()

print(f"\nTotal channels detected: {len(channel_info)}")


# ============================================================================
# Example 7: Wavelength Comparison (830nm vs 690nm)
# ============================================================================
print("\n" + "="*60)
print("Example 7: Multi-wavelength simulation")
print("="*60)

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

print("Simulating 830nm...")
result_830 = pmcx.run(cfg_830)
flux_830 = result_830['flux'].sum(axis=3)

print("Simulating 690nm...")
result_690 = pmcx.run(cfg_690)
flux_690 = result_690['flux'].sum(axis=3)

# Compare penetration
fig, axes = plt.subplots(1, 3, figsize=(15, 5))

im1 = axes[0].imshow(flux_830[:, 40, :].T, cmap='hot', aspect='auto')
plt.colorbar(im1, ax=axes[0])
axes[0].set_title('830nm (Near-IR)')
axes[0].set_xlabel('X (mm)')
axes[0].set_ylabel('Z depth (mm)')

im2 = axes[1].imshow(flux_690[:, 40, :].T, cmap='hot', aspect='auto')
plt.colorbar(im2, ax=axes[1])
axes[1].set_title('690nm (Red)')
axes[1].set_xlabel('X (mm)')
axes[1].set_ylabel('Z depth (mm)')

# Penetration depth comparison
depths = np.arange(vol7.shape[2])
penetration_830 = flux_830[40, 40, :]
penetration_690 = flux_690[40, 40, :]

axes[2].semilogy(depths, penetration_830, 'r-', linewidth=2, label='830nm')
axes[2].semilogy(depths, penetration_690, 'b-', linewidth=2, label='690nm')
axes[2].axvline(x=12, color='gray', linestyle='--', alpha=0.5, label='Brain surface')
axes[2].set_xlabel('Depth (mm)')
axes[2].set_ylabel('Fluence (log scale)')
axes[2].set_title('Penetration Depth Comparison')
axes[2].legend()
axes[2].grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig('example7_wavelength.png', dpi=150, bbox_inches='tight')
plt.show()

# ============================================================================
# Example 8: Complex Geometry - Sulcus and Gyrus
# ============================================================================
print("\n" + "="*60)
print("Example 8: Brain with sulcus geometry")
print("="*60)

# Create brain with a sulcus (groove)
vol8 = np.ones((80, 80, 60), dtype='uint8')
vol8[:, :, 0:5] = 1    # scalp
vol8[:, :, 5:10] = 2   # skull
vol8[:, :, 10:12] = 3  # CSF
vol8[:, :, 12:] = 4    # brain

# Add a sulcus (CSF-filled groove in brain)
# Create a groove running along Y direction
for y in range(vol8.shape[1]):
    # Parabolic sulcus shape
    sulcus_depth = int(15 + 5 * np.cos(2 * np.pi * y / vol8.shape[1]))
    vol8[35:45, y, 12:sulcus_depth] = 3  # fill with CSF

cfg8 = {
    'nphoton': 5000000,
    'vol': vol8,
    'tstart': 0,
    'tend': 5e-9,
    'tstep': 5e-10,
    'srcpos': [30, 40, 0],
    'srcdir': [0, 0, 1],
    'detpos': np.array([[50, 40, 0, 3]]),
    'prop': [
        [0, 0, 1, 1],
        [0.018, 7.0, 0.9, 1.4],
        [0.016, 8.0, 0.9, 1.56],
        [0.004, 0.3, 0.9, 1.33],
        [0.019, 9.0, 0.9, 1.37]
    ]
}

result8 = pmcx.run(cfg8)
flux8 = result8['flux'].sum(axis=3)

fig, axes = plt.subplots(1, 3, figsize=(15, 5))

# Show geometry
axes[0].imshow(vol8[:, 40, :].T, cmap='tab10', aspect='auto')
axes[0].set_title('Anatomy with Sulcus')
axes[0].set_xlabel('X (mm)')
axes[0].set_ylabel('Z depth (mm)')
axes[0].plot([30, 50], [0, 0], 'r*', markersize=15)

# Show fluence
im = axes[1].imshow(flux8[:, 40, :].T, cmap='hot', aspect='auto')
plt.colorbar(im, ax=axes[1])
axes[1].set_title('Fluence Distribution')
axes[1].set_xlabel('X (mm)')
axes[1].set_ylabel('Z depth (mm)')

# 3D view along Y axis
axes[2].imshow(vol8[40, :, :].T, cmap='tab10', alpha=0.5, aspect='auto')
axes[2].imshow(flux8[40, :, :].T, cmap='hot', alpha=0.6, aspect='auto')
axes[2].set_title('YZ plane (through sulcus)')
axes[2].set_xlabel('Y (mm)')
axes[2].set_ylabel('Z depth (mm)')

plt.tight_layout()
plt.savefig('example8_sulcus.png', dpi=150, bbox_inches='tight')
plt.show()

print("\n" + "="*60)
print("Advanced scenarios complete!")
print("="*60)
print("\nWhat we covered:")
print("5. Multiple source-detector pairs (full fNIRS montage)")
print("6. Brain activation detection (hemodynamic response)")
print("7. Multi-wavelength comparison (spectroscopy)")
print("8. Complex geometry (sulci and gyri)")
print("\nNext: Build sensitivity matrix or explore time-resolved features?")