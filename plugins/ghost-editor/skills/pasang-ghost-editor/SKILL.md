---
name: pasang-ghost-editor
description: Install ghost-editor, the AI reel/short video editor, when it is not yet in ~/.claude/skills/ghost-editor. Use when the user wants to edit a talking-head recording into a reel, TikTok or Short.
---

# Pasang ghost-editor

ghost-editor tidak bisa jalan sebagai plugin: skrip-nya mengharapkan lokasi `~/.claude/skills/ghost-editor`.

1. Kalau folder itu sudah ada, pakai skill `ghost-editor` dan berhenti di sini.
2. Beri tahu user: perlu Mac Apple silicon (Windows belum teruji), sekitar 4 GB, memasang ffmpeg, Node, Python, Whisper, OpenCV, dan memakai API key Gemini untuk cek B-roll (frame dikirim ke Google). Minta persetujuan.
3. `git clone https://github.com/kurbaitaev/ghost-editor ~/.claude/skills/ghost-editor`
4. Baca `docs/INSTALL.md` di folder itu, ringkas apa yang akan dijalankan, lalu ikuti setelah user setuju. User mengisi API key sendiri.
5. Minta user membuka sesi baru.
