# -------------------------------------------------------------------- #
# Mohammad Rezanejadnafouti (mxr861@case.edu)                          #
# Dept. of Civil Engineering                                           #
# Case Western Reserve University                                      #
# -------------------------------------------------------------------- #

# -------------------------------------------------------------------- #
# Matrix inversion using Gauss-Jordan elimination                      #
# Augmented matrix and elementary row operations                       #
# See Strang (2023), Introduction to Linear Algebra, 6th ed.           #
# -------------------------------------------------------------------- #

import numpy as np
from Determinant import det
from Rank import rank

def inverse(A):
    '''This functio calculates the inverse of a matrix using Gauss Jordan Elimination methode:
    appends identity matrix to A to form [A | I] and finally returns [A^-1 | I]'''
    n = np.shape(A)[0]
    I = np.eye(n,n)
    Agu = np.hstack((A.copy().astype(float) , I.copy().astype(float))) 
    determinant = det(A)
    if determinant == 0:
        raise ValueError('The matrix is not invertable')
        
    
    
#ref
    
    m = Agu.shape[0]  
    row = 0
    for col in range(n):
        pivot_row = None
        for r in range(row , m):
            if Agu[r, col] != 0:
                pivot_row = r
                break
        if pivot_row is None:
            continue

        if pivot_row != row:
            Agu[[row , pivot_row]] = Agu[[pivot_row , row]]

        pivot = Agu[row , col ]
        Agu[row , : ] = Agu[row , : ]/pivot

        for j in range(row + 1 , m):
            Zeromaker = Agu[j , col]
            Agu[j , : ] = Agu[j , : ] - Zeromaker * Agu[row , :]
        row = row + 1
        if row == m:
            break
#rref
    for i in range(m - 1, -1, -1):           # Go from last row up
      for j in range(n):                   # see columns left to right
        if Agu[i, j] == 1:                 # Found pivot in row i
            for k in range(i - 1, -1, -1):     # Eliminate above
                factor = Agu[k, j]
                Agu[k, :] = Agu[k, :] - factor * Agu[i, :]
            break
    A_inverse = Agu[: , n:]      
    return A_inverse


# try:
#     # example
#     A =  np.array([[1,1,0,0],[1,1,1,0],[0,1,1,1],[0,0,1,1]])
#     A_inverse= inverse(A)
#     print('\nThe inverse is:\n' , A_inverse)
    
# #verification
#     print('Verification with the built-in NumPy function:')
#     print(np.linalg.inv(A))
# except ValueError as e:
#     print(e)


  

