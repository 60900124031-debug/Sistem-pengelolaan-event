public class EarlyBirdTax implements ITaxCalculator {
    @Override
    public long hitungHargaAkhir(long harga) {
        return harga * 85 / 100;
    }

    @Override
    public String nama() {
        return "Early Bird (potongan 15%)";
    }
}
