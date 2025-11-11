import gravity as gr
import math
import numpy as np
import matplotlib.pyplot as plt
from spacecraft import *

dt = 0.1
gdt = 1
s = Spacecraft([0,0,0,0], dt, 0, 4e5, 4000.) # Initial conditions set later
tmax = 4000
Fr = 8 # 8
Ftheta = 100.
t_thrust = 12 # 12

best_fuel = float("inf")

for i in np.linspace(-2000 / s.r_0, -1000 / s.r_0, 11):
    phi = i
    for j in np.arange(-40, 40, 1):
        Fr = j
        for k in np.arange(13, 14, 1):
            t_thrust = k
            for l in np.arange(80, 101, 1):
                Ftheta = l
                fuel = (abs(Fr)+abs(Ftheta))*t_thrust
                if 1030 < fuel < 1148:
                    tmin, dmin = s.min_dist_to_target(Fr, Ftheta, t_thrust, tmax, dt, phi, gdt)
                    s.plot(1, 3, "blue")
                    plt.xlabel("phi", fontsize=22)
                    plt.ylabel("z", fontsize=22)
                    plt.plot(0, 0, "r+")
                    plt.show()
                    if fuel < best_fuel and dmin <= 1:
                        s.plot(1, 3, "blue")
                        plt.xlabel("phi", fontsize=22)
                        plt.ylabel("z", fontsize=22)
                        plt.plot(0, 0, "r+")
                        plt.show()
                        print(f"Fr={Fr} Ftheta={Ftheta} t_thrust={t_thrust}, phi0={phi}")
                        print(f"dmin={dmin} tmin={tmin} "\
                              f"Fuel={fuel}")
                        best_fuel = fuel
                        best_strategy = (phi, Fr, Ftheta, t_thrust, fuel)
                    
print(best_strategy) #Fr=-1 Ftheta=81 t_thrust=14, phi0=-0.00035450516986706054
                     #dmin=0.6846531968814576 tmin=2695.6999999986438 Fuel=1148