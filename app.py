from classkit import (
    load_attendance, compute_attendance_rate,
    load_grades, compute_final_grade,
    build_markdown_report, save_text
)
from classkit.report import letter_grade # Perlu import ini untuk tabel

try:
    from rich import print
    from rich.table import Table
except Exception:
    print = print
    Table = None

def main():
    att = load_attendance("data/attendance.csv")
    grd = load_grades("data/grades.csv")
    
    idx_grades = {}
    for g in grd:
        idx_grades[g["student_id"]] = g
    
    combined = []
    for row in att:
        sid = row["student_id"]
        g = idx_grades.get(sid, {
            "quiz":0,"assignment":0,"mid":0,"final":0,"name":row["name"]
        })
        attendance_rate = compute_attendance_rate(row)
        final_score = compute_final_grade(g)
        combined.append({
            "student_id": sid,
            "name": row["name"],
            "attendance_rate": attendance_rate,
            "final_score": final_score,
        })
    
    if Table:
        table = Table(title="Rekap Kelas")
        table.add_column("NIM")
        table.add_column("Nama")
        table.add_column("Hadir (%)", justify="right")
        table.add_column("Nilai Akhir", justify="right")
        table.add_column("Predikat")
        
        for r in combined:
            table.add_row(
                r["student_id"], r["name"],
                "{:.2f}".format(r["attendance_rate"]),
                "{:.2f}".format(r["final_score"]),
                letter_grade(r["final_score"]) # Memanggil fungsi letter_grade
            )
        print(table)
    else:
        for r in combined:
            print(r)
    
    md = build_markdown_report(combined)
    save_text("out.md", md)
    print("\nLaporan tersimpan di out.md")

if __name__ == "__main__":
    main()