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

