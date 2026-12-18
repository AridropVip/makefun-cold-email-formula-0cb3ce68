# NOTES — u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68

- Bounty: The Cold-Email Subject Line Formula
- Deadline: 2026-12-20 07:05 WIB
- Judul usulan: Saw It, Want It, Without the Pain
- Repo usulan: AridropVip/makefun-cold-email-formula-0cb3ce68
- Cap: formula + contoh, <40 kata total; gate 1-280 karakter

## Teks final

> [Name], saw [specific signal]: want [measurable outcome] without [pain]? Example: Maya, saw your second clinic open: want 20 extra bookings weekly without another receptionist?

- Karakter: 176 (gate maks 280)
- Kata: 24 (maks 39)
- Satu baris: ya (tanpa newline di file output)
- Deterministik, tanpa dependensi/jaringan/secret: ya (main.py hanya menulis teks tetap)

## Validasi lokal

LULUS: `python3 main.py` exit 0; `output/entry.txt` = 176 karakter, 24 kata, satu baris, dalam gate 280 dan maks 39 kata; deterministik (2x jalan, byte sama: True). Di grader menulis ke `/output/entry.txt`.
