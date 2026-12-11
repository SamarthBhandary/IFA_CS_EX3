# Group 4 - Samarth Bhandary, Naeun Kim, Chantal Franke
# IFA - Complex Systems: Excercise 3, Homework 2

import numpy as np

# initial values
delta_t = 1
x0 = 200            # drug concentration in dosing compartment
x1 = 0              # drug concentration in bloodstream
ka = 0.5            # uptake of drug to body
ke = 0.3            # elimination of drug from body
t = 0               # initial time point
times = [0]
x1_values = [x1]

# simulation using explicit Euler method: x(t_n+1) = x(t_n) + delta_t * ODE_term
for i in range(24):
    t += 1
    x0_new = x0 + delta_t * -(x0 * ka)
    x1_new = x1 + delta_t * (x0 * ka - x1 * ke)
    x0 = x0_new                 # update x0
    x1 = x1_new                 # update x1
    times.append(t)             # store time point
    x1_values.append(x1_new)    # store x1 value

Output = np.concatenate((np.array(times,ndmin=2),np.array(x1_values,ndmin=2)), axis=0)
np.savetxt("C:/Users/csfra/Documents/Introduction to Focus Areas/ComplexSystems/Task2aTraj.txt", Output, delimiter = ",", fmt = "%1.2f")
