import numpy as np

# parameters
k = np.array([0.15, 0.0015, 20.0, 3.5])
gamma = np.array([1, -1, 1, -1])   # stoichiometric matrix (only x1)
x0 = 40
T = 5.0


def get_rates(x):
    # propensities of the equations
    r = np.zeros(4)
    r[0] = k[0] * x * (x - 1)
    r[1] = k[1] * x * (x - 1) * (x - 2)
    r[2] = k[2]
    r[3] = k[3] * x
    return r


def ssa(x0, T):
    # initial conditions
    t = 0.0
    x = x0
    time_list = [t]
    x_list = [x]

    while True:
        r = get_rates(x)
        r_sum = np.sum(r)
        if r_sum == 0:
            break

        # time random number, avoid zero as it breaks the tau calculation
        u1 = np.random.rand()
        if u1 == 0:
            u1 = np.random.rand()
        # waiting time
        tau = -np.log(u1) / r_sum

        # don't do the jump if we go past T, the state stays x until T
        if t + tau > T:
            break

        # pick reaction, random number 
        u2 = np.random.rand()
        j = np.argmax(np.cumsum(r) > u2 * r_sum)

        # update time and state
        t = t + tau
        x = x + gamma[j]
        time_list.append(t)
        x_list.append(x)

    return np.array(time_list), np.array(x_list)

#load input data
data = np.loadtxt("Input.txt")
seed = int(data[0])
N = int(data[1]) # number of trajectories to simulate

#selecting the seed from input
np.random.seed(seed)

#simulate N trajectories and save the outputs
for i in range(N):
    t, x = ssa(x0, T)
    # row 1: times, row 2: values of x1
    np.savetxt("Task1Traj" + str(i + 1) + ".txt",
               np.vstack((t, x)), fmt="%.3f", delimiter=",")