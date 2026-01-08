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

cfg = {
    'nphoton' : 1000, 
    'vol' : np.ones((60,60,60), dtype=np.uint8),
    'tstart' : 0, # From where do we start the simulation in time?
    'tend' : 5e-9, # How long does the simulatin last? 5 nanoseconds 
    # TODO : How long is the fNIRS source actually active for?,
    'tstep' : 5e-10, # step size : 0.5 nanoseconds
    'srcpos' : [30, 30, 0],
    'srcdir' : [0, 0, 1],
    'prop' : [
        [0, 0, 1, 1], # outside medium ( air)
        [0.005, 1.0, 0.9, 1.37], # prop1 tissue : mua, mus, g, n 
        # mua = absorption coefficient [1/mm]
        # mus = scattering coefficient [1/mm]
        # g = anisotropy factor [unitless]
        # n = refractive index [unitless]
    ]   
}

result = pmcx.mcxlab(cfg)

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