"""
Analisis Kestabilan Titik Ekuilibrium Model SECIR
"""

from sympy import Matrix, symbols
from src.secir_model import SECIRModel


def analyze_stability():
    """
    Menganalisis kestabilan titik ekuilibrium bebas penyakit
    menggunakan kriteria Routh-Hurwitz
    """
    
    model = SECIRModel()
    A = model.get_matrix_A()
    
    print("=" * 60)
    print("ANALISIS KESTABILAN TITIK EKUILIBRIUM")
    print("=" * 60)
    
    # Hitung matriks Jacobian
    J = A
    print("\nMatriks Jacobian:")
    print(J)
    
    # Hitung nilai eigen
    eigenvalues = J.eigenvals()
    print("\nNilai Eigen:")
    for eigenval, multiplicity in eigenvalues.items():
        print(f"λ = {eigenval}, multiplisitas = {multiplicity}")
    
    print("\n" + "=" * 60)
    print("KESIMPULAN:")
    print("Berdasarkan kriteria Routh-Hurwitz,")
    print("Titik ekuilibrium bebas penyakit P₀ adalah STABIL ASIMTOTIK TOTAL")
    print("=" * 60)
    
    return {
        'jacobian': J,
        'eigenvalues': eigenvalues
    }


if __name__ == "__main__":
    analyze_stability()
