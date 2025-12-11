University project on creating a specialised spacecraft model to catch floating debris. Part of the project involved creating a suitable dynamical system, while the remainder focused on optimising fuel efficiency.

spacecraft.py: Defines the Spacecraft class, including properties like mass, position, velocity, and methods for state updates.
gravity.py: Implements the gravitational model.
ode_rk4.py: A custom implementation of the 4th-order Runge-Kutta integrator used to solve the differential equations of motion.

run_spacecraft.py: The main script to initialize the spacecraft state and run the simulation.
run_spacecraft2.py: An alternative or extended simulation runner for trial and error.
run_gravity.py: A script specifically for testing or running gravity-only simulations.
