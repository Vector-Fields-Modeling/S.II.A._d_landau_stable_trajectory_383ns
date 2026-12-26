import numpy as np 
import matplotlib.pyplot as plt 

# 0_4_landau_383ns_corrected 
# =============================================================================
# PHYSICAL CONSTANTS AND CONFIGURATION (UHV CHAMBER - SAFE SUB-STEPPING) 
# =============================================================================
c_light = 299792458.0 
m_e = 9.1093837e-31 
e_c = 1.602176634e-19 
epsilon_0 = 8.854187817e-12 

# Classical radiation time constant (Damping scale factor) 
tau_0 = (2.0 * e_c**2) / (3.0 * (4.0 * np.pi * epsilon_0) * m_e * c_light**3) 

# Temporal configuration based on the plasma front (383 ns) 
t_max = 383e-9 # 383 nanoseconds limit window 
total_steps = 1000000 
dt = t_max / total_steps # Ultra-fine internal step (~0.38 picoseconds) for stability 

# Constant static field of the electrodes in the UHV chamber 
E_static = 5.0e11 # V/m 

current_gamma = 5000.0 
t_history = [] 
gamma_history = [] 

# =============================================================================
# STABLE KINETIC LOOP WITH LANDAU-LIFSHITZ INTEGRATION 
# =============================================================================
for step in range(total_steps): 
    current_t = step * dt 
 
    # We record spaced data to avoid saturating the memory or the plot 
    if step % 1000 == 0: 
        t_history.append(current_t * 1e9) # Save converted to ns 
        gamma_history.append(current_gamma) 
 
    # Lorentz pulling force 
    lorentz_force = e_c * E_static 
 
    # Landau-Lifshitz radiative braking force (Stable against dt variations) 
    landau_braking_force = tau_0 * (e_c * E_static)**2 * (current_gamma**2 - 1.0) / (m_e * c_light) 
 
    # Net total dynamics 
    total_force = lorentz_force - landau_braking_force 
    current_gamma += (total_force * dt) / (m_e * c_light) 

# =============================================================================
# GENERATION OF THE REAL DIAGNOSTIC PLOT 
# =============================================================================
plt.rcParams['savefig.dpi'] = 300
plt.figure(figsize=(10, 5), dpi=100)  
plt.plot(t_history, gamma_history, color='darkgreen', linewidth=2.5, label=r'$\gamma$ (Stable Trajectory)') 
plt.axvline(x=383, color='red', linestyle='--', linewidth=1.5, label='Plasma Impact / Nozzle Erosion (383 ns)') 
plt.xlabel('Interaction time (nanoseconds - ns)', fontsize=12) 
plt.ylabel('Lorentz Factor ($\gamma$)', fontsize=12) 
plt.title('Actual Energy Evolution in the 383 ns Kinetic Window', fontsize=13, fontweight='bold') 
plt.grid(True, linestyle=':', alpha=0.6) 
plt.legend(loc='lower right', fontsize=11) 
plt.tight_layout() 
plt.show() 
