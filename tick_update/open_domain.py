"""
This file includes code that updates the grid by one tick, including the possibility of applying an additive source. It assumes assuming that the bordering nodes change their value to the value of the one directly next to them from previous tick. Despite that there can be some field left out, but it is insignificant in comparison to the maximum amplitude that is achived before the impulse reaches the border.

It works good enough only asusuming that Sc==1
"""
import pandas as pd
import math

def tick_update_e(grid : pd.DataFrame, d_time : float, d_space : float, permittivity : float):
  """
  calculates values of electric field vectors half-tick later then the current state, based on the current state of the magnetic field. Returns DataFrame with results.
  """

  
  grid_new=grid.copy()
  
  grid_new.loc["e_y",0]=grid.loc["e_y",1]

  for i in range(grid.shape[1]):

    if not i == 0:
      grid_new.loc["e_y",i]-=((d_time)/(d_space*permittivity))*(grid_new.loc["h_z",i]-grid_new.loc["h_z",i-1])



  return grid_new

def tick_update_h(grid : pd.DataFrame, d_time : float, d_space : float, permeability : float):
  """
  calculates values of magnetic field vectors half-tick later then the current state, based on the current state of the electric field. Returns DataFrame with results.
  """
  
  grid_new=grid.copy()
  
  grid_new.loc["h_z",grid_new.columns[-1]]=grid.loc["h_z",grid_new.columns[-1]-1]

  for i in range(grid.shape[1]):

    if not i == grid_new.columns[-1]:
      grid_new.loc["h_z",i]-=((d_time)/(d_space*permeability))*(grid_new.loc["e_y",i+1]-grid_new.loc["e_y",i])


  return(grid_new)


def tick_source_e(grid : pd.DataFrame, node : int, func, current_tick):
  """
  simulates a source of electric field by adding a value provided by [func] based on the current tick to the value of electric vector in the provided node. Returns the changed DataFrame.  
  """
  grid_new=grid.copy()
  grid_new.loc["e_y",node]+=func(current_tick)
  return grid_new

def tick_update(grid : pd.DataFrame, d_time : float, d_space : float, permittivity : float, permeability : float,source_exists : bool, source_node : int, source_func, tick_current):
  """
  takes a dataframe with the current state of the grid and returns a dataframe that has been progressed by a full tick.
  """
  grid_new=grid.copy()
  if source_exists:
    grid_new=tick_source_e(grid_new,source_node,source_func,tick_current)
  grid_new=tick_update_e(grid_new,d_time,d_space,permittivity)
  grid_new=tick_update_h(grid_new,d_time,d_space,permeability)
  return grid_new
