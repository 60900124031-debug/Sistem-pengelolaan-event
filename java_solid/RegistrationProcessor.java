import java.io.IOException;
import java.util.ArrayList;
import java.util.List;

/** SRP: hanya mengatur proses transaksi. DIP: bergantung pada interface. */
public class RegistrationProcessor {
    private final ITaxCalculator kalkulator;
    private final IReportGenerator laporan;
    private final IDataExporter penyimpan;
    private final List<Transaksi> riwayat = new ArrayList<>();

    public RegistrationProcessor(ITaxCalculator kalkulator, IReportGenerator laporan,
                                 IDataExporter penyimpan) {
        this.kalkulator = kalkulator;
        this.laporan = laporan;
        this.penyimpan = penyimpan;
    }

    public Transaksi proses(String peserta, long harga) throws IOException {
        if (peserta == null || peserta.isBlank() || harga < 0) {
            throw new IllegalArgumentException("Nama wajib diisi dan harga tidak boleh minus");
        }
        Transaksi transaksi = new Transaksi(peserta, kalkulator.nama(), harga,
                kalkulator.hitungHargaAkhir(harga));
        riwayat.add(transaksi);
        laporan.cetak(transaksi);
        penyimpan.simpan(riwayat);
        return transaksi;
    }
}
