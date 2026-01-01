import numpy as np
from matplotlib import pyplot as plt

"""
We declare the constant values we will use for the simulation
- the top event is the failure of the ventilation system
- F_1 is the main fan failure
- F_2 is the backup fan failure
- F_3 is the electrical power supply failure
- c_i is the cost related to the event F_i; i={1,2,3}
- c_top is the cost related to an occurrence of the top event
- p_i is the mean annual number of occurrence of failure F_i; i={1,2,3}
"""
c_1=15000 
c_2=12000
c_3=8000
c_top=250000
p_1=0.6
p_2=0.4
p_3=0.2


X=[]
for i in range(1000):
  annual_expenses_record=[]
  for j in range(120):# 120 because the experience is conducted over 10 years and each year has 12 months
    monthly_expense=0
    F_1=np.random.poisson(lam=p_1/12) # We divide by 12 to obtain the mean number of occurrence over a month
    F_2=np.random.poisson(lam=p_2/12)
    F_3=np.random.poisson(lam=p_3/12)
    if(F_1):
      monthly_expense+=c_1
    if(F_2):
      monthly_expense+=c_2
    if(F_3):
      monthly_expense+=c_3
    if((F_1 and F_2) or F_3):
      monthly_expense+=c_top
    if(len(annual_expenses_record)>0):
      annual_expenses_record.append(monthly_expense+annual_expenses_record[-1])
    else:
      annual_expenses_record.append(monthly_expense)
  X.append(annual_expenses_record)

X=np.array(X)

plt.figure(figsize=(8,6))
plt.style.use('ggplot')
median=np.percentile(X,50,method='nearest',axis=0)
best_case_scenario=np.percentile(X,10,method='nearest',axis=0)
worst_case_scenario=np.percentile(X,90,method='nearest',axis=0)
for i in range(X.shape[0]):
  plt.plot(X[i,:],c=(np.random.rand(),np.random.rand(),np.random.rand(),0.1))
plt.plot(best_case_scenario,c=(0.0,1.0,0.0),lw=2,label='Best case scenario')
plt.plot(worst_case_scenario,c='r',lw=2, label="Worst case scenario")
plt.plot(median,c='b',lw=2, label="Typical scenario")
plt.legend(loc="upper left")
plt.title("Monte Carlo Simulation")
plt.xlabel("Time (months)")
plt.ylabel("Cumulative Costs ($)")
plt.savefig("simulation_plot.png")
plt.show()
