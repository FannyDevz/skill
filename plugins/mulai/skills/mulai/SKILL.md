---
name: mulai
description: Pilih dan pasang skill AI dari marketplace skill-aio dan katalog 260+ skill berkategori. Use when the user wants to start building something new (app, website, video, animation, 3D, game, marketing, document) or asks which skills to install, e.g. "aku mau bikin ...".
---

# Mulai proyek: pilih skill

Jawab dalam bahasa user.

Skill wajib (`andrej-karpathy-skills`, `ponytail`) ikut terpasang bersama `mulai`, jadi jangan ditawarkan. Kalau salah satunya tidak ada di `claude plugin list`, pasang dengan `claude plugin install <nama>@skill-aio`.

## 1. Kumpulkan pilihan

- Kalau user belum bilang mau bikin apa, tanyakan dulu.
- Plugin: `claude plugin list --available --json`, ambil yang dari marketplace `skill-aio`. Lewati `mulai` dan paket `aio*`.
- Katalog: `catalog.json` di folder skill ini. Jangan baca seluruhnya, saring dulu (`D` = folder skill ini):

```bash
# daftar kategori dan preset
python3 -c 'import json,sys,collections as c;d=json.load(open(sys.argv[1]));print(c.Counter(s["category"] for s in d["skills"]));[print(p["id"],p["title"],p["skills"]) for p in d["presets"]]' "D/catalog.json"
# skill dalam kategori tertentu
python3 -c 'import json,sys;[print(s["name"],s["repository"],s["description"],sep=" | ") for s in json.load(open(sys.argv[1]))["skills"] if s["category"] in sys.argv[2:]]' "D/catalog.json" "3D & Motion"
```

Sebutkan yang sudah terpasang sebagai sudah ada, jangan ditawarkan lagi.

## 2. Tawarkan

Pakai AskUserQuestion dengan `multiSelect: true`. Maksimal 4 pertanyaan (satu per kategori atau preset yang relevan), 2 sampai 4 opsi per pertanyaan. Yang kamu sarankan taruh pertama dengan "(Recommended)" dan jelaskan manfaatnya dalam satu kalimat. Setelahnya sebutkan bahwa ada pilihan lain di kategori itu kalau user mau lihat.

Kalau satu skill ada sebagai plugin dan juga di katalog, tawarkan versi pluginnya saja: versinya dikunci.

Peringatan yang harus disampaikan bila relevan:
- ponytail dan superpowers versi plugin memasang hook yang berjalan otomatis.
- Skill katalog diambil dari versi terbaru repo aslinya dan belum diperiksa. Skill bisa berisi skrip.

## 3. Pasang hanya yang dicentang

- Plugin: `claude plugin install <nama>@skill-aio --scope project`
- Katalog, dikelompokkan per repository: `npx -y skills add <repository> --skill <nama> <nama> --agent claude-code -y`
- `ghost-editor` dari katalog: jangan pakai `npx`, pasang plugin `ghost-editor@skill-aio` (installer).
- Jalankan dari folder proyek. Kalau tidak ada folder proyek, pakai `--scope user` / `--global`.

## 4. Laporkan

Sebutkan yang berhasil dan gagal. Minta user menjalankan `/reload-plugins` atau membuka sesi baru, baru lanjut mengerjakan proyeknya.

Untuk proyek video, pilihan lain ada di https://github.com/zhuyansen/awesome-claude-video-skills. Jangan pasang apa pun dari sana tanpa diminta.
