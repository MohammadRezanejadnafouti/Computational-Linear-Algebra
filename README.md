# Computational Linear Algebra

## Overview
Educational Python implementations of linear algebra concepts, inspired by Gilbert Strang's *Introduction to Linear Algebra*, sixth edition. The collection combines NumPy-based examples with explicit row-operation algorithms and symbolic computation using SymPy.

## Matrix Properties

| Script | Topic |
| --- | --- |
| `matrix_analysis.py` | Matrix properties using NumPy |
| `symmetric_skew_decomposition.py` | Symmetric and skew-symmetric matrix decomposition |
| `positive_definite.py` | Leading principal minors, pivots, and eigenvalues |
| `linear_independence.py` | Rank-based linear independence test |

## Matrix Algorithms

| Script | Topic |
| --- | --- |
| `Determinant.py` | Determinant via elimination and row swaps |
| `Inverse.py` | Gauss–Jordan matrix inversion |
| `Rank.py` | Rank estimation through row reduction |
| `Eigenvectors_Eigenvalues.py` | Symbolic characteristic polynomial, eigenvalues and eigenvectors |
| `matrix_diagonalization.py` | Eigenbasis and spectral reconstruction |

The four imported module filenames are retained so their original imports work unchanged. Keep these scripts together in `matrix_algorithms/`.

## Orthogonality and Least Squares

| Script | Topic |
| --- | --- |
| `orthogonal_projection.py` | Projection onto a line or full-column-rank subspace |
| `gram_schmidt.py` | Orthogonal and orthonormal vector sets |
| `least_squares_svd.py` | SVD-based least squares |

## Linear Transformations

| Script | Topic |
| --- | --- |
| `change_of_basis.py` | Change of basis and similarity transformation |
| `rotation_2d_3d.py` | Planar rotation and spatial axis-angle rotation |
| `yaw_pitch_roll_3d.py` | Composite spatial rotation |
| `reflection_2d.py` | Planar reflection |

## Requirements

Python, NumPy and SymPy.

```bash
pip install -r requirements.txt
```

## Examples

From the repository root:

```bash
python matrix_properties/matrix_analysis.py
python matrix_algorithms/matrix_diagonalization.py
python orthogonality_and_least_squares/least_squares_svd.py
python linear_transformations/rotation_2d_3d.py
```

Some matrix-algorithm files define reusable functions with their demo calls commented out.

## Scope and Limitations

These are educational implementations, not general-purpose numerical libraries. Explicit algorithms use exact zero/pivot comparisons and may require tolerance and stability improvements. The rank routine counts rows by their sums, which can misclassify a nonzero row whose entries sum to zero. The matrix-analysis example assumes a square matrix for the inverse check. Positive-definiteness checks assume a real symmetric matrix; the least-squares and projection routines assume suitable nonzero singular values and full column rank, respectively. Gram–Schmidt assumes independent input vectors. The symbolic eigensolver has limited handling of complex eigenvectors and general symbolic/numerical cases. The diagonalization routine reconstructs the original matrix from its eigenbasis and diagonal matrix rather than returning that diagonal matrix directly. The dependency check returns True for independent vectors. Input validation and general-case verification remain future work.

## Reference

Strang, G. (2023). *Introduction to Linear Algebra* (6th ed.). Wellesley-Cambridge Press. ISBN 978-1-7331466-7-8.

[Official book website](https://math.mit.edu/~gs/linearalgebra/ila6/indexila6.html)

## Author

Mohammad Rezanejadnafouti  
Department of Civil Engineering  
Case Western Reserve University  
Email: mxr861@case.edu
