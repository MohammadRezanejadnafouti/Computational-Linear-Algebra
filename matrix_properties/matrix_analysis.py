# -------------------------------------------------------------------- #
# Mohammad Rezanejadnafouti (mxr861@case.edu)                          #
# Dept. of Civil Engineering                                           #
# Case Western Reserve University                                      #
# -------------------------------------------------------------------- #

# -------------------------------------------------------------------- #
# Matrix properties and numerical analysis using NumPy                 #
# Shape, symmetry, determinant, inverse, rank and trace                #
# See Strang (2023), Introduction to Linear Algebra, 6th ed.           #
# -------------------------------------------------------------------- #

import numpy as np

def analyze_matrix(M):
    #shape
    rows, cols = M.shape
    if rows == cols:
        print("The matrix is square")
    elif rows == 1:
        print("The matrix is a row vector")
    elif cols == 1:
        print("The matrix is a column vector")
    else:
        print(f"The matrix is rectangular {rows*cols}")
    #transpose
    transpose_M = np.transpose(M)
    print("Transpose matrix M is:\n" ,transpose_M )
    #symmetric and anti- symmetric
    if rows == cols:
        if np.allclose(M ,transpose_M):
            print("Matrix is symmetric")
        elif np.allclose(M , -1 * transpose_M):
            print("Matrix is anti-symmetric")
        else:
            print("Matrix is neither symmetric nor anti-symmetric")
    #determinant
    if rows == cols:
        det= np.linalg.det(M)
        print("The determinant of matrix M is:\n" ,det )
    else:
        print("Matrix is not square, so it cannot be calculated")
    # inverse
    if det != 0:
        inv = np.linalg.inv(M)
        print("The inverse of matrix M is:\n" ,inv )
    else:
        print('matrix M is not invertable')
    # rank
    rank = np.linalg.matrix_rank(M)
    print("The rank of matrix M is:\n" ,rank )
    # orthonormal
    if rows == cols:
        if np.allclose(np.matmul(M , transpose_M),np.eye(rows)) and ( np.matmul(M , transpose_M), np.eye(rows)):
            print('matrix M is orthonormal') 
        else:
            print('matrix M is not orthonormal') 
    # trace
    trace = np.trace(M)
    print("The trace of matrix M is:\n" ,trace )

    return 

# example

M = np.array([[4, 3 , -5], [-2, -4 , 5] , [8 , 8 ,0]])
result = analyze_matrix(M)
