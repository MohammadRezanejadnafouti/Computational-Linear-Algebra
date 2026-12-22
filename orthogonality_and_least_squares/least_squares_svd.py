# -------------------------------------------------------------------- #
# Mohammad Rezanejadnafouti (mxr861@case.edu)                          #
# Dept. of Civil Engineering                                           #
# Case Western Reserve University                                      #
# -------------------------------------------------------------------- #

# -------------------------------------------------------------------- #
# Least-squares solution using singular value decomposition            #
# SVD reconstruction and pseudoinverse for nonzero singular values     #
# See Strang (2023), Introduction to Linear Algebra, 6th ed.           #
# -------------------------------------------------------------------- #

import numpy as np

def least_squares_svd(A, b):
    """
    Solves the least-squares problem Ax = b using SVD:
    x = V * sigma^+ * U^T * b
    """
    #SVD
    U , sigma , VT = np.linalg.svd(A  , full_matrices=False)

    Psigma = np.diag(1/sigma)#sigma^+ or Σ^+
    sigma = np.diag(sigma)
    U_prod_sigma = np.matmul(U , sigma)
    SVD = np.matmul(U_prod_sigma, VT) 
    
    #least square
    transpose_U = np.transpose(U) #U^T
    V = np.transpose(VT)
    #pseudoinverse of A (V * sigma^+ * U^T)
    V_prod_Psigma = np.matmul(V , Psigma)
    A_pseudo = np.matmul(V_prod_Psigma , transpose_U)
    # A^+ * b
    x = np.matmul(A_pseudo , b)
    return SVD , x

#example
#example
A = np.array([
    [1, -3],
    [1, 1],
    [1, 2]
])
b = np.array([-1, 0, 1])

SVD , x = least_squares_svd(A, b)

print("Least-squares solution x:\n", x)
print("SVD id:\n", SVD)



