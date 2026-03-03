"""
Fisier principal pentru rularea aplicatiei.
"""

from distance_module import (
    citire_vectori_din_fisier,
    manhattan_manual,
    manhattan_scipy
)


def main():
    """
    Functia principala a programului.
    """
    v1, v2 = citire_vectori_din_fisier("input.txt")

    dist_manual = manhattan_manual(v1, v2)
    dist_scipy = manhattan_scipy(v1, v2)

    print("Vector 1:", v1)
    print("Vector 2:", v2)
    print("Distanta Manhattan (manual):", dist_manual)
    print("Distanta Manhattan (scipy):", dist_scipy)


if __name__ == "__main__":
    main()
