from model import Model
from optimization import Opitmization_prob
from plot_mpc_mainloop import *

import numpy as np
import matplotlib
matplotlib.use('TkAgg')
import matplotlib.pyplot as plt
import random
from casadi import *
from matplotlib import rcParams
import json
import time

#initializing the list that will contain every case study
data_x = []
data_u = []
data_z = []
data_cost_fct = []
calculation_time = []

#shows the open-loop prediction for each time step if = True
show_animation = True
#saves the collected data to a json file
saving_data = False

#Predictionhorizon
N = 10
N_pred = [10]

#Simulation steps
N_sim = 150  # delta_t = 0.005 h 

#calling the model
System = Model()

#setting the seed for the different initial states
seed = [11]
for N in N_pred:
    #retrieving the optimization problem
    [solver, lbx, ubx, lbg, ubg] = Opitmization_prob(N, System) 
    for q in range(len(seed)):
        #setting up the initial conditions

        #states
        random.seed(seed[q])
        x_0 = np.zeros((System['nx'],1))
        x_0[0] = 5.1
        x_0[2] = 22 # setting both initial temperatures to 22°C 
        x_0[3] = 22 # roughly room temperature

        #inputs
        u_0 = np.zeros((System['nu'],1))
        u_0[0] = 5
        u_0[1] = 0


        #setting up the initial guess
        x0 = np.zeros((len(lbx.full()),1))

        #initializing the result arrays
        res_x = x_0
        res_u = np.zeros((System['nu'],1))
        res_z = np.zeros((System['nz'],1))

        J = 0
        res_J = []
        calc_time = [] #[s]

        results = {'res_x':res_x, 'res_u': res_u, 'res_J': res_J}
        
        plt.close()
        #initializing the plot
        if show_animation:
            lines = plot_init(N_sim, N, System)

        #MPC main control loop:
        for i in range(N_sim):
            #fixing initial condition
            lbx[:System['nx']] = x_0
            ubx[:System['nx']] = x_0

            lbx[System['nx']*(N+1):System['nx']*(N+1)+System['nu']] = u_0
            ubx[System['nx']*(N+1):System['nx']*(N+1)+System['nu']] = u_0

            #solve the optimization problem
            #calling optimization solver
            start = time.time()
            res = solver(x0 = x0,lbx=lbx,ubx=ubx,lbg=lbg,ubg=ubg)
            end = time.time()

            t_k = end-start #time needed to calculate the solution
            calc_time.append(t_k)

            #retrieving the prediction results
            x_pred = res['x'][:(N+1)*System['nx'],:].full().reshape(N+1,System['nx'])
            u_pred = res['x'][(N+1)*System['nx']+System['nu']:(N+1)*System['nx']+(N+1)*System['nu'],:].full().reshape(N,System['nu'])
            z_pred = res['x'][(N+1)*System['nx']+(N+1)*System['nu']:(N+1)*System['nx']+(N+1)*System['nu']+N*System['nz'],:].full().reshape(N,System['nz'])

            predictions = {'x_pred': x_pred, 'u_pred': u_pred, 'z_pred': z_pred}
            #retrieving the first input of calculated trajectory
            u_k = res['x'][(N+1)*System['nx']+System['nu']:(N+1)*System['nx']+System['nu']*2,:].full()
            z_k = res['x'][(N+1)*System['nx']+(N+1)*System['nu']+System['nz']:(N+1)*System['nx']+(N+1)*System['nu']+System['nz']*2,:].full()
            #u_k = np.concatenate(u_k, axis=0)

            u_diff = fabs(u_k - u_0)

            #system simulation

            #x_next = System['Model'](x_0,u_k,z_k).full().reshape(System['nx'],1)
            #x_0 = x_next
    
            # if the timeinterval in which action is taken differs from the discretization delta_t : 
            # n_sym_steps = t_akt/delta_t  ## the ratio of the two has to be integer
            n_sym_steps = 1

            for g in range(n_sym_steps):
                x_next = System['Model'](x_0,u_k,z_k)
                x_0 = x_next
            u_0 = u_k

            res_x = np.concatenate([res_x, x_next], axis=1)
            res_u = np.concatenate([res_u, u_k], axis=1)
            res_z = np.concatenate((res_z, z_k), axis=1)

            if i == 0:
                res_u = res_u[:,1:]
                res_z = res_z[:,1:]

            # calculationg the closed-loop cost value
            R1 = np.diag([1,1.2e-5])
            # to punish the inputs with the same value for the same relative step the ration of the weighting parameters have to be 1:1.2e-5
            
            J_k = (System['stage_cost'](x_next,u_k,z_k) + u_diff.T@R1@u_diff).full().reshape(1,)
            J += J_k
            res_J = np.concatenate([res_J, J_k], axis=0)

            #updating the results data
            results = {'res_x':res_x, 'res_u': res_u, 'res_J': res_J}

            #plot update
            if show_animation:
                plot_update(lines, System, results, predictions, N, i)

        if saving_data:
            #converting the np arrays to list in order to save them
            data_x  = res_x.tolist()
            data_u = res_u.tolist()
            data_z = res_z.tolist()
            data_cost_fct = res_J.tolist()
            calculation_time = calc_time

    if saving_data:
        data = {"calculation_time": calculation_time,"states": data_x, "inputs_u": data_u,
            "algebr_states":data_z,"closed_loop_cost": data_cost_fct}

        file = open(f'./result_data/ConvergenceStudy_{N}-N_pred.json', 'w+')
        json.dump(data, file)

input("Press any key to exit")