import json
from datetime import datetime
from pathlib import Path

LOG_FILE = Path("logs/evaluator.log")


def write_log(layanan, percobaan, status, fallback=False, pesan=""):
    LOG_FILE.parent.mkdir(exist_ok=True)
    catatan = {
        "waktu": datetime.now().isoformat(timespec="seconds"),
        "layanan": layanan,
        "percobaan": percobaan,
        "status": status,
        "fallback_aktif": fallback,
        "pesan": pesan,
    }
    with LOG_FILE.open("a", encoding="utf-8") as file:
        file.write(json.dumps(catatan) + "\n")
