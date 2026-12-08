from casadi import *
import numpy as np
import matplotlib
matplotlib.use('TkAgg')
import matplotlib.pyplot as plt
from matplotlib import rcParams
import json
import statistics

with open('../Result_Data/CS_5/first_casestudy_test_LPC.json') as f:
    LPC = json.load(f)
with open('../Result_Data/CS_6/first_casestudy_test_N1.json') as f:
    N_one = json.load(f)
with open('../Result_Data/CS_6/first_casestudy_test_N4.json') as f:
    N_four = json.load(f)
with open('../Result_Data/CS_6/first_casestudy_test_N6.json') as f:
    N_six = json.load(f)
with open('../Result_Data/CS_6/first_casestudy_test_N8.json') as f:
    N_eight = json.load(f)
with open('../Result_Data/CS_6/first_casestudy_test_N12.json') as f:
    N_twelve = json.load(f)
with open('../Result_Data/CS_6/first_casestudy_test_N16.json') as f:
    N_sixteen = json.load(f)
with open('../Result_Data/CS_6/first_casestudy_test_N20.json') as f:
    N_twenty = json.load(f)
with open('../Result_Data/CS_6/first_casestudy_test_N22.json') as f:
    N_twentytwo = json.load(f)


# calculating the average calculation time
#N = 1
calc_time_one = N_one['calculation_time']
mean_one = []
for i in range(len(calc_time_one)):
    mean_one.append(np.mean(calc_time_one[i]))
mean_one_all = np.mean(mean_one)
std_one = np.std(calc_time_one)
max_one = np.max(calc_time_one)

#N = 4
calc_time_four = N_four['calculation_time']
mean_four = []
for i in range(len(calc_time_four)):
    mean_four.append(np.mean(calc_time_four[i]))
mean_four_all = np.mean(mean_four)
std_four = np.std(calc_time_four)
max_four = np.max(calc_time_four)

#N = 6
calc_time_six = N_six['calculation_time']
mean_six = []
for i in range(len(calc_time_six)):
    mean_six.append(np.mean(calc_time_six[i]))
mean_six_all = np.mean(mean_six)
std_six = np.std(calc_time_six)
max_six = np.max(calc_time_six)

#N = 8
calc_time_eight = N_eight['calculation_time']
mean_eight = []
for i in range(len(calc_time_eight)):
    mean_eight.append(np.mean(calc_time_eight[i]))
mean_eight_all = np.mean(mean_eight)
std_eight = np.std(calc_time_eight)
max_eight = np.max(calc_time_eight)

#N = 12
calc_time_twelve = N_twelve['calculation_time']
mean_twelve = []
for i in range(len(calc_time_twelve)):
    mean_twelve.append(np.mean(calc_time_twelve[i]))
mean_twelve_all = np.mean(mean_twelve)
std_twelve = np.std(calc_time_twelve)
max_twelve = np.max(calc_time_twelve)

#N = 16
calc_time_sixteen = N_sixteen['calculation_time']
mean_sixteen = []
for i in range(len(calc_time_sixteen)):
    mean_sixteen.append(np.mean(calc_time_sixteen[i]))
mean_sixteen_all = np.mean(mean_sixteen)
std_sixteen = np.std(calc_time_sixteen)
max_sixteen = np.max(calc_time_sixteen)

#N = 20
calc_time_twenty = N_twenty['calculation_time']
mean_twenty = []
for i in range(len(calc_time_twenty)):
    mean_twenty.append(np.mean(calc_time_twenty[i]))
mean_twenty_all = np.mean(mean_twenty)
std_twenty = np.std(calc_time_twenty)
max_twenty = np.max(calc_time_twenty)

#N = 22
calc_time_twentytwo = N_twentytwo['calculation_time']
mean_twentytwo = []
for i in range(len(calc_time_twentytwo)):
    mean_twentytwo.append(np.mean(calc_time_twentytwo[i]))
mean_twentytwo_all = np.mean(mean_twentytwo)
std_twentytwo = np.std(calc_time_twentytwo)
max_twentytwo = np.max(calc_time_twentytwo)

deviation = [std_one, std_four, std_six, std_eight, std_twelve, std_sixteen, std_twenty, std_twentytwo]
times = [mean_one_all, mean_four_all, mean_six_all, mean_eight_all, mean_twelve_all, mean_sixteen_all, mean_twenty_all, mean_twentytwo_all]
N = [6, 8, 12, 16, 20, 22]
#calculation of the average closed loop cost
#N=1
J_one = N_one['closed_loop_cost']
J_mean_one = []
for i in range(len(J_one)):
    J_mean_one.append(np.mean(J_one[i]))
J_mean_one_all = statistics.mean(J_mean_one)
J_one_std = np.std(J_mean_one)

#N=4
J_four = N_four['closed_loop_cost']
J_mean_four = []
for i in range(len(J_four)):
    J_mean_four.append(np.mean(J_four[i]))
J_mean_four_all = statistics.mean(J_mean_four)
J_four_std = np.std(J_mean_four)

#N=6
J_six = N_six['closed_loop_cost']
J_mean_six = []
for i in range(len(J_six)):
    J_mean_six.append(np.mean(J_six[i]))
J_mean_six_all = statistics.median(J_mean_six)
J_std_six = np.std(J_mean_six)
#N=8
J_eight = N_eight['closed_loop_cost']
J_mean_eight = []
for i in range(len(J_eight)):
    J_mean_eight.append(np.mean(J_eight[i]))
J_mean_eight_all = np.mean(J_mean_eight)
J_std_eight = np.std(J_mean_eight)

#N=12
J_twelve = N_twelve['closed_loop_cost']
J_mean_twelve = []
for i in range(len(J_twelve)):
    J_mean_twelve.append(np.mean(J_twelve[i]))
J_mean_twelve_all = np.mean(J_mean_twelve)
J_std_twelve = np.std(J_mean_twelve)

#N=16
J_sixteen = N_sixteen['closed_loop_cost']
J_mean_sixteen = []
for i in range(len(J_sixteen)):
    J_mean_sixteen.append(np.mean(J_sixteen[i]))
J_mean_sixteen_all = np.mean(J_mean_sixteen)
J_std_sixteen = np.std(J_mean_sixteen)

#N=20
J_twenty = N_twenty['closed_loop_cost']
J_mean_twenty = []
for i in range(len(J_twenty)):
    J_mean_twenty.append(np.mean(J_twenty[i]))
J_mean_twenty_all = np.mean(J_mean_twenty)
J_std_twenty = np.std(J_mean_twenty)

#N=22
J_twentytwo = N_twentytwo['closed_loop_cost']
J_mean_twentytwo = []
for i in range(len(J_twentytwo)):
    J_mean_twentytwo.append(np.mean(J_twentytwo[i]))
J_mean_twentytwo_all = np.mean(J_mean_twentytwo)
J_std_twentytwo = np.std(J_mean_twentytwo)

#PLC
J_LPC = LPC['closed_loop_cost']
J_mean_LPC = []
for i in range(len(J_LPC)):
    J_mean_LPC.append(np.mean(J_LPC[i]))
J_mean_LPC_all = np.mean(J_mean_LPC)

logic = []
for i in range(len(N)):
    logic.append(J_mean_LPC_all)
J = [J_mean_six_all, J_mean_eight_all, J_mean_twelve_all, J_mean_sixteen_all, J_mean_twenty_all, J_mean_twentytwo_all]
J_std = [J_std_six, J_std_eight, J_std_twelve, J_std_sixteen, J_std_twenty, J_std_twentytwo]

rcParams['font.size'] = 14
rcParams['text.usetex'] = True
#rcParams['legend.handlelength'] = 0

t = np.linspace(0,22, 100)
y_plot = []
for i in range(100):
    y_plot.append(0.0666*np.exp(0.2007*t[i]))

y_error = []
for i in range(len(N)):
    y_error.append(0.0666*exp(0.2007*N[i]))
SE = []
for i in range(len(N)):
    SE.append((y_error[i]-times[i])**2)

MSE = np.mean(SE)

fig, ax = plt.subplots(1,1, sharex=True, figsize=(5.78851, 3.57757))

#ax.plot(N, J, 'ko--', label='Model Predictive Control')
ax.errorbar(N, J, yerr=J_std, marker='o', color='k', linestyle=':')
#ax[0].plot(t, y_plot, 'k:', label = r'MSE={}'.format(np.round(MSE,2)))
#ax.plot(N, logic, 'k-', label='Logic-Based Control')

ax.set_ylabel(r'average closed-loop cost $\bar{J}$ [-]')
ax.set_xlabel(r'prediction horizon $N$ [-]')

#ax.legend(loc='upper right', prop={'size': 10})
fig.tight_layout()
plt.show()

#plt.savefig('C:/Users/HP/Documents/BA/Diagramme/Results/closed-loop_cost_mpc.pdf')