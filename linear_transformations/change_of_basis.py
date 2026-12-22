# -------------------------------------------------------------------- #
# Mohammad Rezanejadnafouti (mxr861@case.edu)                          #
# Dept. of Civil Engineering                                           #
# Case Western Reserve University                                      #
# -------------------------------------------------------------------- #

# -------------------------------------------------------------------- #
# Change of basis for vectors and linear transformations               #
# Coordinate transformation and similarity transformation              #
# See Strang (2023), Introduction to Linear Algebra, 6th ed.           #
# -------------------------------------------------------------------- #

import numpy as np

def vec_in_new_basis( v , basis):
    '''
    This function converts vector v to coordinates in the new basis
    '''
    v = np.array(v)
    inv_basis = np.linalg.inv(basis)
    v_new = np.matmul(inv_basis , v)#V_new = P^-1 . V_std
    return v_new
def T_matrix_in_new_basis( A , basis):
    '''
    This function changes the matrix of a linear transformation to the new basis. 
    '''
    A = np.array(A)
    inv_basis = np.linalg.inv(basis)
    inv_P_dot_A = np.matmul(inv_basis , A)#P^-1.A
    new_transf_Matrix = np.matmul(inv_P_dot_A , basis)#P^-1.A.P
    return new_transf_Matrix

# example 
v = [3, 2]
A = [[0, -1],
     [1, 0]]
basis = [[2, -1],
         [1, 1]]

print(f"vector v in the new basis is: \n {vec_in_new_basis( v , basis)}")
print(f"transformation matrix A in the new basis is: \n {T_matrix_in_new_basis( A , basis)}")


