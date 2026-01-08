import numpy as np
import pmcx
import matplotlib.pyplot as plt

# Verify GPU is working
pmcx.gpuinfo()

# ============================================================================
# Example 1: Simple Homogeneous Medium
# ============================================================================
print("\n" + "="*60)
print("Example 1: Single photon in homogeneous medium")
print("="*60)

# Create a simple 60x60x60 volume with one tissue type
cfg = {
    'nphoton': 1000000,  # number of photons
    'vol': np.ones((60, 60, 60), dtype='uint8'),  # homogeneous medium
    'tstart': 0,
    'tend': 5e-9,  # 5 nanoseconds
    'tstep': 5e-10,  # 0.5 nanosecond steps
    'srcpos': [30, 30, 0],  # source position [x, y, z]
    'srcdir': [0, 0, 1],  # source direction (pointing into medium)
    'prop': [
        [0, 0, 1, 1],  # property 0: outside medium (air)
        [0.005, 1.0, 0.9, 1.37]  # property 1: tissue [mua, mus, g, n]
        # mua = absorption coefficient (1/mm)
        # mus = scattering coefficient (1/mm)
        # g = anisotropy factor
        # n = refractive index
    ]
}

# Run simulation - returns dictionary
result = pmcx.run(cfg)
flux = result['flux']  # shape: (x, y, z, time_gates)
stats = result['stat']  # simulation statistics

print(f"Fluence shape: {flux.shape}")
print(f"Max fluence: {flux.max():.6f}")
print(f"Total energy: {flux.sum():.6f}")

# Sum over all time gates for steady-state fluence
flux_total = flux.sum(axis=3)

# Visualize: cross-section at middle
plt.figure(figsize=(12, 4))

plt.subplot(131)
plt.imshow(flux_total[:, :, 30], cmap='hot')
plt.colorbar(label='Fluence')
plt.title('XY plane (Z=30)')
plt.xlabel('X')
plt.ylabel('Y')

plt.subplot(132)
plt.imshow(flux_total[:, 30, :].T, cmap='hot')
plt.colorbar(label='Fluence')
plt.title('XZ plane (Y=30)')
plt.xlabel('X')
plt.ylabel('Z')

plt.subplot(133)
plt.imshow(flux_total[30, :, :].T, cmap='hot')
plt.colorbar(label='Fluence')
plt.title('YZ plane (X=30)')
plt.xlabel('Y')
plt.ylabel('Z')

plt.tight_layout()
plt.savefig('example1_homogeneous.png', dpi=150, bbox_inches='tight')
plt.show()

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

# ============================================================================
# Example 3: Point Detector
# ============================================================================
print("\n" + "="*60)
print("Example 3: Source-Detector pair (fNIRS-like)")
print("="*60)

# Create simple medium
vol3 = np.ones((60, 60, 60), dtype='uint8')

# Define detector
cfg3 = {
    'nphoton': 5000000,
    'vol': vol3,
    'tstart': 0,
    'tend': 5e-9,
    'tstep': 5e-10,
    'srcpos': [25, 30, 0],  # source position
    'srcdir': [0, 0, 1],
    'detpos': np.array([[35, 30, 0, 3]]),  # detector [x, y, z, radius]
    # detector is 10mm away from source (typical fNIRS)
    'prop': [
        [0, 0, 1, 1],
        [0.019, 9.0, 0.9, 1.37]  # brain tissue
    ],
    'issavedet': 1  # save detected photons
}

result3 = pmcx.run(cfg3)
flux3 = result3['flux'].sum(axis=3)

# Check for detected photons
if 'detphoton' in result3:
    detphoton = result3['detphoton']
    print(f"\nDetected photon data keys: {detphoton.keys() if isinstance(detphoton, dict) else 'array'}")
    
    if isinstance(detphoton, dict) and 'data' in detphoton:
        det_data = detphoton['data']
    else:
        det_data = detphoton
    
    if det_data is not None and len(det_data) > 0:
        print(f"Number of detected photons: {len(det_data)}")
        print(f"Detection data shape: {det_data.shape}")
        
        # Typical columns: [detid, nscat, ppath, mom0, exit_pos(3), exit_dir(3), ...]
        if det_data.shape[1] >= 3:
            n_scattering = det_data[:, 1]  # number of scattering events
            path_length = det_data[:, 2]   # total path length
            
            plt.figure(figsize=(15, 4))
            
            plt.subplot(141)
            plt.hist(n_scattering, bins=50, alpha=0.7, edgecolor='black')
            plt.xlabel('Number of scattering events')
            plt.ylabel('Count')
            plt.title('Scattering distribution')
            plt.grid(True, alpha=0.3)
            
            plt.subplot(142)
            plt.hist(path_length, bins=50, alpha=0.7, edgecolor='black')
            plt.xlabel('Path length (mm)')
            plt.ylabel('Count')
            plt.title('Path length distribution')
            plt.grid(True, alpha=0.3)
            
            plt.subplot(143)
            plt.imshow(flux3[:, 30, :].T, cmap='hot')
            plt.colorbar(label='Fluence')
            plt.title('Fluence XZ plane')
            plt.plot([25, 35], [0, 0], 'c*', markersize=15, label='Src & Det')
            plt.xlabel('X')
            plt.ylabel('Z')
            plt.legend()
            
            plt.subplot(144)
            # 2D histogram: path length vs scattering events
            plt.hist2d(path_length, n_scattering, bins=30, cmap='viridis')
            plt.colorbar(label='Count')
            plt.xlabel('Path length (mm)')
            plt.ylabel('Scattering events')
            plt.title('Path vs Scattering correlation')
            
            plt.tight_layout()
            plt.savefig('example3_detector.png', dpi=150, bbox_inches='tight')
            plt.show()
else:
    print("No detected photons in result")

# ============================================================================
# Example 4: Multi-layer Head Model (realistic fNIRS)
# ============================================================================
print("\n" + "="*60)
print("Example 4: Multi-layer head model")
print("="*60)

# Create 4-layer head model
vol4 = np.ones((80, 80, 60), dtype='uint8')
vol4[:, :, 0:5] = 1    # scalp (5mm)
vol4[:, :, 5:10] = 2   # skull (5mm)
vol4[:, :, 10:12] = 3  # CSF (2mm)
vol4[:, :, 12:] = 4    # brain (remaining)

cfg4 = {
    'nphoton': 5000000,
    'vol': vol4,
    'tstart': 0,
    'tend': 5e-9,
    'tstep': 5e-10,
    'srcpos': [30, 40, 0],
    'srcdir': [0, 0, 1],
    'detpos': np.array([[50, 40, 0, 3]]),  # 20mm source-detector separation
    'prop': [
        [0, 0, 1, 1],                # air
        [0.018, 7.0, 0.9, 1.4],      # scalp
        [0.016, 8.0, 0.9, 1.56],     # skull
        [0.004, 0.3, 0.9, 1.33],     # CSF
        [0.019, 9.0, 0.9, 1.37]      # gray matter
    ],
    'issavedet': 1
}

result4 = pmcx.run(cfg4)
flux4 = result4['flux'].sum(axis=3)

# Visualize banana-shaped sensitivity
plt.figure(figsize=(15, 5))

plt.subplot(131)
plt.imshow(vol4[:, 40, :].T, cmap='tab10', alpha=0.5, aspect='auto')
plt.imshow(flux4[:, 40, :].T, cmap='hot', alpha=0.6, aspect='auto')
plt.colorbar(label='Fluence')
plt.title('XZ cross-section through source-detector')
plt.xlabel('X position (mm)')
plt.ylabel('Z depth (mm)')
plt.plot([30, 50], [0, 0], 'c*', markersize=15, label='Source & Detector')
plt.legend()

# Add layer annotations
plt.axhline(y=5, color='white', linestyle='--', linewidth=1, alpha=0.5)
plt.axhline(y=10, color='white', linestyle='--', linewidth=1, alpha=0.5)
plt.axhline(y=12, color='white', linestyle='--', linewidth=1, alpha=0.5)
plt.text(5, 2.5, 'Scalp', color='white', fontsize=8)
plt.text(5, 7.5, 'Skull', color='white', fontsize=8)
plt.text(5, 11, 'CSF', color='white', fontsize=8)
plt.text(5, 15, 'Brain', color='white', fontsize=8)

plt.subplot(132)
# Sensitivity profile at different depths
depths = [5, 10, 15, 20, 25]
for depth in depths:
    if depth < flux4.shape[2]:
        profile = flux4[:, 40, depth]
        plt.plot(profile, label=f'Depth={depth}mm')
plt.xlabel('X position (mm)')
plt.ylabel('Fluence')
plt.title('Sensitivity profiles at different depths')
plt.legend()
plt.grid(True, alpha=0.3)

plt.subplot(133)
# Brain region sensitivity (depth > 12mm)
brain_flux = flux4[:, :, 12:].sum(axis=2)
plt.imshow(brain_flux.T, cmap='hot', aspect='auto')
plt.colorbar(label='Integrated brain fluence')
plt.title('Total sensitivity to brain tissue')
plt.xlabel('X')
plt.ylabel('Y')
plt.plot([30, 50], [40, 40], 'c*', markersize=15)

plt.tight_layout()
plt.savefig('example4_multilayer.png', dpi=150, bbox_inches='tight')
plt.show()

print("\n" + "="*60)
print("Tutorial complete!")
print("="*60)
print("\nKey takeaways:")
print("1. pmcx.run() returns a dict with 'flux' and 'stat' keys")
print("2. flux.shape = (x, y, z, time_gates)")
print("3. Use flux.sum(axis=3) for steady-state fluence")
print("4. cfg['detpos'] should be numpy array for detectors")
print("5. Set 'issavedet':1 to get detected photon information")
print("\nNext: Build sensitivity matrix for fNIRS channels!")