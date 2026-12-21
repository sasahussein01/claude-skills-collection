Optional caption fonts. Any .ttf/.otf here is copied next to the ASS file and passed to libass as `fontsdir`.

Caveat (checked 2026-12-01 with the Gyan ffmpeg 8.1.1 build): Arabic display fonts loaded from a folder
(Lalezar, Cairo Black) lose letters (ك ق إ ال) in libass. Installed system fonts shape correctly
(Arial Bold, Segoe UI Black, Tahoma), so the `arabic` caption style uses Arial Bold. For a branded Arabic
face, install the font system-wide and set the style name in tools/copperwild.py, then check a frame.
