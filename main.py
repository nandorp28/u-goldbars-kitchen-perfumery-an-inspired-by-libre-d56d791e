import os

TOP = [("lavender", 2), ("mandarin", 2), ("blackcurrant", 1), ("petitgrain", 1)]
HEART = [("lavender", 2), ("orange blossom", 2), ("jasmine", 1)]
BASE = [("musk accord", 2), ("vanilla", 2), ("cedarwood", 1), ("ambergris accord", 2)]
ALCOHOL_G = 82


def layer(items):
    return ", ".join(f"{name} {grams}g" for name, grams in items)


def build_entry():
    top_g = sum(g for _, g in TOP)
    heart_g = sum(g for _, g in HEART)
    base_g = sum(g for _, g in BASE)
    oils_g = top_g + heart_g + base_g
    total_g = oils_g + ALCOHOL_G
    assert (top_g, heart_g, base_g, oils_g, total_g) == (6, 5, 7, 18, 100)
    lines = [
        "Free Lavender \u2014 original, inspired by Libre's public notes (not its formula). "
        "One 100g bottle, 18% oils, whole grams only (1g scale). Fragrance oils:",
        f"Top: {layer(TOP)}.",
        f"Heart: {layer(HEART)}.",
        f"Base: {layer(BASE)}.",
        f"Perfumer's alcohol {ALCOHOL_G}g. Check: oils {top_g}+{heart_g}+{base_g}={oils_g}g; "
        f"{oils_g}+{ALCOHOL_G}={total_g}g.",
        "1. Tare a clean glass bottle on the scale. Add base, heart, then top oils, "
        "taring after each; swirl 30 seconds. Lavender leads (4g total).",
        "2. Funnel in the alcohol, cap, shake 1 minute until clear; label/date.",
        "3. Macerate cool/dark 14 days, shaking 10 seconds daily for 7 days, then leave "
        "still. If sharp on paper, rest 7 more days.",
        "Patch test: dab inside elbow, wait 24 hours; skip if it itches/reddens.",
    ]
    return "\n".join(lines) + "\n"


def main():
    text = build_entry()
    assert 1 <= len(text) <= 800, len(text)
    out_dir = "/output" if os.path.isdir("/output") else os.path.join(os.getcwd(), "output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
