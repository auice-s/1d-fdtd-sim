import tick_update as update
import matplotlib.pyplot as plt
import math
import pandas as pd


## 
nodes = 100 # rand
ticks = 50 # rand
dif_time=1 # losowa liczba
dif_space=1 # losowa liczba

permeability_0 = 4*(math.pi)*(10**(-7)) # prozni
permeability = permeability_0*1 # przenikalność magnetyczna, mu

permittivity_0 = 8.854*(10**(-12)) # prozni
permittivity = permittivity_0 * 1 # przenikalność elektryczna, epsilon

impedance_0 = math.sqrt(permeability_0/permittivity_0) # eta_0

S_c=1

# żeby nie szlo do inf trzeba spelnic rownanie odpowwiednie (patrz strona 7 -> doczytac)
dif_time=impedance_0*permittivity_0*S_c*dif_space

# creating the dataframe
grid=pd.DataFrame(data={
    "e_y": [0.]*nodes,
    "h_z": [0.]*nodes,
}).transpose()


# test test test
t=0
fig,axs=plt.subplots(25,3)
plt.setp(axs, ylim=(-0.7,0.7))
for j in range(25):
  for i in range(4):
    grid.loc["e_y",50]+=math.exp(-(t-30)**2/100)
    t+=1
    grid=update.closed_domain.tick_update_e(grid,dif_time,dif_space,permittivity)
    grid=update.closed_domain.tick_update_h(grid,dif_time,dif_space,permeability)
  axs[j,0].plot(grid.loc["e_y"])

for j in range(25):
  for i in range(4):
    grid.loc["e_y",50]+=math.exp(-(t-30)**2/100)
    t+=1

    grid=update.closed_domain.tick_update_e(grid,dif_time,dif_space,permittivity)
    grid=update.closed_domain.tick_update_h(grid,dif_time,dif_space,permeability)
  axs[j,1].plot(grid.loc["e_y"])

for j in range(25):
  for i in range(4):
    grid.loc["e_y",50]+=math.exp(-(t-30)**2/100)
    t+=1

    grid=update.closed_domain.tick_update_e(grid,dif_time,dif_space,permittivity)
    grid=update.closed_domain.tick_update_h(grid,dif_time,dif_space,permeability)
  axs[j,2].plot(grid.loc["e_y"])




t=0
grid=pd.DataFrame(data={
    "e_y": [0.]*nodes,
    "h_z": [0.]*nodes,
}).transpose()

ofig,oaxs=plt.subplots(25,3)
plt.setp(oaxs, ylim=(-0.7,0.7))
for j in range(25):
  for i in range(4):
    grid.loc["e_y",50]+=math.exp(-(t-30)**2/100)
    t+=1

    grid=update.open_domain.tick_update_e(grid,dif_time,dif_space,permittivity)
    grid=update.open_domain.tick_update_h(grid,dif_time,dif_space,permeability)
  oaxs[j,0].plot(grid.loc["e_y"])


for j in range(25):
  for i in range(4):
    grid.loc["e_y",50]+=math.exp(-(t-30)**2/100)
    t+=1

    grid=update.open_domain.tick_update_e(grid,dif_time,dif_space,permittivity)
    grid=update.open_domain.tick_update_h(grid,dif_time,dif_space,permeability)
  oaxs[j,1].plot(grid.loc["e_y"])

for j in range(25):
  for i in range(4):
    grid.loc["e_y",50]+=math.exp(-(t-30)**2/100)
    t+=1

    grid=update.open_domain.tick_update_e(grid,dif_time,dif_space,permittivity)
    grid=update.open_domain.tick_update_h(grid,dif_time,dif_space,permeability)
  oaxs[j,2].plot(grid.loc["e_y"])
plt.show()
