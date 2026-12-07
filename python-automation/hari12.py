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
