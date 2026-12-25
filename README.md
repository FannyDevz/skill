# skill

Skill AI all-in-one untuk [Claude Code](https://claude.com/claude-code). Bilang mau bikin apa, centang skill yang ditawarkan, lalu mulai kerja.

## Mulai cepat

```bash
claude plugin marketplace add FannyDevz/skill
```

```bash
claude plugin install mulai@skill-aio
```

Buka Claude Code di folder proyek (sesi baru), lalu ketik:

```
/mulai:mulai aku mau bikin video promosi
```

Claude menampilkan checklist, memasang yang kamu centang di proyek itu, lalu minta kamu menjalankan `/reload-plugins`.

> Nama repo ini `skill`, tetapi nama marketplace-nya `skill-aio`. Karena itu perintah pasang memakai `@skill-aio`.

### Skill wajib

Terpasang otomatis bersama `mulai`:

| Skill | Gunanya |
|---|---|
| `andrej-karpathy-skills` | Pikir dulu, ubah seperlunya, verifikasi hasil |
| `ponytail` | Mencegah kode berlebihan. **Memasang hook yang berjalan otomatis** |

## Pilihan skill

Checklist diambil dari dua sumber:

- **Plugin** di repo ini (tabel di bawah). Versinya dikunci pada commit tertentu, kecuali `ghost-editor`.
- **[Katalog](plugins/mulai/skills/mulai/catalog.json)** berisi 263 skill, 14 kategori, dan 15 preset. Dipasang lewat `npx skills add`, selalu versi terbaru, dan isinya belum diperiksa.

| Bundle | Plugin | Sumber | Lisensi |
|---|---|---|---|
| `aio-coding` | andrej-karpathy-skills | [multica-ai/andrej-karpathy-skills](https://github.com/multica-ai/andrej-karpathy-skills) | MIT |
| `aio-coding` | ponytail | [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail) | MIT |
| `aio-animation` | remotion | [remotion-dev/skills](https://github.com/remotion-dev/skills) | tidak dicantumkan |
| `aio-animation` | threejs | [CloudAI-X/threejs-skills](https://github.com/CloudAI-X/threejs-skills) | MIT |
| `aio-animation` | gsap-skills | [greensock/gsap-skills](https://github.com/greensock/gsap-skills) | MIT |
| `aio-video` | hyperframes | [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes) | Apache-2.0 |
| `aio-video` | ffmpeg-skill | [kajisho5/ffmpeg-skill](https://github.com/kajisho5/ffmpeg-skill) | MIT |
| `aio-video` | yt-dlp | repo ini | - |
| `aio-video` | ghost-editor | installer untuk [kurbaitaev/ghost-editor](https://github.com/kurbaitaev/ghost-editor) | MIT |
| - | superpowers | [obra/superpowers](https://github.com/obra/superpowers) | MIT |
| - | my-skills | repo ini | - |

Daftar skill video lain: [awesome-claude-video-skills](https://github.com/zhuyansen/awesome-claude-video-skills).

## Pasang tanpa checklist

Semua bundle sekaligus:

```bash
claude plugin install aio@skill-aio
```

Atau per bundle (`aio-coding`, `aio-animation`, `aio-video`) dan per plugin. `superpowers` dan `my-skills` hanya bisa dipasang satu per satu. Tiap skill yang terpasang menambah token di setiap sesi, jadi pasang seperlunya.

## Perbarui dan copot

```bash
claude plugin marketplace update skill-aio
```

```bash
claude plugin update mulai@skill-aio
```

```bash
claude plugin uninstall threejs@skill-aio
```

## Untuk pengelola repo

**Tambah skill sendiri:** salin `plugins/my-skills/skills/contoh-skill/` menjadi folder baru, lalu edit `SKILL.md`.

**Tambah repo orang lain:** tambahkan entri di `.claude-plugin/marketplace.json`. Kalau repo itu tidak punya `.claude-plugin/plugin.json`, ikuti contoh entri `threejs` (`strict: false` + `skills`).

**Perbarui versi upstream** (butuh `gh` dan Python 3):

```bash
python3 scripts/update-pins.py
```

Buka link compare yang dicetak sebelum commit: plugin bisa membawa hook yang menjalankan kode di komputermu.

## Catatan

- `ponytail`: opsi "Task board" aktif secara default dan menulis ke `~/.config/ponytail/band/`.
- `ghost-editor`: butuh Mac Apple silicon, sekitar 4 GB, dan API key Gemini.
- Library Remotion punya [lisensi sendiri](https://www.remotion.dev/license); perusahaan tertentu perlu lisensi berbayar.
- Skill milik pihak lain tetap tunduk pada lisensi repo aslinya.
