#!/usr/bin/env python3
"""Generate Flow prompts from a scene table — TikTok Shop Affiliate video production.

Reads a JSON file describing the video (product lock, context lock, scenes)
and prints the full Flow prompt for every scene, ready to copy-paste into
Flow. Product Lock + Context Lock are inserted VERBATIM into every prompt
(SKILL.md section 7).

JSON format (video.json):
  {
    "sku": "mooekiss-s02",
    "product_lock": "glossy watery lip tint tube with applicator wand, pink-red tint, shiny finish, no readable brand text",
    "context_lock": "Vietnamese young woman's bedroom dressing table at night, warm lamp light, mirror, realistic everyday setting",
    "character_anchor": "anh neo chinh (anh 01/06)",
    "scenes": [
      {"id": "C1", "beat": "Hook", "duration": 3,
       "action": "Ban trang diem dem khuya, thoi son dat canh guong — moi kho xin trong guong.",
       "has_face": false},
      {"id": "C2", "beat": "Van de", "duration": 5,
       "action": "Nhan vat nhin moi minh trong guong — moi kho, thieu suc song truoc gio di choi.",
       "has_face": true},
      {"id": "C3", "beat": "Swatch", "duration": 6,
       "action": "Tay swatch son len mu ban tay — mau tint bong, trong veo.",
       "has_face": false}
    ]
  }

Usage:
  python3 flow-prompt.py video.json
  python3 flow-prompt.py video.json --out flow-prompts-mooekiss-s02.md

Exit code: 0 = OK, 2 = input error.
"""

import argparse
import json
import sys

NO_FACE_TEMPLATE = """One continuous vertical 9:16 smartphone UGC shot, {duration} seconds. Exact product from attached PDP reference: {product_lock}. Setting: {context_lock}. Camera: static medium shot. Action: {action} End: hold briefly. Real-time movement, natural contact shadows, stable product geometry. No faces, no captions. Natural sound only: soft product sounds and quiet room ambience. No human speech, dialogue, narration, whispering, singing, background voices or music."""

FACE_TEMPLATE = """Use the same adult female character shown in the attached character references ({character_anchor}). Preserve her facial structure, eye shape, nose, lips, hairline, dark long hair and natural proportions throughout. No identity drift, face swapping, beauty-filter changes or additional people. One continuous vertical 9:16 smartphone UGC shot, {duration} seconds. Exact product from attached PDP reference: {product_lock}. Setting: {context_lock}. Camera: medium shot, static. Action: {action} She silently looks naturally; relaxed lips, no speaking or lip-sync. End: hold on her. Natural skin texture, subtle pores, ordinary daylight, realistic blinking and eye focus, relaxed posture, subtle expressions. No beauty filter, waxy skin or exaggerated acting. Natural sound only: soft room ambience. No human speech, dialogue, voice-over, whispering, singing, background voices or music."""


def build_prompt(scene, product_lock, context_lock, character_anchor):
    template = FACE_TEMPLATE if scene.get("has_face") else NO_FACE_TEMPLATE
    return template.format(
        duration=scene["duration"],
        product_lock=product_lock,
        context_lock=context_lock,
        character_anchor=character_anchor,
        action=scene["action"],
    )


def main():
    ap = argparse.ArgumentParser(description="Tao prompt Flow tu bang canh (JSON).")
    ap.add_argument("json_file", help="File JSON mo ta video (xem mau trong docstring)")
    ap.add_argument("--out", default=None, help="File .md luu prompt (mac dinh: in ra man hinh + khong luu)")
    args = ap.parse_args()

    try:
        with open(args.json_file, encoding="utf-8") as f:
            data = json.load(f)
    except (OSError, ValueError) as e:
        print(f"Loi doc file JSON: {e}", file=sys.stderr)
        return 2

    for key in ("product_lock", "context_lock", "scenes"):
        if key not in data:
            print(f"Loi: JSON thieu truong '{key}'.", file=sys.stderr)
            return 2
    if not data["scenes"]:
        print("Loi: JSON khong co canh nao (scenes rong).", file=sys.stderr)
        return 2

    sku = data.get("sku", "video")
    character_anchor = data.get("character_anchor", "anh neo chinh")
    total = sum(s["duration"] for s in data["scenes"])

    lines = []
    lines.append(f"# Flow prompts — {sku}")
    lines.append("")
    lines.append(f"Product Lock: {data['product_lock']}")
    lines.append(f"Context Lock: {data['context_lock']}")
    lines.append(f"Tong thoi luong: {total}s ({len(data['scenes'])} canh)")
    lines.append("")
    for scene in data["scenes"]:
        prompt = build_prompt(scene, data["product_lock"], data["context_lock"], character_anchor)
        lines.append(f"## {scene['id']} — {scene.get('beat', '')} ({scene['duration']}s)"
                     f"{' [CO NHAN VAT]' if scene.get('has_face') else ''}")
        lines.append("")
        lines.append("```")
        lines.append(prompt)
        lines.append("```")
        lines.append("")

    text = "\n".join(lines)
    print(text)
    if args.out:
        with open(args.out, "w", encoding="utf-8") as f:
            f.write(text + "\n")
        print(f"(Da luu vao {args.out})", file=sys.stderr)
    else:
        print("(Dung --out <file.md> de luu prompt vao file.)", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
