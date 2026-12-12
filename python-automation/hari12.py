def cek_disk(persen):      # def = "buat fungsi", persen = input
    if persen > 90:        # tanya: apakah persen lebih dari 90?
        return "CRITICAL"  # kalau ya: keluarkan "CRITICAL", fungsi berhenti
    elif persen > 80:      # kalau tidak, tanya lagi: lebih dari 80?
        return "WARNING"
    else:                  # kalau semua tidak
        return "OK"

servers = {"web-01": 95,"web-02": 60,"db-01": 82}
for nama, disk in servers.items():
    print(f"{nama}: {cek_disk(disk)}")
def server_bermasalah(servers):
    hasil = [nama for nama, disk in servers.items() if cek_disk(disk) != "OK"]
    return hasil

print(server_bermasalah(servers))

def diagnosa(dns_ok, tcp_ok, http_status):
    if not dns_ok:
        return "Masalah DNS" 
    elif not tcp_ok:
        return "Masalah TCP (Connection refused / port tertutup)"
    elif http_status == 301:
        return "Redirect, cek HTTPS"
    elif http_status == 200:
        return "OK"
    else:
        return f"Masalah HTTP: {http_status}"

print(diagnosa(False, False, 0))
print(diagnosa(True, False, 0))
print(diagnosa(True, True, 301))
print(diagnosa(True, True, 200))
print(diagnosa(True, True, 502))

log = [
    "2026-12-08 10:01:02 INFO  service started",
    "2026-12-08 10:02:15 ERROR ssh connection refused",
    "2026-12-08 10:03:40 WARN  disk 85%",
    "2026-12-08 10:04:11 ERROR timeout on web-02",
]

counts = {}

for line in log:
    level = line.split()[2]
    if level in counts:
        counts[level] = counts[level] + 1
    else:
        counts[level] = 1

print(counts)

for line in log:
	level = line.split()[2]
	if level == "ERROR":
	   print(line)

import shutil
total, used, free = shutil.disk_usage("/")
persen = used / total * 100
status = cek_disk(persen)
print(f"Disk /: {round(persen, 1)}% {status}")

print(int("abc"))

