#!/usr/bin/env python3
"""Check emotion-command density in a tagged script — TikTok Shop Affiliate.

Validates a tagged script (script-tagged.md) has ENOUGH emotion commands
for the voice not to sound flat, and no forbidden tags:
  - Counts Voice Studio commands: [pause...], [emphasis]...[/emphasis],
    [slow]...[/slow], [fast]...[/fast], [laughter], [sigh].
  - Word count counts VOICE words only: markdown heading lines (# ...)
    are NOT voice words and are excluded from the density calculation
    (a title must not inflate the word count).
  - Density per ~110 words (a ~40s script):
      0-2 commands  -> FAIL: voice will sound flat, add commands.
      3-8 commands  -> GOOD.
      9-12 commands -> OK (rich emotion, listen-test it).
      >12 commands  -> WARNING: voice may sound robotic, trim commands.
  - ElevenLabs-style tags ([excited], [whispers], [happy], ...) -> FAIL.
  - SSML tags (<speak>, <prosody>, ...) -> FAIL.
  - Unbalanced paired tags ([emphasis] without [/emphasis], ...) -> FAIL.
  - [pause] at the end of a sentence -> NOTE (the period already pauses).

Complements check-tagged.py (script-writing skill), which checks SYNTAX
(valid commands, balanced tags, voice content identical to the plain
script). This script checks EMOTION DENSITY.

Usage:
  python3 check-voice-tags.py script-tagged.md [--words 110]

Exit code: 0 = PASS (warnings allowed), 1 = FAIL, 2 = input error.
"""

import argparse
import re
import sys

ALLOWED_SINGLE = ["pause", "laughter", "sigh"]
ALLOWED_PAIRED = ["emphasis", "slow", "fast"]
ELEVENLABS_TAGS = [
    "excited", "whispers", "whisper", "happy", "sad", "angry", "surprised",
    "laughing", "crying", "shouting", "soft", "loud", "calm", "nervous",
    "flirty", "sarcastic", "dramatic", "emotional", "cheerful",
]
SSML_TAGS = ["speak", "prosody", "break", "emphasis", "say-as", "voice"]

CMD_RE = re.compile(r"\[([a-z]+)(?:\s+([^\]]*))?\]", re.I)
CLOSE_RE = re.compile(r"\[/([a-z]+)\]", re.I)
WORD_RE = re.compile(r"[A-Za-zÀ-ỹ]+", re.UNICODE)


def main():
    ap = argparse.ArgumentParser(description="Kiem tra mat do lenh cam xuc trong kich ban tagged.")
    ap.add_argument("file", help="File script-tagged.md")
    ap.add_argument("--words", type=int, default=110, help="So tu chuan cua kich ban ~40s (mac dinh 110)")
    args = ap.parse_args()

    try:
        with open(args.file, encoding="utf-8") as f:
            text = f.read()
    except OSError as e:
        print(f"Loi doc file: {e}", file=sys.stderr)
        return 2

    issues = []
    warnings = []
    notes = []

    # Bo dong tieu de markdown (# ...) — tieu de khong phai loi voice,
    # khong tinh vao so tu voice khi tinh mat do lenh cam xuc.
    all_lines = text.splitlines()
    voice_lines = [ln for ln in all_lines if not re.match(r"^\s*#{1,6}\s", ln)]
    skipped_headings = len(all_lines) - len(voice_lines)
    text = "\n".join(voice_lines)

    # Strip tags for word count (voice words only, not the tags themselves).
    bare = CMD_RE.sub(" ", text)
    bare = CLOSE_RE.sub(" ", bare)
    words = len(WORD_RE.findall(bare))
    print(f"===== KET QUA KIEM TRA LENH CAM XUC: {args.file} =====")
    if skipped_headings:
        print(f"  (da bo {skipped_headings} dong tieu de markdown — khong tinh vao so tu voice)")
    print(f"  So tu voice (khong tinh tag): {words}")

    # Count commands.
    counts = {}
    for m in CMD_RE.finditer(text):
        tag = m.group(1).lower()
        counts[tag] = counts.get(tag, 0) + 1
    total = sum(counts.get(t, 0) for t in ALLOWED_SINGLE + ALLOWED_PAIRED)
    for t in ALLOWED_SINGLE + ALLOWED_PAIRED:
        if counts.get(t):
            print(f"  [{t}]: {counts[t]}")

    # 1. Forbidden: ElevenLabs-style tags.
    for tag in ELEVENLABS_TAGS:
        if re.search(rf"\[{tag}\]", text, re.I):
            issues.append(f"Tag ElevenLabs '[{tag}]' — CAM (Voice Studio khong hieu, se doc to thanh tieng). Chi dung lenh o SKILL.md muc 5.2.")
    # 2. Forbidden: SSML.
    for tag in SSML_TAGS:
        if re.search(rf"<{tag}[\s>]", text, re.I):
            issues.append(f"Tag SSML '<{tag}>' — CAM (Voice Studio khong hieu SSML).")
    # 3. Unknown bracket tags (skip tags already reported as ElevenLabs tags).
    for m in CMD_RE.finditer(text):
        tag = m.group(1).lower()
        if tag not in ALLOWED_SINGLE + ALLOWED_PAIRED and tag not in ELEVENLABS_TAGS:
            issues.append(f"Lenh khong ro '[{m.group(0)}]' — khong phai lenh Voice Studio (xem SKILL.md muc 5.2).")
    # 4. Unbalanced paired tags.
    for tag in ALLOWED_PAIRED:
        opens = len(re.findall(rf"\[{tag}\]", text, re.I))
        closes = len(re.findall(rf"\[/{tag}\]", text, re.I))
        if opens != closes:
            issues.append(f"Tag '[{tag}]' khong can bang: mo {opens} lan, dong {closes} lan.")
    # 5. [pause] at end of sentence (before . ! ?).
    for m in re.finditer(r"\[pause[^\]]*\]\s*[.!?]", text):
        notes.append(f"Lenh [pause] o cuoi cau ('{m.group(0)[:40]}...') — cuoi cau da co dau cham tao ngat tu nhien, co the bo lenh nay.")

    # 6. Density (scaled to the reference word count).
    scale = args.words / max(words, 1)
    scaled = total * scale
    print(f"  Tong lenh cam xuc: {total} (quy doi theo {args.words} tu: {scaled:.1f})")
    if scaled <= 2:
        issues.append(f"Mat do lenh cam xuc QUA IT ({scaled:.1f} lenh / {args.words} tu) — giong doc se DEU DEU, khong cam xuc. Them lenh (prompt #2 lai hoac them tay) — muc tieu 3–8 lenh.")
    elif scaled <= 8:
        print("  [✓] Mat do lenh cam xuc TOT (3–8 lenh) — giong co nhan nha, ngat nghi tu nhien.")
    elif scaled <= 12:
        warnings.append(f"Mat do lenh cam xuc VUA ({scaled:.1f} lenh / {args.words} tu) — giong giau cam xuc, nhung nghe thu voice master de chac khong nghe gia.")
    else:
        warnings.append(f"Mat do lenh cam xuc QUA NHIEU ({scaled:.1f} lenh / {args.words} tu) — giong co the nghe GIA/ROBOT (nhan nha qua nhieu). Bot lenh, giu lai lenh quan trong nhat.")

    for n in notes:
        print(f"  [!] NOTE: {n}")
    for w in warnings:
        print(f"  [!] {w}")
    if issues:
        for msg in issues:
            print(f"  [X] {msg}")
        print(f"=> KET LUAN: FAIL ({len(issues)} loi) — sua kich ban tagged truoc khi dua vao Antigravity.")
        return 1
    print("=> KET LUAN: PASS — kich ban tagged dung lenh Voice Studio, san sang dua vao Antigravity.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
