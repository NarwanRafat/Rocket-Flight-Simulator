import math
print ("=== Rocket Delta Calculator ===")
#mission goal
goal = input("mission goal(example: Reach 50 m altitude):")
#user inputs
isp = float(input("specific impulse (isp) in second:"))
m0 = float (input("start mass m0 (kg):"))
mf = float (input("final mass mf (kg):"))
#standard gravity
g0 = 9.81
#exhaust velocity
ve = isp * g0
#natural logarithm of mass ratio
ln_ratio = math.log(m0/mf)
#rocket equation
delta_v = ve * ln_ratio
#results
print ("\n === Results===")
print(f"Mission Goal: {goal}")
print (f"Exhaust Velocity (ve): {ve:.2f}m/s")
print (f"ln(m0/mf):{ln_ratio: .4f} ")
print (f"Delta_V: {delta_v:.2f}m/s")
