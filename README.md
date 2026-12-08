# Kalkulator Subnet IPv4 (CI dengan GitHub Actions)

Aplikasi Python untuk menghitung informasi subnet dari notasi CIDR:
netmask, wildcard, network address, broadcast, rentang host, jumlah host,
cek keanggotaan IP, dan pembagian subnet.

## Menjalankan
```
pip install -r requirements.txt
python -m src.main 192.168.1.10/24
```
Contoh keluaran:
```
Input        : 192.168.1.10/24
Netmask      : 255.255.255.0
Wildcard     : 0.0.0.255
Network      : 192.168.1.0
Broadcast    : 192.168.1.255
Rentang host : 192.168.1.1 - 192.168.1.254
Jumlah host  : 254
```

## Menjalankan test
```
pytest tests/ -v
```

## Pipeline CI
File: `.github/workflows/ci.yml`. Berjalan otomatis pada push dan pull request
ke branch `main`: Checkout -> Setup Python -> Install Dependencies -> Build -> Test.

## Pengujian kedua (sengaja gagal)
1. Di `src/subnet_calc.py`, ubah `usable = total - 2` menjadi `usable = total - 1`.
2. Commit dan push, lalu screenshot status Failed di tab Actions.
3. Kembalikan ke `total - 2`, commit dan push lagi, lalu screenshot status sukses.
