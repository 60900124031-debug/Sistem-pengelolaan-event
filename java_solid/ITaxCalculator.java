/** Kontrak: hasil selalu di antara 0 dan harga awal. */
public interface ITaxCalculator {
    long hitungHargaAkhir(long harga);

    String nama();
}
