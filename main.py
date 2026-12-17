"""Kitchen Perfumery: an original Libre-inspired recipe (30.0g bottle)."""
import os

ENTRY = """Libre-inspired kitchen perfume - one 30.0g spray bottle (original blend, not the proprietary formula)
Top: lavender oil 1.0g, mandarin oil 0.7g, petitgrain oil 0.5g, blackcurrant absolute 0.3g
Heart: orange blossom absolute 0.9g, jasmine absolute 0.6g (plus the lavender above)
Base: musk accord 0.7g, vanilla absolute 0.6g, cedarwood oil 0.5g, ambergris accord 0.2g
Carrier: perfumer's alcohol 24.0g. Total: 30.0g.
Mix: Put the alcohol in a glass bottle on a 0.1g scale. Add base, then heart, then top, weighing each in. Cap and shake 30 seconds until clear.
Macerate: Keep dark and cool 14 days, shaking gently once a day; rest 2 days, then spray.
Safety: Patch-test first - dab a little inside your elbow, wait 24 hours, and do not use it if you get itching, redness or burning."""

def main():
    out = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")

if __name__ == "__main__":
    main()
