import asyncio
from pathlib import Path

import edge_tts


VOICE = "am-ET-MekdesNeural"
OUTPUT_DIR = Path(__file__).parent / "audio" / "am"

NUMBERS_AM = {
    1: "አንድ", 2: "ሁለት", 3: "ሶስት", 4: "አራት", 5: "አምስት",
    6: "ስድስት", 7: "ሰባት", 8: "ስምንት", 9: "ዘጠኝ", 10: "አስር",
    11: "አስራ አንድ", 12: "አስራ ሁለት", 13: "አስራ ሶስት", 14: "አስራ አራት", 15: "አስራ አምስት",
    16: "አስራ ስድስት", 17: "አስራ ሰባት", 18: "አስራ ስምንት", 19: "አስራ ዘጠኝ", 20: "ሃያ",
    21: "ሃያ አንድ", 22: "ሃያ ሁለት", 23: "ሃያ ሶስት", 24: "ሃያ አራት", 25: "ሃያ አምስት",
    26: "ሃያ ስድስት", 27: "ሃያ ሰባት", 28: "ሃያ ስምንት", 29: "ሃያ ዘጠኝ", 30: "ሰላሳ",
    31: "ሰላሳ አንድ", 32: "ሰላሳ ሁለት", 33: "ሰላሳ ሶስት", 34: "ሰላሳ አራት", 35: "ሰላሳ አምስት",
    36: "ሰላሳ ስድስት", 37: "ሰላሳ ሰባት", 38: "ሰላሳ ስምንት", 39: "ሰላሳ ዘጠኝ", 40: "አርባ",
    41: "አርባ አንድ", 42: "አርባ ሁለት", 43: "አርባ ሶስት", 44: "አርባ አራት", 45: "አርባ አምስት",
    46: "አርባ ስድስት", 47: "አርባ ሰባት", 48: "አርባ ስምንት", 49: "አርባ ዘጠኝ", 50: "ሃምሳ",
    51: "ሃምሳ አንድ", 52: "ሃምሳ ሁለት", 53: "ሃምሳ ሶስት", 54: "ሃምሳ አራት", 55: "ሃምሳ አምስት",
    56: "ሃምሳ ስድስት", 57: "ሃምሳ ሰባት", 58: "ሃምሳ ስምንት", 59: "ሃምሳ ዘጠኝ", 60: "ስልሳ",
    61: "ስልሳ አንድ", 62: "ስልሳ ሁለት", 63: "ስልሳ ሶስት", 64: "ስልሳ አራት", 65: "ስልሳ አምስት",
    66: "ስልሳ ስድስት", 67: "ስልሳ ሰባት", 68: "ስልሳ ስምንት", 69: "ስልሳ ዘጠኝ", 70: "ሰባ",
    71: "ሰባ አንድ", 72: "ሰባ ሁለት", 73: "ሰባ ሶስት", 74: "ሰባ አራት", 75: "ሰባ አምስት",
}

LETTERS = (
    ("B", "ቢ", range(1, 16)),
    ("I", "አይ", range(16, 31)),
    ("N", "ኤን", range(31, 46)),
    ("G", "ጂ", range(46, 61)),
    ("O", "ኦ", range(61, 76)),
)

EXTRA_PHRASES = {
    "start.mp3": "ጨዋታው ተጀምሯል!",
    "bingo.mp3": "ቢንጎ!",
    "next.mp3": "ቀጣይ ቁጥር",
}


async def save_clip(text, path):
    temporary_path = path.with_name(f".{path.name}.tmp")
    try:
        await edge_tts.Communicate(text, VOICE).save(str(temporary_path))
        temporary_path.replace(path)
    finally:
        temporary_path.unlink(missing_ok=True)
    print(f"Saved {path} -> {text}")


async def main():
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    for code, am_letter, numbers in LETTERS:
        for number in numbers:
            text = f"{am_letter} {NUMBERS_AM[number]}"
            path = OUTPUT_DIR / f"{code}{number}.mp3"
            await save_clip(text, path)

    for filename, text in EXTRA_PHRASES.items():
        path = OUTPUT_DIR / filename
        await save_clip(text, path)


if __name__ == "__main__":
    asyncio.run(main())
