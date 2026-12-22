# -------------------------------------------------------------------- #
# Mohammad Rezanejadnafouti (mxr861@case.edu)                          #
# Dept. of Civil Engineering                                           #
# Case Western Reserve University                                      #
# -------------------------------------------------------------------- #

# -------------------------------------------------------------------- #
# Decomposition into symmetric and skew-symmetric parts                #
# Explicit matrix transpose and additive decomposition                 #
# See Strang (2023), Introduction to Linear Algebra, 6th ed.           #
# -------------------------------------------------------------------- #

import numpy as np
def decompose(A):
    '''this function gets a matrix, computes its transpose then produces corresponding 
    symmetrica and ant-symetric parts: 1/2*(A + A^T) , 1/2*(A - A^T)
    '''
    A = np.copy(A)
    m,n = np.shape(A)
    
    if m!= n:
        raise ValueError('matrix is not squre')
    A_T = np.zeros_like(A)
    for i in range(m):
        for j in range ( n):
            A_T[j , i] = A[i , j]
    transpose = A_T
    symmetric = 1/2*(A + transpose) 
    anti_symmetric = 1/2*(A - transpose) 
    return symmetric , anti_symmetric

#example
A= np.array([[1,2,3],[4,5,6],[7,8,9]])
symmetric , anti_symmetric = decompose(A)
print('semmetric part is:\n' ,symmetric )
print('anti-semmetric part is:\n' ,anti_symmetric )
#verification done by hand-calculation