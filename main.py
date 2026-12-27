import os

ENTRY = (
    "Maya labelled her first jar SWEET LATTE, then smelled why that was wrong: "
    "vanilla first, coffee apologising behind it. This batch flips it. "
    "For 30g, weigh coffee absolute 1.8g, vanilla absolute 1.5g, jasmine 0.6g, "
    "orange blossom 0.5g, pear 0.4g, pink pepper 0.2g, patchouli 0.5g, "
    "cedarwood 0.5g. Stir into half of 24g perfumer's alcohol, rest 10 minutes, "
    "add the rest, shake once. Macerate dark 14 days, shaking every other day, "
    "then chill overnight and filter. Patch-test inside the elbow, wait 24 hours, "
    "keep off broken skin and away from flame. Wear check at two hours: bitter coffee should land "
    "first, vanilla second, florals just lifting the edge. If vanilla still leads, "
    "add 0.2g coffee next batch and change nothing else. "
    "Maya crossed out LATTE and wrote NO REFILLS."
)


def main():
    targets = []
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        targets.append(os.path.join(out_dir, "entry.txt"))
    targets.append("/output/entry.txt")
    targets.append(os.path.join("output", "entry.txt"))
    for path in targets:
        try:
            os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(ENTRY + "\n")
        except OSError:
            pass
    print(ENTRY)


if __name__ == "__main__":
    main()
