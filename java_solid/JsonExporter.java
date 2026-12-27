import java.io.IOException;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.ArrayList;
import java.util.List;

/** SRP: hanya menyimpan hasil ke berkas JSON. */
public class JsonExporter implements IDataExporter {
    private final Path berkas;

    public JsonExporter(Path berkas) {
        this.berkas = berkas;
    }

    @Override
    public void simpan(List<Transaksi> daftar) throws IOException {
        List<String> baris = new ArrayList<>();
        for (Transaksi t : daftar) {
            baris.add("  {\"peserta\": " + kutip(t.peserta()) + ", \"kategori\": " + kutip(t.kategori())
                    + ", \"harga_awal\": " + t.hargaAwal() + ", \"harga_akhir\": " + t.hargaAkhir() + "}");
        }
        Files.writeString(berkas, "[\n" + String.join(",\n", baris) + "\n]\n");
    }

    private String kutip(String teks) {
        return "\"" + teks.replace("\\", "\\\\").replace("\"", "\\\"") + "\"";
    }
}
