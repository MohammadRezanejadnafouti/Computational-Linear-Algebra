# -------------------------------------------------------------------- #
# Mohammad Rezanejadnafouti (mxr861@case.edu)                          #
# Dept. of Civil Engineering                                           #
# Case Western Reserve University                                      #
# -------------------------------------------------------------------- #

# -------------------------------------------------------------------- #
# Positive definiteness checks for symmetric matrices                  #
# Leading principal minors, pivots and eigenvalues                     #
# See Strang (2023), Introduction to Linear Algebra, 6th ed.           #
# -------------------------------------------------------------------- #

import numpy as np

def positive_matrix_check(A):
    '''This function check if a matrix is positive definite. In fact it explore three options
    sub-determinant, pivots and eigenvalues for a matrix. All those must be greater than zero'''
    n = A.shape[0]
    m = A.shape[1]
    if n !=m:
        raise ValueError('The matrix is not square. Positive definiteness can only be checked for square matrices')
    # calculate sub-determinant
    det = []
    for i in range(1 , n+1):
            sub_A = A[0:i , 0:i]
            det_A = np.linalg.det(sub_A)
            if det_A > 0:
                det.append(float(det_A))
            else:
                raise ValueError('one of sub-determinant is not positive. The matrix is not positive definite')
    # calculate pivots
    pivs = [det[0]]
    for j in range(1 , n):
            Denominator = np.prod(pivs)
            pivs_j= det[j]/Denominator
            pivs.append(float(pivs_j))
    if not np.all(np.array(pivs) > 0):
        raise ValueError('one of pivots is not positive. The matrix is not positive definite')
     # calculate eigenvalues
    eig = np.linalg.eigvals(A)
    if not np.all(np.array(eig) > 0):
         raise ValueError('one of eigenvalues is not positive. The matrix is not positive definite')
    
    return det , pivs , eig


# example
A = np.array([[2, -1, 0],
     [-1, 2, -1],
     [0, -1, 2]]) 
try:
    det , pivs , eig = positive_matrix_check(A)
    print ('**The matrix is positive definite**\n')
    print('List of sub-determinant is: \n' , det)
    print('List of pivots is: \n' , pivs)
    print('List of eigenvalues is: \n' , eig)
except ValueError as e:
     print(e)














# A = np.array([[2, -1, 0],
#      [-1, 2, -1],
#      [0, -1, 2]]) 
# try:
#     det , pivs = positive_matrix_check(A)
#     print('List of sub-determinant is: \n' , det)
#     print('List of pivots is: \n' , pivs)
# except ValueError as e:
#      print(e)

