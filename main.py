import os

ENTRY = """Black coffee first, vanilla second. Maya labelled my first jar SWEET LATTE, and she was right.
30g batch: perfumer's alcohol 24.0g, coffee absolute 1.8g, vanilla absolute 1.5g, jasmine absolute 0.7g, orange blossom absolute 0.5g, pear accord 0.4g, pink pepper oil 0.2g, patchouli oil 0.5g, cedarwood oil 0.4g.
Stir coffee, vanilla, patchouli and cedar into half the alcohol. Rest 10 minutes. Add jasmine, orange blossom, pear and pink pepper, then the rest of the alcohol. Shake gently.
Seal in dark glass. Macerate 14 days, shaking once a day, then rest 3 days before first spray. If it smells like dessert, add 0.2g coffee and wait 2 more days. Change nothing else.
Patch test on the inner elbow. Wait 24 hours. Stop if it itches or burns. Keep off broken skin, away from eyes, and away from flame.
Wear check at two hours: coffee should still bite under the vanilla. Maya crossed out LATTE and wrote NO REFILLS."""

def main():
    for folder in (os.environ.get("MAKEFUN_OUTPUT_DIR"), "/output", "output"):
        if not folder:
            continue
        try:
            os.makedirs(folder, exist_ok=True)
            with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as f:
                f.write(ENTRY + "\n")
        except OSError:
            pass

if __name__ == "__main__":
    main()
