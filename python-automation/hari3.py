from pathlib import Path

def format_ukuran(ukuran_bytes):
    return round(ukuran_bytes / 1024, 2)

folder = Path(".")
daftar = []
total = 0                      # 1. sebelum loop

for item in folder.iterdir():
    if item.is_file():
        ukuran = item.stat().st_size
        daftar.append((item.name, ukuran))
        total = total + ukuran  # 2. di dalam loop

daftar.sort(key=lambda x: x[1], reverse=True)

for nama, ukuran in daftar[:5]:
    print(f"{nama}: {format_ukuran(ukuran)} KB")

print(f"Total: {format_ukuran(total)} KB") 
