# -------------------------------------------------------------------- #
# Mohammad Rezanejadnafouti (mxr861@case.edu)                          #
# Dept. of Civil Engineering                                           #
# Case Western Reserve University                                      #
# -------------------------------------------------------------------- #

# -------------------------------------------------------------------- #
# Gram-Schmidt orthogonalization of independent vectors                #
# Construction of orthogonal and orthonormal vectors                   #
# See Strang (2023), Introduction to Linear Algebra, 6th ed.           #
# -------------------------------------------------------------------- #

import numpy as np

def gram_schmidt(V):
    """
    this function gets any vector with nay dimension and
    then calculates U and Q wich are orthogonal and orthonorma maticies
    """
    V = V.astype(float)  
    n, d = V.shape
    U = np.zeros((n, d))
    Q = np.zeros((n, d))
    

    for k in range(n):
        u = V[k].copy()
        for j in range(k):
            proj = np.dot(u, U[j]) / np.dot(U[j], U[j]) * U[j]
            u -= proj
        U[k] = u
        Q[k] = u / np.linalg.norm(u)

    return U, Q

#example
V = np.array([[1,1,1],[1, 0, 2]
], dtype=float)


U, Q = gram_schmidt(V)

print("Orthogonal:")
print(U)
print("Orthonormal:")
print(Q)
