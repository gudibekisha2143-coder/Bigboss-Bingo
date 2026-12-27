# Bigboss-Bingo
Enjoy playing and win

## Workers dashboard

Open `workers.html` to preview the worker control dashboard. It currently uses sample data; start/stop actions only update the page and do not control a live Telegram bot. Connecting real workers requires a bot backend/API.

## Shared bingo caller voice

The bingo caller uses prerecorded Amharic MP3 clips from `audio/am/` when available. If an MP3 is missing or cannot play, the browser uses its Amharic speech voice as a fallback. To generate the 75 number calls and the `start`, `bingo`, and `next` phrases, install Edge TTS and run:

```sh
pip install edge-tts
python generate_amharic_audio.py
```

The generator uses the `am-ET-MekdesNeural` voice. The browser plays the number clips directly; no browser text-to-speech voice is needed at runtime.
