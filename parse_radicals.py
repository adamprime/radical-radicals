from docx import Document
import json
import re

doc = Document("Radical List 1-175.docx")

stroke_headers = {
    "ONE STROKE": 1, "TWO STROKES": 2, "THREE STROKES": 3, "FOUR STROKES": 4,
    "FIVE STROKES": 5, "SIX STROKES": 6, "SEVEN STROKES": 7, "EIGHT STROKES": 8,
    "NINE STROKES": 9, "TEN STROKES": 10, "ELEVEN STROKES": 11, "TWELVE STROKES": 12,
    "THIRTEEN STROKES": 13, "FOURTEEN STROKES": 14,
}

PINYIN_RE = re.compile(r"[a-zA-Zāáǎàēéěèīíǐìōóǒòūúǔùǖǘǚǜ]+")

# Join continuation lines
lines = []
for para in doc.paragraphs:
    text = para.text.strip()
    if not text:
        continue
    if text in stroke_headers:
        lines.append(text)
    elif "：" in text or ":" in text:
        lines.append(text)
    else:
        if lines and lines[-1] not in stroke_headers:
            lines[-1] += " " + text

radicals = []
current_strokes = 0
radical_num = 0

for line in lines:
    text = line.strip()
    if text in stroke_headers:
        current_strokes = stroke_headers[text]
        continue

    radical_num += 1

    # Split on first Chinese colon or regular colon
    colon_pos = text.find("：")
    if colon_pos == -1:
        colon_pos = text.find(":")
    if colon_pos == -1:
        print(f"SKIP (no colon): {radical_num}: {text[:80]}")
        continue

    before = text[:colon_pos].strip()
    after = text[colon_pos + 1:].strip()

    # Extract pinyin from before-colon part
    pinyin_matches = PINYIN_RE.findall(before)
    pinyin = pinyin_matches[0] if pinyin_matches else ""

    # Remove pinyin from before to get character + alternates
    char_part = PINYIN_RE.sub("", before).strip()

    # Parse alternates from parentheses
    alternates = []
    main_char = char_part

    # Find all parenthesized groups
    paren_pattern = re.compile(r"[（(]([^）)]*)[）)]")
    paren_matches = list(paren_pattern.finditer(char_part))

    if paren_matches:
        for m in paren_matches:
            alt_text = m.group(1)
            alts = [a.strip() for a in re.split(r"[、,，]", alt_text) if a.strip()]
            alternates.extend(alts)
        main_char = paren_pattern.sub("", char_part).strip()

    # Clean up main character
    main_char = main_char.strip().replace(" ", "")
    # Remove any private use unicode chars
    main_char = re.sub(r"[\ue000-\uf8ff]", "", main_char)
    # Filter out empty alternates and private use chars
    alternates = [re.sub(r"[\ue000-\uf8ff]", "", a).strip() for a in alternates]
    alternates = [a for a in alternates if a]

    # Parse after-colon: chinese_name + english_name + description
    # Look for English text pattern for the radical name
    eng_match = re.search(
        r"(?:opposite\s+)?(?:\d+(?:st|nd|rd|th)\s+)?[A-Za-z][a-z]+(?:[\s-][a-z]+)*\s+(?:radical|side)",
        after,
    )

    if eng_match:
        english_name = eng_match.group(0).strip()
        chinese_name = after[: eng_match.start()].rstrip("、，, .\t")
        desc_raw = after[eng_match.end() :].strip().lstrip("、，., ·:：\t ")
    else:
        english_name = ""
        chinese_name = ""
        desc_raw = after

    # Clean up description
    desc = desc_raw.rstrip(". ")
    # Capitalize first letter if present
    if desc and desc[0].islower():
        desc = desc[0].upper() + desc[1:]

    entry = {
        "number": radical_num,
        "character": main_char,
        "alternates": alternates,
        "pinyin": pinyin,
        "chineseName": chinese_name,
        "englishName": english_name,
        "description": desc,
        "strokeCount": current_strokes,
    }
    radicals.append(entry)

# Verify some known entries
print("=== Verification ===")
for num in [1, 5, 6, 7, 10, 15, 26, 68, 78, 82, 84, 98, 175]:
    r = radicals[num - 1]
    print(
        f"#{r['number']}: {r['character']} ({','.join(r['alternates'])}) "
        f"pinyin={r['pinyin']} eng={r['englishName']}"
    )

print(f"\nTotal: {len(radicals)}")

with open("radicals.json", "w", encoding="utf-8") as f:
    json.dump(radicals, f, ensure_ascii=False, indent=2)

print("Saved to radicals.json")
