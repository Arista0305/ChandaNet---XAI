import random

GLYPH_SWAPS = {
    "व": "ब", "ब": "व",
    "प": "ष", "ष": "प",
    "घ": "ध", "ध": "घ",
    "म": "भ", "भ": "म",
    "न": "त", "त": "न",
    "य": "थ", "थ": "य",
    "श": "स", "स": "श",
    "ख": "रव"
}
MATRAS = {"ा", "ि", "ी", "ु", "ू", "ृ", "े", "ै", "ो", "ौ", "ं", "ः"}
HALANT = "्"

def apply_ocr_noise(text, noise_rate=0.10, rng=None):
    if noise_rate <= 0.0:
        return text
    if rng is None:
        rng = random.Random()

    corrupted_lines = []
    for line in text.split("\n"):
        chars = list(line)
        eligible = [i for i, ch in enumerate(chars) if ch not in {" ", "।", "॥"}]
        num_corrupt = max(1, int(round(len(eligible) * noise_rate))) if eligible else 0
        target_indices = set(rng.sample(eligible, min(num_corrupt, len(eligible))))

        new_chars = []
        for i, ch in enumerate(chars):
            if i not in target_indices:
                new_chars.append(ch)
                continue

            r = rng.random()
            if r < 0.40 and ch in GLYPH_SWAPS:
                new_chars.append(GLYPH_SWAPS[ch])        # 1. Visual glyph swap
            elif r < 0.70 and ch in MATRAS:
                continue                                 # 2. Drop matra / diacritic
            elif r < 0.90 and ch == HALANT:
                continue                                 # 3. Delete halant (breaks conjunct)
            else:
                if ch in GLYPH_SWAPS:
                    new_chars.append(GLYPH_SWAPS[ch])
                elif ch in MATRAS or ch == HALANT:
                    continue
                else:
                    new_chars.append(" " + ch if rng.random() < 0.5 else "")  # 4. Space/drop noise

        corrupted_lines.append("".join(new_chars))
    return "\n".join(corrupted_lines)

def make_noisy_texts(texts, noise_rate, seed=42):
    rng = random.Random(seed)
    return [apply_ocr_noise(t, noise_rate=noise_rate, rng=rng) for t in texts]
