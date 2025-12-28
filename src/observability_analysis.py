"""
Analisis Keteramatan Sistem Model SECIR
"""

from sympy import Matrix
from src.secir_model import SECIRModel


def analyze_observability():
    """
    Menganalisis keteramatan sistem menggunakan matriks observasi
    """
    
    model = SECIRModel()
    A = model.get_matrix_A()
    C = model.get_matrix_C()
    
    print("=" * 60)
    print("ANALISIS KETERAMATAN SISTEM")
    print("=" * 60)
    
    # Membuat matriks observasi
    n = A.shape[0]
    Mo = Matrix.vstack(
        C,
        C * A,
        C * A**2,
        C * A**3,
        C * A**4
    )
    
    # Hitung rank
    rank_Mo = Mo.rank()
    
    print(f"\nDimensi sistem (n): {n}")
    print(f"Rank matriks observasi: {rank_Mo}")
    
    print("\nMatriks Observasi Mo:")
    print(Mo)
    
    print("\n" + "=" * 60)
    print("KESIMPULAN:")
    if rank_Mo == n:
        print("Sistem TERAMATI (rank = n)")
    else:
        print(f"Sistem TIDAK TERAMATI (rank {rank_Mo} < n {n})")
    print("=" * 60)
    
    return {
        'observability_matrix': Mo,
        'rank': rank_Mo,
        'dimension': n,
        'is_observable': rank_Mo == n
    }


if __name__ == "__main__":
    analyze_observability()
