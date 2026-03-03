"""
Modul pentru calculul distantei Manhattan intre doi vectori.
Contine implementare manuala si folosind scipy.
"""

from scipy.spatial.distance import cityblock


def citire_vectori_din_fisier(nume_fisier):
    """
    Citeste doi vectori dintr-un fisier text.
    Fisierul trebuie sa contina doua linii,
    fiecare linie reprezentand un vector.
    """
    with open(nume_fisier, "r") as f:
        linii = f.readlines()

    v1 = list(map(float, linii[0].split()))
    v2 = list(map(float, linii[1].split()))

    return v1, v2


def manhattan_manual(v1, v2):
    """
    Calculeaza manual distanta Manhattan dintre doi vectori.
    """
    if len(v1) != len(v2):
        raise ValueError("Vectorii trebuie sa aiba aceeasi dimensiune.")

    suma = 0
    for i in range(len(v1)):
        suma += abs(v1[i] - v2[i])

    return suma


def manhattan_scipy(v1, v2):
    """
    Calculeaza distanta Manhattan folosind functia cityblock din scipy.
    """
    return cityblock(v1, v2)
    