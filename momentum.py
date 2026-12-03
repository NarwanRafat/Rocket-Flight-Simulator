# --- STEP 1: Get User Input ---
# We collect the data from the user and convert it to numbers (floats) right away.
mass_dry = float(input("Please enter the dry mass (kg): "))
mass_fuel = float(input("Please enter the fuel mass (kg): "))
isp_velocity = float(input("Please enter the exhaust velocity (m/s): "))

# --- STEP 2: Calculate Average Mass ---
# Since fuel burns during flight, we use the dry mass plus half of the fuel mass.
average_mass = mass_dry + (mass_fuel / 2)
print(f"Average Mass: {average_mass}")

# --- STEP 3: Calculate Peak Momentum ---
# We multiply the average mass by the velocity to find the momentum.
momentum = isp_velocity * average_mass
print(f"Momentum: {momentum}")
