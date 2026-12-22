# -------------------------------------------------------------------- #
# Mohammad Rezanejadnafouti (mxr861@case.edu)                          #
# Dept. of Civil Engineering                                           #
# Case Western Reserve University                                      #
# -------------------------------------------------------------------- #

# -------------------------------------------------------------------- #
# Two- and three-dimensional vector rotations                          #
# Coordinate-axis rotations and Rodrigues' rotation formula            #
# See Strang (2023), Introduction to Linear Algebra, 6th ed.           #
# -------------------------------------------------------------------- #

import numpy as np

# 2D Rotation
def rotate_2d(point, theta):
    """
    Rotates a 2D point by an angle theta (in radians).
    """
    R = np.array([[np.cos(theta), -np.sin(theta)], 
                  [np.sin(theta), np.cos(theta)]])
    rotated_point = np.dot(R, point)
    return rotated_point

# 3D Rotation
def rotate_3d(point, theta, axis='z'):
    """
    Rotates a 3D point around the given axis (x, y, z, or custom axis) by an angle theta (in radians).
    """
    point = np.array(point)

    # Rotation matrix for different axes
    if axis == 'x':
        R = np.array([[1, 0, 0], 
                      [0, np.cos(theta), -np.sin(theta)], 
                      [0, np.sin(theta), np.cos(theta)]])
    elif axis == 'y':
        R = np.array([[np.cos(theta), 0, np.sin(theta)], 
                      [0, 1, 0], 
                      [-np.sin(theta), 0, np.cos(theta)]])
    elif axis == 'z':
        R = np.array([[np.cos(theta), -np.sin(theta), 0], 
                      [np.sin(theta), np.cos(theta), 0], 
                      [0, 0, 1]])
    else:
        # Rodrigues' rotation formula for a custom axis
        axis = np.array(axis)
        axis = axis / np.linalg.norm(axis)  # Normalize the axis
        K = np.array([[0, -axis[2], axis[1]], 
                      [axis[2], 0, -axis[0]], 
                      [-axis[1], axis[0], 0]])  # Cross-product matrix

        # Rodrigues' rotation matrix
        R = np.eye(3) + np.sin(theta) * K + (1 - np.cos(theta)) * np.dot(K, K)

    rotated_point = np.dot(R, point)
    return rotated_point

# Example Usage

# 2D Rotation
point_2d = [1, 0]  # Point (1, 0) in 2D
theta_2d = np.radians(90)  # 90 degrees in radians
rotated_2d = rotate_2d(point_2d, theta_2d)
print(f"2D rotated point: {rotated_2d}")

# 3D Rotation
point_3d = [1, 0, 0]  # Point (1, 0, 0) in 3D

# Rotation around X-axis
theta_3d = np.radians(90)  # 90 degrees in radians
rotated_3d_x = rotate_3d(point_3d, theta_3d, axis='x')
print(f"3D rotated point around X-axis: {rotated_3d_x}")

# Rotation around Y-axis
rotated_3d_y = rotate_3d(point_3d, theta_3d, axis='y')
print(f"3D rotated point around Y-axis: {rotated_3d_y}")

# Rotation around Z-axis
rotated_3d_z = rotate_3d(point_3d, theta_3d, axis='z')
print(f"3D rotated point around Z-axis: {rotated_3d_z}")

# Rotation around a custom axis (1, 1, 0)
axis_custom = [1, 1, 0]
rotated_3d_custom = rotate_3d(point_3d, theta_3d, axis=axis_custom)
print(f"3D rotated point around custom axis (1, 1, 0): {rotated_3d_custom}")
