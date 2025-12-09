import numpy as np

print("\n=== Task 3.1 – dtype, ndim, shape, size ===")

tableau_1d = np.array([1, 2, 3, 4, 5])
tableau_2d = np.array([[1, 2, 3],
                       [4, 5, 6]])

zeros = np.zeros((2, 3))
ones = np.ones((3, 2))
progression = np.arange(0, 10, 2)
linspace = np.linspace(0, 1, 5)

def info(t):
    print(t)
    print("   dtype :", t.dtype)
    print("   ndim  :", t.ndim)
    print("   shape :", t.shape)
    print("   size  :", t.size)
    

print("\n--- Tableau 1D ---")
info(tableau_1d)

print("\n--- Tableau 2D ---")
info(tableau_2d)

print("\n--- np.zeros ---")
info(zeros)

print("\n--- np.ones ---")
info(ones)

print("\n--- np.arange ---")
info(progression)

print("\n--- np.linspace ---")
info(linspace)

print("np.zeros((2,3)) donne des flottants (float64) :")
print("dtype de zeros =", zeros.dtype)

mix = np.array([1, 2, 3.0])
print("\nPromotion automatique : np.array([1, 2, 3.0]) => dtype =", mix.dtype)

print("\nCorrespondance type vs dtype :")
print("type(mix)  =", type(mix))
print("dtype(mix) =", mix.dtype)
