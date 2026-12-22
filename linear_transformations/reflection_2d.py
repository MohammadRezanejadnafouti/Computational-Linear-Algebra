# -------------------------------------------------------------------- #
# Mohammad Rezanejadnafouti (mxr861@case.edu)                          #
# Dept. of Civil Engineering                                           #
# Case Western Reserve University                                      #
# -------------------------------------------------------------------- #

# -------------------------------------------------------------------- #
# Two-dimensional reflection about a line through the origin           #
# Reflection matrix for a prescribed angle                             #
# See Strang (2023), Introduction to Linear Algebra, 6th ed.           #
# -------------------------------------------------------------------- #

import numpy as np

def reflection(v , theta):
    '''This function gets a 2D vector and reflects it across a line through origin wich has
     theta degree in respect to x axis '''
    v = np.array(v)
    
    rad = np.radians(theta)
    cos2theta= np.cos(2*rad)
    sin2theta= np.sin(2*rad)
    #reflection matrix
    R = np.array([[cos2theta , sin2theta],[sin2theta , -cos2theta]])
    reflect = np.matmul(R , v)
    return reflect

#example
v = [1 , 2]
theta = 45
result = reflection(v , theta)
print(f'reflection across 45 degree line is:{result}')
print()
print('reflection across 90 degree line is:' , reflection(v , 90) )
