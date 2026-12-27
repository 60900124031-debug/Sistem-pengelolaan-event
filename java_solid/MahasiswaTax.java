public class MahasiswaTax implements ITaxCalculator {
    @Override
    public long hitungHargaAkhir(long harga) {
        return harga * 90 / 100;
    }

    @Override
    public String nama() {
        return "Mahasiswa (potongan 10%)";
    }
}
