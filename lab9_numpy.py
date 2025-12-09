import numpy as np

tableau_1d = np.array([1, 2, 3, 4, 5])
tableau_2d = np.array([[1, 2, 3],
                       [4, 5, 6]])

print("Tableau 1D :", tableau_1d)
print("Tableau 2D :\n", tableau_2d)

zeros = np.zeros(6)
ones = np.ones((2, 3))
arange_tab = np.arange(0, 10, 2)
linspace_tab = np.linspace(0, 1, 5)

print("Zeros :", zeros)
print("Ones :\n", ones)
print("arange :", arange_tab)
print("linspace :", linspace_tab)

def info(t):
    print(t)
    print(" dtype :", t.dtype)
    print(" ndim  :", t.ndim)
    print(" shape :", t.shape)
    print(" size  :", t.size)
    print("----------------------------")

info(tableau_1d)
info(tableau_2d)
info(zeros)
info(ones)
info(arange_tab)
info(linspace_tab)

float_tab = np.array([1, 2, 3], dtype=np.float32)
int_tab = float_tab.astype(np.int32)

print("Tableau float32 :", float_tab)
print("Tableau converti en int32 :", int_tab)
print("Mémoire float32 :", float_tab.nbytes, "octets")
print("Mémoire int32   :", int_tab.nbytes, "octets")

identite = np.eye(4)
full_tab = np.full((2, 2), 7)
reshaped = np.arange(12).reshape(4, 3)

print("Identité :\n", identite)
print("Full :\n", full_tab)
print("Reshape 4x3 :\n", reshaped)

vecteur = np.array([1, 4, 9, 16])
matrice = np.array([[1, 2], [3, 4]])

print("vecteur * 10 :", vecteur * 10)
print("sqrt(vecteur) :", np.sqrt(vecteur))
print("matrice + 5 :\n", matrice + 5)

liste = vecteur.tolist()
tableau_reconverti = np.array(liste)

print("Liste Python :", liste)
print("Reconverti en ndarray :", tableau_reconverti)
