
from matplotlib import pyplot as plt
import numpy as np
import math

GRAVITY = 9.81 # m/s^2


def draw_trajectory(
    p0: np.ndarray, # initial position of the object, vector in meters
    dp0: np.ndarray, # instantaneous velocity of the object, vector in meters per second
    ) -> None:
    NUM_OF_SAMPLES = 100
    
    # norm = math.sqrt(dp0[0]**2+dp0[1]**2)
    # angle = math.atan(dp0[1]/dp0[0])
    
    # must figure out how to describe a parabola using a tangent and the rate of change
    # first, figure out height over time
    # then find height according to position?
    
    STUDY_PERIOD = 1 # seconds
    x = np.linspace(0, STUDY_PERIOD, NUM_OF_SAMPLES) # height over time
    
    # dont know if 5 is a long enough distance, have to calculate the end position
    # x = np.linspace(initial_pos[0], initial_pos[0]+5, NUM_OF_SAMPLES) # height over horizontal position
    
    # the tangent following the initial velocity
    y = x*dp0[1]/dp0[0] + p0[1]
    g = y -GRAVITY*x**2
    d = x*dp0[0] + p0[0]
    
    ax = plt.axes()
    ax.set_aspect("equal", "box")
    # _fig = plt.figure(figsize=(4, 6))
    # plt.plot(d, y)
    # plt.plot(x, g)
    # plt.xlabel("time (s)")
    
    g = g[g>=0]
    
    # fig = plt.figure()
    # fig.tight_layout()
    
    plt.plot(d[:len(g)], g)
    plt.xlabel("distance (m)")
    
    plt.ylabel("height (m)")
    # plt.xlim(left=0)
    # plt.axis("equal")
    plt.show()


draw_trajectory(p0=np.array((0, 4)), 
           dp0=np.array((3, 10)),)
