import subprocess
from pathlib import Path

from business_logic.exceptions import PriceError

FOLDER_CLASS = Path(__file__).resolve().parent.parent / "java_solid" / "out"


class JavaPriceCalculator:
    """Menghitung harga akhir dengan menjalankan modul Java."""

    def hitung(self, kategori: str, harga: int) -> int:
        try:
            proses = subprocess.run(
                ["java", "-cp", str(FOLDER_CLASS), "Hitung", kategori, str(harga)],
                capture_output=True,
                text=True,
                timeout=10,
                check=True,
            )
            return int(proses.stdout.strip())
        except (OSError, subprocess.SubprocessError, ValueError) as error:
            raise PriceError("Modul Java tidak bisa dijalankan, pastikan sudah dikompilasi") from error
