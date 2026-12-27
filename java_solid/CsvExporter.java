import java.io.IOException;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.ArrayList;
import java.util.List;

/** SRP: hanya menyimpan hasil ke berkas CSV. */
public class CsvExporter implements IDataExporter {
    private final Path berkas;

    public CsvExporter(Path berkas) {
        this.berkas = berkas;
    }

    @Override
    public void simpan(List<Transaksi> daftar) throws IOException {
        List<String> baris = new ArrayList<>();
        baris.add("peserta,kategori,harga_awal,harga_akhir");
        for (Transaksi t : daftar) {
            baris.add(kutip(t.peserta()) + "," + kutip(t.kategori()) + ","
                    + t.hargaAwal() + "," + t.hargaAkhir());
        }
        Files.write(berkas, baris);
    }

    private String kutip(String teks) {
        return "\"" + teks.replace("\"", "\"\"") + "\"";
    }
}
