# Bigboss-Bingo
Enjoy playing and win

## Workers dashboard

Open `workers.html` to preview the worker control dashboard. It currently uses sample data; start/stop actions only update the page and do not control a live Telegram bot. Connecting real workers requires a bot backend/API.

## Shared bingo caller voice

The bingo caller uses bundled, prerecorded clips in `audio/caller/`, so the same English male-sounding voice is heard across devices. The 75 clips were generated with eSpeak NG 1.51 using its `en-us` voice; no browser TTS voice is needed at runtime. eSpeak NG is licensed under GPL-3-or-later: https://github.com/espeak-ng/espeak-ng
