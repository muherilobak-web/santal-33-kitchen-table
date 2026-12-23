import os

ENTRY = """Santal 33-Inspired Perfume - 100g beginner batch (~20% EDP, not a clone)
Need: 0.1g scale, 120ml glass bottle, pipettes; buy small supply-shop bottles.
Weigh: perfumer's alcohol 80.0g; sandalwood: Javanol 4.0g + Sandalore 3.0g; ambrox: Ambroxan 3.0g; cedar: Virginia cedarwood oil 2.5g; iris: alpha-isomethyl ionone 2.0g; leather: Suederal 2.0g; cardamom essential oil 1.5g; papyrus: cypriol oil 1.0g; violet: violet leaf absolute (10% in alcohol) 1.0g. Total 100.0g.
Make: 1) Add Ambroxan + half the alcohol to bottle; warm-water bath (not hot), swirl until dissolved. 2) Add all else, then remaining alcohol; cap, shake 1 minute, label/date. 3) Macerate/cure in dark cupboard 4 weeks, shaking daily in week 1. Harsh at first; creamy sandalwood, powdery iris and dry leather then settle, while cardamom/violet sparkle on top. Coffee-filter if cloudy.
Safety: flammable, no flames. Patch-test first: dab on inner elbow, wait 24 hours; do not use if red, itchy or sore. Avoid broken skin/eyes."""


def main():
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
