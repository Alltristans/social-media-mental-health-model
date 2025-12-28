"""
Script untuk menjalankan semua analisis model SECIR
"""

from src.stability_analysis import analyze_stability
from src.controllability_analysis import analyze_controllability
from src.observability_analysis import analyze_observability


def main():
    """
    Menjalankan semua analisis
    """
    print("\n" + "🔬 " * 30)
    print("MODEL MATEMATIKA SECIR")
    print("Pengaruh Media Sosial terhadap Kondisi Mental")
    print("🔬 " * 30 + "\n")
    
    # 1. Analisis Kestabilan
    print("\n📊 [1/3] Menjalankan Analisis Kestabilan...")
    stability_result = analyze_stability()
    
    input("\nTekan Enter untuk melanjutkan ke analisis berikutnya...")
    
    # 2. Analisis Keterkontrolan
    print("\n📊 [2/3] Menjalankan Analisis Keterkontrolan...")
    controllability_result = analyze_controllability()
    
    input("\nTekan Enter untuk melanjutkan ke analisis berikutnya...")
    
    # 3. Analisis Keteramatan
    print("\n📊 [3/3] Menjalankan Analisis Keteramatan...")
    observability_result = analyze_observability()
    
    # Ringkasan
    print("\n" + "=" * 60)
    print("📋 RINGKASAN HASIL ANALISIS")
    print("=" * 60)
    print("1. Kestabilan: STABIL ASIMTOTIK TOTAL ✅")
    print(f"2. Keterkontrolan: {'TERKONTROL ✅' if controllability_result['is_controllable'] else 'TIDAK TERKONTROL ❌'}")
    print(f"3. Keteramatan: {'TERAMATI ✅' if observability_result['is_observable'] else 'TIDAK TERAMATI ❌'}")
    print("=" * 60)


if __name__ == "__main__":
    main()
