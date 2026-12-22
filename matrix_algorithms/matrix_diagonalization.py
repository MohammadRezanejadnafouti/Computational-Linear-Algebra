# -------------------------------------------------------------------- #
# Mohammad Rezanejadnafouti (mxr861@case.edu)                          #
# Dept. of Civil Engineering                                           #
# Case Western Reserve University                                      #
# -------------------------------------------------------------------- #

# -------------------------------------------------------------------- #
# Matrix diagonalization by eigenvectors and eigenvalues               #
# Eigenbasis, invertibility check and spectral reconstruction          #
# See Strang (2023), Introduction to Linear Algebra, 6th ed.           #
# -------------------------------------------------------------------- #

import sympy as sp
import numpy as np
from Eigenvectors_Eigenvalues import eigenvalue , eigenvectors 
from Inverse import inverse
from Rank import rank




def diagonolize(A):
    '''The diagonalize of a matrix A is: A=B*D*B^-1'''
    m , n = np.shape(A)
    if m!=n:
        raise ValueError('matrix is not square')
    eigval = eigenvalue(A)
    B = eigenvectors(A,eigval)
    n_B = np.shape(B)[0]
    rank_B = rank(B)
    if rank_B != n_B:
        raise ValueError('matrix is not diagonolizable') #check algebraic and geometric multiplicity
    B_inv = inverse(B)
    D_eigenvals = eigval  
    np_eigenvals = np.array(D_eigenvals)
    D = np.diag(np_eigenvals)
    B_dot_D = np.matmul(B , D)
    diagonol_A = np.matmul(B_dot_D , B_inv)
    return diagonol_A


A = sp.Matrix([[4, 1, 1],[1, 4, 1],[1, 1, 4]])
try:
    diagonal = diagonolize(A)
    print('the diogonal of matrix A is:\n' , diagonal)

except ValueError as e:
    print(e)






