# -------------------------------------------------------------------- #
# Mohammad Rezanejadnafouti (mxr861@case.edu)                          #
# Dept. of Civil Engineering                                           #
# Case Western Reserve University                                      #
# -------------------------------------------------------------------- #

# -------------------------------------------------------------------- #
# Linear independence of a set of vectors                              #
# Rank-based independence test using NumPy                             #
# See Strang (2023), Introduction to Linear Algebra, 6th ed.           #
# -------------------------------------------------------------------- #

import numpy as np

def check_dependency(vectors):
    '''
    This function checks if a list of vectors are linearly independent
    '''
    A = np.column_stack(vectors)
    rank = np.linalg.matrix_rank(A)
    n = A.shape[1]
    if n == rank:
        dependency = True
    else:
        dependency = False

    return dependency

#example
v1 = [1,0,0,0]
v2 = [0,1,0,0]
v3 = [0,0,1,0]
v4 = [0,0,0,1]

u1 = [5,3,4]
u2 = [7,2,8]
u3 = [0,0,0]

result = check_dependency(vectors=[v1,v2,v3,v4])
print('The dependency for the given set of vectors are:' , result)
result = check_dependency(vectors=[u1,u2,u3])
print('The dependency for the given set of vectors are:' , result)