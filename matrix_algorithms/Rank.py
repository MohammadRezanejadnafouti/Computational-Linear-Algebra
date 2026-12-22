# -------------------------------------------------------------------- #
# Mohammad Rezanejadnafouti (mxr861@case.edu)                          #
# Dept. of Civil Engineering                                           #
# Case Western Reserve University                                      #
# -------------------------------------------------------------------- #

# -------------------------------------------------------------------- #
# Matrix rank estimation using row reduction                           #
# Row echelon and reduced row echelon operations                       #
# See Strang (2023), Introduction to Linear Algebra, 6th ed.           #
# -------------------------------------------------------------------- #

import numpy as np

def rank(A):
    '''this function calculate rref of a matrix then get summation of each row.
    it should not be zero if it is a pivot row'''

#ref
    A = np.array(A , dtype=float)
    m , n = A.shape
    row = 0
    for col in range(n):
        pivot_row = None
        for r in range(row , m):
            if A[r, col] != 0:
                pivot_row = r
                break
        if pivot_row is None:
            continue

        if pivot_row != row:
            A[[row , pivot_row]] = A[[pivot_row , row]]

        pivot = A[row , col ]
        A[row , : ] = A[row , : ]/pivot

        for j in range(row + 1 , m):
            Zeromaker = A[j , col]
            A[j , : ] = A[j , : ] - Zeromaker * A[row , :]
        row = row + 1
        if row == m:
            break
#rref
    for i in range(m - 1, -1, -1):           # Go from last row up
      for j in range(n):                   # see columns left to right
        if A[i, j] == 1:                 # Found pivot in row i
            for k in range(i - 1, -1, -1):     # Eliminate above
                factor = A[k, j]
                A[k, :] = A[k, :] - factor * A[i, :]
            break
    rref_A = A
    not_pivot = 0      
    for s in range(0 , m):
        sumiation = np.sum(rref_A[s , :])
        if sumiation == 0:
            not_pivot += 1
    Rank = m - not_pivot

    return Rank

     
# #example   
# A = [
#     [1,2,1,4,6],
#     [0,0,1,1,2],
#     [0,0,0,1,1],
#     [0,0,0,0,1],
#     [0,0,0,0,0]
#     ]
# r = rank(A)
# print("matrix rank is:", r)
# #verification
# print('Verification with the built-in NumPy function:', np.linalg.matrix_rank(A))




