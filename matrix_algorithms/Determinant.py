# -------------------------------------------------------------------- #
# Mohammad Rezanejadnafouti (mxr861@case.edu)                          #
# Dept. of Civil Engineering                                           #
# Case Western Reserve University                                      #
# -------------------------------------------------------------------- #

# -------------------------------------------------------------------- #
# Determinant calculation using Gaussian elimination                   #
# Row exchanges and product of diagonal entries                        #
# See Strang (2023), Introduction to Linear Algebra, 6th ed.           #
# -------------------------------------------------------------------- #

import numpy as np

def det(A): # A is matrix n by n
    '''
    This function calculates the determinant of any matrix n by n using
    the method of A=LU. In fact it turns the matrix A into matrix U then 
    multiply the diagonoal of the matrix by considering the number of swaps
    '''
    n = A.shape[0] # extract the value for n 
    r=0 # the initial row (first row)
    s=0 # number of swap
    A = A.copy().astype(float) # make it float to work for any devision
    for col in range(n): # check columns from column 0
        found_pivot_row = False
        for row in range(r , n): # check rows from row 0
            if A[row , col] !=0:
                    pivot_row = row
                    found_pivot_row = True
                    break
        if found_pivot_row == False:
             continue # if there is no pivot in the current comuns it goes to the next column
        
        if pivot_row != r: # swap pivot row to the top
            
            A[[r , pivot_row]] = A[[pivot_row , r]]
            s = s + 1 # add number of swap

        pivot=A[r , col] # determine pivot element
        for i in range(r + 1,n): # make zero all rows blow the pivot
             if A[i,col]!=0:
                  zeromaker = A[i,col]/pivot
                  A[i,:] = A[i,:] - zeromaker * A[r,:]
        r+=1
        
        if r == n:
            break
    U = A.copy() #produce matrix U
    
    # extract diagonol of U and multiply them
    diag = []
    for i in range(n):
        f= A[i,i]
        diag.append(f)
    product = 1
    for num in diag:
         product =  product * num     
    Determinant= (-1)**s * product #determinant A

    return Determinant 

# # eample
# A =  np.array([[1,1,0,0],[1,1,1,0],[0,1,1,1],[0,0,1,1]])
# a = det(A)
# print(f'Determinant is\n', a)
# #verification
# print('Verification with the built-in NumPy function:')
# print(np.linalg.det(A))

             

