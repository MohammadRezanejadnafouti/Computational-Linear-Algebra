# -------------------------------------------------------------------- #
# Mohammad Rezanejadnafouti (mxr861@case.edu)                          #
# Dept. of Civil Engineering                                           #
# Case Western Reserve University                                      #
# -------------------------------------------------------------------- #

# -------------------------------------------------------------------- #
# Three-dimensional rotations using yaw, pitch and roll                #
# Composition of rotation matrices Rz Ry Rx                            #
# See Strang (2023), Introduction to Linear Algebra, 6th ed.           #
# -------------------------------------------------------------------- #

import numpy as np
def rotation(point , r_deg , p_deg , y_deg):
    '''
     This function rotates a 3D point using yaw, pitch, and roll rotations (intrinsic rotations)
    '''
    point = np.array(point)
    R_roll = np.array([[1,0,0], 
                       [0 , np.cos(r_deg) , -np.sin(r_deg)] , 
                       [0 , np.sin(r_deg), np.cos(r_deg)]]) # R_x(gama)
    R_pich = np.array([[np.cos(p_deg) , 0 , np.sin(p_deg)] , 
                       [0,1,0], 
                       [-np.sin(p_deg) , 0 , np.cos(p_deg)]]) # R_y(beta)
    R_yaw = np.array([[np.cos(y_deg), -np.sin(y_deg),0],
                      [np.sin(y_deg),np.cos(y_deg),0],
                      [0,0,1]]) # R_z(alfa)
    R_1 = np.matmul(R_yaw , R_pich ) 
    R_rotation = np.matmul(R_1 , R_roll) # R_x(gama). R_y(beta) . R_z(alfa)

    Rotation = np.matmul(R_rotation , point)
    return Rotation

#example 
point = [2,1,3]
degree_roll = 90
degree_pich = 45
degree_yaw = 30

result = rotation(point , np.radians(90) , np.radians(45) , np.radians(30))
print(f'The rotation of the {point} is:' , result)