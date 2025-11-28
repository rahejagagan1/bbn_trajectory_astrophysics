import numpy as np

# 1. Constants & Initial Conditions [cite: 877, 887]
# --------------------------------------------------
# Weak freeze-out temperature in MeV
kBT_freeze_MeV = 0.8
# Baryon-to-photon ratio
eta = 6.11e-10
# Neutron-proton mass difference in MeV (approx 1.293 MeV)
Delta_np_MeV = 1.2933

# Conversion factor: 1 MeV = 11.604519 GK
MeV_to_GK = 11.604519 
# Freeze-out temp in GK
T_freeze_GK = kBT_freeze_MeV * MeV_to_GK

# 2. Define Physics Functions [cite: 881]
# ---------------------------------------
# Temperature as a function of time (t in seconds) -> Returns T in GK
def get_temperature(t):
    return 13.336 / np.sqrt(t)

# Density as a function of time and eta -> Returns rho in g/cm^3
def get_density(t, eta_val):
    T_GK = get_temperature(t)
    return 3.376e4 * eta_val * (T_GK**3)

# 3. Calculate Start Time & Time Array [cite: 884, 888]
# ----------------------------------------------------
# We start when the universe cools to the freeze-out temperature.
# Invert T(t) = 13.336 / sqrt(t)  =>  t = (13.336 / T)^2
first_time = (13.336 / T_freeze_GK)**2

# Create 200 logarithmically spaced steps from start time to 10^5 seconds
time_array = np.logspace(np.log10(first_time), np.log10(1e5), 200)

# 4. Calculate Ye (Electron Fraction) [cite: 891]
# -----------------------------------------------
# At freeze-out, the n/p ratio is fixed by the Boltzmann factor
# Xn / Xp = exp( -Delta / kBT )
n_p_ratio = np.exp(-Delta_np_MeV / kBT_freeze_MeV)

# Convert ratio to Electron Fraction (Ye)
# Since Xn + Xp = 1 (ignoring trace elements initially), and Ye = Xp (proton fraction)
# Xn/Xp = (1 - Ye) / Ye  =>  Ye = 1 / (1 + n/p)
Ye_initial = 1.0 / (1.0 + n_p_ratio)

# 5. Generate Data and Write File [cite: 893]
# -------------------------------------------
# We need columns: time, Temperature(GK), Density(g/cm^3), Ye
with open("bbn_trajectory.dat", "w") as f:
    # Write header (optional but good for reference)
    f.write("# Time(s)         T(GK)           rho(g/cm3)      Ye\n")
    
    for t in time_array:
        T_val = get_temperature(t)
        rho_val = get_density(t, eta)
        # Ye stays constant in this simple trajectory model after freeze-out
        f.write(f"{t:.6e}    {T_val:.6e}    {rho_val:.6e}    {Ye_initial:.6e}\n")

print(f"Trajectory generated! Start time: {first_time:.4f} s. Initial Ye: {Ye_initial:.4f}")