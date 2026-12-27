public class UmumTax implements ITaxCalculator {
    @Override
    public long hitungHargaAkhir(long harga) {
        return harga;
    }

    @Override
    public String nama() {
        return "Umum";
    }
}
