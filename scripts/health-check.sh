#!/bin/bash
echo "=== HEALTH CHECK ==="
echo "Waktu: $(date)"
echo "Disk:"
./cek-disk.sh
echo "Service SSH:"
systemctl is-active ssh
echo "=== SELESAI ==="
