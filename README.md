# LucyTube

Queue YouTube playlists or individual videos from a terminal. Use only for media you have permission to download.

Install [Lucy](https://lucy-langu.github.io/website/) (tested with 2.0.7), a current [yt-dlp](https://github.com/yt-dlp/yt-dlp#installation), and FFmpeg with ffprobe on PATH. For full YouTube support follow yt-dlp's JavaScript runtime setup (Deno recommended).

```sh
lucy playlist-downloader.lucy
lucy playlist-downloader.lucy --preview "https://www.youtube.com/playlist?list=PLexample"
lucy playlist-downloader.lucy --direct --quality=1080 "https://youtu.be/VIDEO_ID"
lucy playlist-downloader.lucy --quality=audio "https://youtu.be/VIDEO_ID"
```

Replace example IDs. Quote URLs containing `&`. Pass multiple links as separate arguments or paste a comma-separated list at the prompt. Exact duplicates run once. A watch URL with `list=` selects the playlist.

| Option | Behavior |
| --- | --- |
| `--preview` | Validate and list requests offline. Only Lucy is required. |
| `--simulate` | Ask yt-dlp to resolve formats online without downloading media. |
| `--quality=720` | MKV height limit: 360, 480, 720 (default), 1080 or 2160. `best` removes the cap; `audio` converts to MP3. |
| `--direct` | Explicitly disable inherited proxies. Default networking follows system settings. |
| `--proxy=http://localhost:8080` | Use an existing proxy instead. Avoid credentials in shell history. |
| `--browser=firefox` | Opt in to session cookies from Firefox, Chrome or Edge. Use a trusted profile only. |
| `--no-archive` | Skip reading and writing download history. |

yt-dlp's disk cache is disabled. No browser cookies are requested by default. Direct mode requires network access to YouTube and cannot guarantee anonymous access to restricted videos.

Run from a consistent working directory. Media goes under `Downloads/`. Incomplete downloads can resume. `archive-<playlist>-<quality>.txt` tracks completed IDs. To reuse an original 720p archive, copy `archive-ID.txt` to `archive-ID-720.txt`. Existing files are protected: use a separate working directory to keep multiple MKV qualities of the same video.

Output is collected per URL. Exit codes: `0` success, `1` failed request, `2` invalid input or missing dependency.

Run `python test_cli.py` for offline regression tests.
