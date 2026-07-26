# 🚀 Rocket Delta-V Calculator

A lightweight, interactive Python CLI tool to calculate a spacecraft's total **Delta-V (\(\Delta v\))** and **effective exhaust velocity (\(v_e\))** using the classic **Tsiolkovsky Rocket Equation**. 

This script is ideal for aerospace students, hobbyists, or Kerbal Space Program (KSP) players wanting to quickly check their stage capabilities.

---

## 📐 How It Works

The script operates on the fundamental principles of rocket propulsion. It calculates the exhaust velocity from the specific impulse (\(I_{sp}\)) and uses the natural logarithm of the rocket's mass ratio (wet mass vs. dry mass) to output the total velocity change (\(\Delta v\)) available.

### Governing Equations:
1. **Exhaust Velocity (\(v_e\)):**
   \[v_e = I_{sp} \times g_0\]
   *(Where \(g_0 = 9.81 \, m/s^2\))*

2. **Tsiolkovsky Rocket Equation (\(\Delta v\)):**
   \[\Delta v = v_e \times \ln\left(\frac{m_0}{m_f}\right)\]

Where:
* \(I_{sp}\) = Specific Impulse of the engine (in seconds)
* \(m_0\) = Initial total mass (Wet mass / including fuel)
* \(m_f\) = Final mass (Dry mass / after fuel is burned)

---

## 🛠️ Features

* **Interactive CLI Interface**: Asks you for your specific mission goals and rocket parameters step-by-step.
* **Automated \(v_e\) Conversion**: Converts your engine's specific impulse (\(I_{sp}\)) into effective exhaust velocity instantly.
* **Clean Formatting**: Outputs mathematical natural logs and speeds rounded neatly to 2 and 4 decimal places for clean data readability.

---

## 🚀 Getting Started

### Prerequisites
You only need **Python 3.x** installed. This script uses the built-in `math` library, so no external package installations (`pip`) are required!

### Running the Script
1. Clone this repository or download the script file.
2. Open your terminal or command prompt, navigate to the folder, and run:
   ```bash
   python rocket_calculator.py
   ```

### Example Walkthrough
When you run the script, your interactive terminal prompt will look like this:

```text
=== Rocket Delta Calculator ===
mission goal(example: Reach 50 m altitude): Low Earth Orbit (LEO)
specific impulse (isp) in second: 350
start mass m0 (kg): 10000
final mass mf (kg): 3000

 === Results===
Mission Goal: Low Earth Orbit (LEO)
Exhaust Velocity (ve): 3433.50m/s
ln(m0/mf): 1.2040 
Delta_V: 4133.82m/s
```

