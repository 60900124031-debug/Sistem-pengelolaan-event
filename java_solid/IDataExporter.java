import java.io.IOException;
import java.util.List;

public interface IDataExporter {
    void simpan(List<Transaksi> daftar) throws IOException;
}
