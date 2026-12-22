# -------------------------------------------------------------------- #
# Mohammad Rezanejadnafouti (mxr861@case.edu)                          #
# Dept. of Civil Engineering                                           #
# Case Western Reserve University                                      #
# -------------------------------------------------------------------- #

# -------------------------------------------------------------------- #
# Orthogonal projection onto a column space                            #
# Projection onto a line or a full-column-rank subspace                #
# See Strang (2023), Introduction to Linear Algebra, 6th ed.           #
# -------------------------------------------------------------------- #

import numpy as np

def project_vec_general(A, b):
    '''
    This function projects vector b onto the subspace spanned by columns of A.
    If A has only one column (a single vector), projection is onto the line.
    If A has multiple columns, projection is onto the plane.
    '''
    b = b.reshape(-1, 1)
    A = np.atleast_2d(A)
    
    if A.shape[1] == 1:
        # projection onto line (a^T.b)a/(a^T​⋅a) 
        a = A[:, 0].reshape(-1, 1)
        if np.all(a == 0):
            raise ValueError('Cannot project onto the zero vector')
        else:
            transpose_a = np.transpose(a)
            projection = (np.dot(transpose_a, b) / np.dot(transpose_a, a)) * a
            
    else:
        # projection onto plane A.(A^T.A)^−1.A^T.b
        transpose_A = np.transpose(A)
        transpose_A_dot_A = np.matmul(transpose_A, A)
        det = np.linalg.det(transpose_A_dot_A)
        if np.isclose(det, 0):
            raise ValueError('Column vectors are dependent and not invertible')
        else:
            inv_t_A_d_A = np.linalg.inv(transpose_A_dot_A)
            A_dot_A_inv = np.matmul(A, inv_t_A_d_A)
            project_mtrx = np.matmul(A_dot_A_inv, transpose_A)
            projection = np.matmul(project_mtrx, b)
            

    return projection


# example_line

A_line = np.array([[1], [2], [2]])
b = np.array([1, 1, 1])
try:
    proj_line= project_vec_general(A_line, b)
    print('Projection vector b onto line a is:\n', proj_line)
except ValueError as e:
    print(e)

# example_plane

A_plane = np.array([[1, 0], [1, 1], [1, 2]])
b = np.array([6, 0, 0])
try:
    proj_plane = project_vec_general(A_plane, b)
    print('\nProjection vector b onto plane A is:\n', proj_plane)
except ValueError as e:
    print(e)

