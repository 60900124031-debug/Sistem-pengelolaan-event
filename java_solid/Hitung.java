import java.util.Map;

/** Jembatan untuk aplikasi web: java Hitung <kategori> <harga> */
public class Hitung {
    private static final Map<String, ITaxCalculator> KALKULATOR = Map.of(
            "umum", new UmumTax(),
            "mahasiswa", new MahasiswaTax(),
            "earlybird", new EarlyBirdTax());

    public static void main(String[] args) {
        System.out.println(KALKULATOR.get(args[0]).hitungHargaAkhir(Long.parseLong(args[1])));
    }
}
