---
name: yt-dlp
description: Download video, audio, or subtitles from a URL with yt-dlp. Use when the user wants to download or extract media or a transcript from YouTube, TikTok, Instagram, X, and similar sites.
---

# yt-dlp

1. Cek `yt-dlp --version` dan `ffmpeg -version`. Kalau belum ada, tawarkan `brew install yt-dlp ffmpeg` (macOS) dan tunggu persetujuan.
2. Sebelum mengunduh, sebutkan judul, sumber, dan perkiraan ukuran, lalu minta persetujuan. Info: `yt-dlp --print "%(title)s | %(duration_string)s | %(filesize_approx)s" --no-download "URL"`
3. Selalu kutip URL. Pakai `--no-playlist` kecuali user minta seluruh playlist.

| Kebutuhan | Perintah |
|---|---|
| Video MP4 | `yt-dlp --no-playlist -S "res:1080,ext:mp4:m4a" -o "%(title)s.%(ext)s" "URL"` |
| Audio MP3 | `yt-dlp --no-playlist -x --audio-format mp3 "URL"` |
| Subtitle saja | `yt-dlp --no-playlist --skip-download --write-subs --write-auto-subs --sub-langs "id,en" "URL"` |
| Potongan | tambahkan `--download-sections "*00:30-01:00"` |

Hanya unduh konten yang boleh user gunakan. Jangan pakai cookie browser user tanpa diminta.
