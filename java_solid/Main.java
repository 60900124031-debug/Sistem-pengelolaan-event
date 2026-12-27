import java.io.IOException;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.List;

public class Main {
    public static void main(String[] args) throws IOException {
        Path folder = Files.createDirectories(Path.of("output"));
        IReportGenerator laporan = new ConsoleReportGenerator();
        List<ITaxCalculator> semua = List.of(new UmumTax(), new MahasiswaTax(), new EarlyBirdTax());

        System.out.println("== OCP, LSP, polymorphism: kode pemanggil yang sama ==");
        for (ITaxCalculator kalkulator : semua) {
            IDataExporter csv = new CsvExporter(folder.resolve(
                    kalkulator.getClass().getSimpleName() + ".csv"));
            Transaksi t = new RegistrationProcessor(kalkulator, laporan, csv).proses("Budi", 100_000);
            periksa(t.hargaAkhir() >= 0 && t.hargaAkhir() <= t.hargaAwal(), "kontrak " + t.kategori());
        }

        System.out.println("\n== DIP dan ISP: ganti penyimpanan CSV menjadi JSON ==");
        IDataExporter json = new JsonExporter(folder.resolve("transaksi.json"));
        new RegistrationProcessor(new MahasiswaTax(), laporan, json).proses("Ani", 75_000);
        periksa(Files.exists(folder.resolve("transaksi.json")), "berkas JSON dibuat");

        System.out.println("\n== Validasi ==");
        try {
            new RegistrationProcessor(new UmumTax(), laporan, json).proses("Ani", -1);
            periksa(false, "harga minus ditolak");
        } catch (IllegalArgumentException e) {
            periksa(true, "harga minus ditolak");
        }
    }

    private static void periksa(boolean benar, String nama) {
        System.out.println((benar ? "  [LULUS] " : "  [GAGAL] ") + nama);
    }
}
