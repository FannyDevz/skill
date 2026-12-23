# skill-aio

Kumpulan skill AI all-in-one untuk Claude Code. Repo ini tidak menyalin skill orang lain: ia menunjuk ke repo aslinya pada commit tertentu.

## Cara pakai (pilih skill sesuai kebutuhan)

```bash
claude plugin marketplace add FannyDevz/skill-aio
claude plugin install mulai@skill-aio
```

Memasang `mulai` otomatis memasang skill wajib: `andrej-karpathy-skills` dan `ponytail` (ponytail menjalankan hook otomatis, lihat Catatan).

Di Claude Code, ketik `/mulai:mulai` atau bilang "aku mau bikin ...". Claude menampilkan checklist dari plugin di repo ini dan dari [katalog berkategori](plugins/mulai/skills/mulai/catalog.json) (salinan katalog DyskOS), memasang yang dicentang di proyek itu, lalu kamu jalankan `/reload-plugins`. Skill katalog dipasang lewat `npx skills add` (butuh Node) dan tidak di-pin.

## Pasang langsung tanpa memilih

```bash
claude plugin marketplace add FannyDevz/skill-aio
claude plugin install aio@skill-aio                # semuanya
```

Atau sebagian: `aio-coding@skill-aio`, `aio-animation@skill-aio`, `aio-video@skill-aio`, atau satu per satu.

## Isi

| Plugin | Sumber | Lisensi | Masuk bundle |
|---|---|---|---|
| andrej-karpathy-skills | [multica-ai/andrej-karpathy-skills](https://github.com/multica-ai/andrej-karpathy-skills) | MIT (di README) | aio-coding |
| ponytail | [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail) | MIT | aio-coding |
| superpowers | [obra/superpowers](https://github.com/obra/superpowers) | MIT | tidak, pasang manual |
| remotion | [remotion-dev/skills](https://github.com/remotion-dev/skills) | tidak dicantumkan | aio-animation |
| threejs | [CloudAI-X/threejs-skills](https://github.com/CloudAI-X/threejs-skills) | MIT | aio-animation |
| gsap-skills | [greensock/gsap-skills](https://github.com/greensock/gsap-skills) | MIT | aio-animation |
| hyperframes | [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes) | Apache-2.0 | aio-video |
| ffmpeg-skill | [kajisho5/ffmpeg-skill](https://github.com/kajisho5/ffmpeg-skill) | MIT | aio-video |
| yt-dlp | repo ini | - | aio-video |
| ghost-editor | installer untuk [kurbaitaev/ghost-editor](https://github.com/kurbaitaev/ghost-editor) (tidak di-pin) | MIT | aio-video |
| my-skills | repo ini | - | tidak, pasang manual |

Skill video lain: [awesome-claude-video-skills](https://github.com/zhuyansen/awesome-claude-video-skills) (daftar, bukan plugin).

## Tambah skill sendiri

Salin `plugins/my-skills/skills/contoh-skill/` menjadi folder baru, edit `SKILL.md`, lalu `claude plugin install my-skills@skill-aio`.

## Tambah repo orang lain

Tambahkan entri di `.claude-plugin/marketplace.json`. Kalau repo itu tidak punya `.claude-plugin/plugin.json`, ikuti contoh entri `threejs` (`strict: false` + `skills`).

## Update versi upstream

```bash
python3 scripts/update-pins.py
```

Buka link compare yang dicetak sebelum commit: plugin bisa membawa hook yang menjalankan kode di komputermu.

## Catatan

- ponytail memasang hook. Opsi "Task board"-nya aktif secara default dan menulis ke `~/.config/ponytail/band/`.
- Library Remotion punya lisensi sendiri; perusahaan tertentu perlu lisensi berbayar. Cek https://www.remotion.dev/license
