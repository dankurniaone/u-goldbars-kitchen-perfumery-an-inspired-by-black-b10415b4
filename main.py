import os

TEXT = """Black coffee, held bitter
Maya kept my first jar, labelled SWEET LATTE in her hand. I had poured vanilla in first. Now coffee leads, vanilla goes in in halves, and it stays dark.

For 30g: coffee absolute 1.8g, vanilla oleoresin 1.5g, jasmine absolute 0.6g, orange blossom absolute 0.5g, pear accord oil 0.4g, pink pepper oil 0.2g, patchouli oil 0.5g, cedarwood oil 0.5g, perfumer's alcohol 24g.

1. Stir patchouli, cedar, coffee and half the vanilla into alcohol in a clean glass bottle, no streaks left.
2. Add jasmine, orange blossom, pear, pink pepper, rest of vanilla. Cap, shake 20 seconds.
3. Label date. Macerate dark and cool 14 days, shake daily week one, then cure 3 days.
4. Sniff a strip. If it reads dessert, stir in 0.2g coffee, rest 2 days. Patch test inside elbow 24 hours; skip if it itches or reddens. Keep from flame.

Maya sniffed the strip and crossed out LATTE. Under it she wrote: coffee, still bitter.
"""

for folder in (os.environ.get("MAKEFUN_OUTPUT_DIR"), "/output", "output"):
    if not folder:
        continue
    try:
        os.makedirs(folder, exist_ok=True)
        with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(TEXT)
    except OSError:
        pass
