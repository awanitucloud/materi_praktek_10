from pathlib import Path
import csv

#
# KESALAHANNYA ADA DI SINI
# Pastikan dictionary kamu sama persis seperti ini,
# tanpa spasi ekstra di dalam tanda kutip.
#
DEFAULT_WEIGHTS = {
    "quiz": 0.15,
    "assignment": 0.25,
    "mid": 0.25,
    "final": 0.35,
}

def load_grades(path):
    """Muat data nilai dari CSV ke list of dict."""
    p = Path(path)
    # skipinitialspace=True PENTING untuk data CSV
    with p.open(encoding="utf-8") as f:
        return list(csv.DictReader(f, skipinitialspace=True))

def compute_final_grade(row, weights=None):
    """Hitung nilai akhir berbobot (0..100)."""
    if weights is None:
        weights = DEFAULT_WEIGHTS
    
    q = float(row.get("quiz", 0) or 0)
    a = float(row.get("assignment", 0) or 0)
    m = float(row.get("mid", 0) or 0)
    f = float(row.get("final", 0) or 0)
    
    # Baris ini yang menyebabkan error jika "quiz" tidak ada di DEFAULT_WEIGHTS
    score = (q * weights["quiz"] + a * weights["assignment"] + 
             m * weights["mid"] + f * weights["final"])
    
    return round(score, 2)