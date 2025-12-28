"""
Analisis Keterkontrolan Sistem Model SECIR
"""

from sympy import Matrix
from src.secir_model import SECIRModel


def analyze_controllability():
    """
    Menganalisis keterkontrolan sistem menggunakan matriks kontrol
    """
    
    model = SECIRModel()
    A = model.get_matrix_A()
    B = model.get_matrix_B()
    
    print("=" * 60)
    print("ANALISIS KETERKONTROLAN SISTEM")
    print("=" * 60)
    
    # Membuat matriks kontrol [B AB A²B A³B A⁴B]
    Mc = Matrix.hstack(
        B,
        A * B,
        A**2 * B,
        A**3 * B,
        A**4 * B
    )
    
    # Hitung rank
    rank_Mc = Mc.rank()
    n = A.shape[0]
    
    print(f"\nDimensi sistem (n): {n}")
    print(f"Rank matriks kontrol: {rank_Mc}")
    
    print("\nMatriks Kontrol Mc:")
    print(Mc)
    
    print("\n" + "=" * 60)
    print("KESIMPULAN:")
    if rank_Mc == n:
        print("Sistem TERKONTROL (rank = n)")
    else:
        print(f"Sistem TIDAK TERKONTROL (rank {rank_Mc} < n {n})")
    print("=" * 60)
    
    return {
        'controllability_matrix': Mc,
        'rank': rank_Mc,
        'dimension': n,
        'is_controllable': rank_Mc == n
    }


if __name__ == "__main__":
    analyze_controllability()
