import os

ENTRY = """Kitchen Coco, one 10 ml roller
Pour 7 ml jojoba oil into a clean 10 ml roller bottle.
Add drops: 14 sweet orange, 10 bergamot, 8 jasmine, 6 rose, 3 ylang-ylang (its fruity sweetness stands in for lychee), 9 patchouli, 4 vetiver, 5 vanilla oleoresin, 4 white musk fragrance oil.
Cap it, roll between your palms for a minute, then rest it 7 days in a dark drawer, shaking once a day like you are apologising to it.
Wear 2 rolls on each wrist, 1 behind each ear: bright citrus first, rose and jasmine by lunch, patchouli, vanilla and musk still on your cuff tomorrow, so the compliment lands in the coffee queue, not at a perfume counter.
Patch-test first; skip the bergamot before sunbathing. Total cost: about one fancy coffee."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
