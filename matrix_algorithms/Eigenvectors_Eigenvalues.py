# -------------------------------------------------------------------- #
# Mohammad Rezanejadnafouti (mxr861@case.edu)                          #
# Dept. of Civil Engineering                                           #
# Case Western Reserve University                                      #
# -------------------------------------------------------------------- #

# -------------------------------------------------------------------- #
# Symbolic eigenvalue and eigenvector computation                      #
# Characteristic polynomial and SymPy nullspace                        #
# See Strang (2023), Introduction to Linear Algebra, 6th ed.           #
# -------------------------------------------------------------------- #


import sympy as sp
import numpy as np

x = sp.Symbol('x')

def eigenvalue(A):  

    ''' this function gets a matrix and calculate its eigenvalues. First of all it produces charactristic polynomial, 
    det(A - lambda * I) = 0 then solves polynomial to get eigenvalues )'''

    n = A.shape[0]
    I = sp.eye(n)
    char_mat = A - x * I

    # Copy for row operations
    A = char_mat.copy()
    r = 0  # current row
    s = 0  # number of swaps

    for col in range(n):
        found_pivot_row = False
        for row in range(r, n):
            if A[row, col] != 0:
                pivot_row = row
                found_pivot_row = True
                break
        if not found_pivot_row:
            continue

        if pivot_row != r:
            A.row_swap(r, pivot_row)
            s += 1

        pivot = A[r, col]
        for i in range(r + 1, n):
            if A[i, col] != 0:
                factor = A[i, col] / pivot
                A[i,:] = A[i,:] - factor * A[r,:]
        r += 1
        if r == n:
            break
    

    # Compute characteristic polynomial
    diag = []
    for i in range(n):
        f= A[i,i]
        diag.append(f)
    product = sp.Mul(*diag)#make list into int
    det_char = (-1)**s * product
    polynomial = sp.simplify(det_char)
    # print("Characteristic Polynomial:", polynomial)
    roots = sp.roots(polynomial, x, multiple=True)#list of all repeated and non repeated roots(lmbda or eigenvalues)
    
    return roots 


def eigenvectors(A, eigenvals_list):
    '''
    This function gets a matrix and its eigenvalues and calculates eigenvectors for that matrix 
    using Pre-calculated eigenvalues. It returns eigenvector for each eigenvalues. 
    '''
    re = []#this check eigenvalues not to be repeated otherwise nullspace produce eigenvectors more than n
    eigenvectors = []
    for i in range(len(eigenvals_list)):
        
        val= eigenvals_list[i]
        eig_matrix = A - val * sp.eye(A.shape[0])
        eigvec = eig_matrix.nullspace()
        if val not in re:
            re.append(val)
            eigenvectors.extend(eigvec)
    numpy_eigenvectors = [np.array(vec, dtype=float).reshape(-1,1) for vec in eigenvectors]#make matrix format in sympy to nympy
    col_vec= np.hstack(numpy_eigenvectors)#each colmn is a eigenvector
           
    return col_vec



# # #example
# A = sp.Matrix([[4, 1, 1],[1, 4, 1],[1, 1, 4]])
# eigenvals_list = eigenvalue(A)
# print("Eigenvalues are:", eigenvals_list)
# eigenvectors_list = eigenvectors(A, eigenvals_list)
# print("Eigenvectors are:", eigenvectors_list)


# # verification
# A = np.array(A , dtype=float)
# eigva , eigve = np.linalg.eig(A)
# print('Verification with the built-in NumPy function:')
# print("eigenvalues are:\n" , eigva)
# print("eigenvectors are:\n" ,eigve )
