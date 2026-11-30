#!/bin/bash
pakai=$(df / | awk 'NR==2 {print $5}' | tr -d '%')
if [ "$pakai" -gt 80 ]; then
  echo "PERINGATAN: disk terisi $pakai%"
else
  echo "OK: disk terisi $pakai%"
fi
