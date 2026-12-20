from casadi import *
import numpy as np
import matplotlib
matplotlib.use('TkAgg')
import matplotlib.pyplot as plt
from matplotlib import rcParams
import json
import statistics

N_pred = [2,4,8,10,20,50,100]

with open('./result_data/ConvergenceStudy_2-N_pred.json') as f:
    N_two = json.load(f)
with open('./result_data/ConvergenceStudy_4-N_pred.json') as f:
    N_four = json.load(f)
with open('./result_data/ConvergenceStudy_8-N_pred.json') as f:
    N_eight = json.load(f)
with open('./result_data/ConvergenceStudy_10-N_pred.json') as f:
    N_ten = json.load(f)
with open('./result_data/ConvergenceStudy_20-N_pred.json') as f:
    N_twenty = json.load(f)
with open('./result_data/ConvergenceStudy_50-N_pred.json') as f:
    N_fifty = json.load(f)
with open('./result_data/ConvergenceStudy_100-N_pred.json') as f:
    N_hundred = json.load(f)


# calculating the average calculation time
#N = 2
calc_time_two = N_two['calculation_time']
mean_two = []
for i in range(len(calc_time_two)):
    mean_two.append(np.mean(calc_time_two[i]))
mean_two_all = np.mean(mean_two)
std_two = np.std(calc_time_two)
max_two = np.max(calc_time_two)

#N = 4
calc_time_four = N_four['calculation_time']
mean_four = []
for i in range(len(calc_time_four)):
    mean_four.append(np.mean(calc_time_four[i]))
mean_four_all = np.mean(mean_four)
std_four = np.std(calc_time_four)
max_four = np.max(calc_time_four)

#N = 8
calc_time_eight = N_eight['calculation_time']
mean_eight = []
for i in range(len(calc_time_eight)):
    mean_eight.append(np.mean(calc_time_eight[i]))
mean_eight_all = np.mean(mean_eight)
std_eight = np.std(calc_time_eight)
max_eight = np.max(calc_time_eight)

#N = 10
calc_time_ten = N_ten['calculation_time']
mean_ten = []
for i in range(len(calc_time_ten)):
    mean_ten.append(np.mean(calc_time_ten[i]))
mean_ten_all = np.mean(mean_ten)
std_ten = np.std(calc_time_ten)
max_ten = np.max(calc_time_ten)

#N = 20
calc_time_twenty = N_twenty['calculation_time']
mean_twenty = []
for i in range(len(calc_time_twenty)):
    mean_twenty.append(np.mean(calc_time_twenty[i]))
mean_twenty_all = np.mean(mean_twenty)
std_twenty = np.std(calc_time_twenty)
max_twenty = np.max(calc_time_twenty)

#N = 20
calc_time_twenty = N_twenty['calculation_time']
mean_twenty = []
for i in range(len(calc_time_twenty)):
    mean_twenty.append(np.mean(calc_time_twenty[i]))
mean_twenty_all = np.mean(mean_twenty)
std_twenty = np.std(calc_time_twenty)
max_twenty = np.max(calc_time_twenty)

#N = 50
calc_time_fifty = N_fifty['calculation_time']
mean_fifty = []
for i in range(len(calc_time_fifty)):
    mean_fifty.append(np.mean(calc_time_fifty[i]))
mean_fifty_all = np.mean(mean_fifty)
std_fifty = np.std(calc_time_fifty)
max_fifty = np.max(calc_time_fifty)

#N = 100
calc_time_hundred = N_hundred['calculation_time']
mean_hundred = []
for i in range(len(calc_time_fifty)):
    mean_hundred.append(np.mean(calc_time_hundred[i]))
mean_hundred_all = np.mean(mean_hundred)
std_hundred = np.std(calc_time_hundred)
max_hundred = np.max(calc_time_hundred)

deviation = [std_two, std_four, std_ten, std_eight, std_ten, std_twenty, std_fifty, std_hundred]
times = [mean_two_all, mean_four_all, mean_ten_all, mean_eight_all, mean_ten_all, mean_twenty_all, mean_fifty_all, mean_hundred_all]

N = [2,4,8,10,20,50,100]
#calculation of the average closed loop cost

#N=2
J_two = N_two['closed_loop_cost']
J_mean_two = []
for i in range(len(J_two)):
    J_mean_two.append(np.mean(J_two[i]))
J_mean_two_all = statistics.mean(J_mean_two)
J_two_std = np.std(J_mean_two)

#N=4
J_four = N_four['closed_loop_cost']
J_mean_four = []
for i in range(len(J_four)):
    J_mean_four.append(np.mean(J_four[i]))
J_mean_four_all = statistics.mean(J_mean_four)
J_four_std = np.std(J_mean_four)

#N=10
J_ten = N_ten['closed_loop_cost']
J_mean_ten = []
for i in range(len(J_ten)):
    J_mean_ten.append(np.mean(J_ten[i]))
J_mean_ten_all = statistics.median(J_mean_ten)
J_std_ten = np.std(J_mean_ten)
#N=8
J_eight = N_eight['closed_loop_cost']
J_mean_eight = []
for i in range(len(J_eight)):
    J_mean_eight.append(np.mean(J_eight[i]))
J_mean_eight_all = np.mean(J_mean_eight)
J_std_eight = np.std(J_mean_eight)

#N=20
J_twenty = N_twenty['closed_loop_cost']
J_mean_twenty = []
for i in range(len(J_twenty)):
    J_mean_twenty.append(np.mean(J_twenty[i]))
J_mean_twenty_all = np.mean(J_mean_twenty)
J_std_twenty = np.std(J_mean_twenty)

#N=50
J_fifty = N_fifty['closed_loop_cost']
J_mean_fifty = []
for i in range(len(J_fifty)):
    J_mean_fifty.append(np.mean(J_fifty[i]))
J_mean_fifty_all = np.mean(J_mean_fifty)
J_std_fifty = np.std(J_mean_fifty)

#N=100
J_hundred = N_hundred['closed_loop_cost']
J_mean_hundred = []
for i in range(len(J_hundred)):
    J_mean_hundred.append(np.mean(J_hundred[i]))
J_mean_hundred_all = np.mean(J_mean_hundred)
J_std_hundred = np.std(J_mean_hundred)

J = [J_mean_two_all, J_mean_four_all, J_mean_eight_all, J_mean_ten_all, J_mean_twenty_all, J_mean_fifty_all, J_mean_hundred_all]
J_std = [J_two_std, J_std_eight, J_std_twenty, J_std_fifty, J_std_twenty, J_std_fifty]

rcParams['font.size'] = 14
#rcParams['text.usetex'] = True
#rcParams['legend.handlelength'] = 0

fig, ax = plt.subplots(1,1, sharex=True, figsize=(5.78851, 3.57757))

ax.plot(N, J, 'ko--', label='Model Predictive Control')
ax.set_ylabel('average closed-loop cost J [-]')
ax.set_xlabel('prediction horizon N [-]')

#ax.legend(loc='upper right', prop={'size': 10})
fig.tight_layout()
plt.show()

#plt.savefig('C:/Users/HP/Documents/BA/Diagramme/Results/closed-loop_cost_mpc.pdf')