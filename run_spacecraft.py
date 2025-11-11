import gravity as gr
import math
import numpy as np
import matplotlib.pyplot as plt
from spacecraft import *

dt = 0.1
gdt = 1
s = Spacecraft([0,0,0,0], dt, 0, 4e5, 4000.) # Initial conditions set later
tmax = 4000
Fr = 8
Ftheta = 100.
t_thrust = 12

tmin, dmin = s.min_dist_to_target(Fr, Ftheta, t_thrust, tmax, dt, 1, gdt)
print(f"Fr={Fr} Ftheta={Ftheta} t_thrust={t_thrust}")
print(f"dmin={dmin} tmin={tmin} "\
      f"Fuel={(abs(Fr)+abs(Ftheta))*t_thrust}")
                
s.plot(1, 3, "blue")
plt.xlabel("phi", fontsize=22)
plt.ylabel("z", fontsize=22)
plt.xticks(np.linspace(-0.0003,0.0000,4))
plt.plot(0, 0, "r+")
plt.tight_layout(rect=[0, 0, 1, 1])
plt.savefig("best_fuel2.pdf")
plt.show()