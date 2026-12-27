/** SRP: hanya mencetak laporan. */
public class ConsoleReportGenerator implements IReportGenerator {
    @Override
    public void cetak(Transaksi t) {
        System.out.println(t.peserta() + " | " + t.kategori()
                + " | awal Rp" + t.hargaAwal() + " | bayar Rp" + t.hargaAkhir());
    }
}
