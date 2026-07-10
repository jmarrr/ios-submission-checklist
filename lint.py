#!/usr/bin/env python3
"""App Store listing text linter — the two rejections you'll actually hit.

Checks your listing copy for the two most common metadata-rejection triggers:
  - Guideline 2.3.10: third-party platform names (Android / Windows / Google Play)
  - Guideline 2.3.7: price references in the wrong fields

Zero dependencies, no network, no credentials — it just reads text you paste in.
(The full ASC Submission Preflight skill goes further: it reads your app's actual
submission state over the App Store Connect API and catches the *invisible*
blockers — see the README.)

Usage:
  python3 lint.py path/to/listing.txt
  python3 lint.py --text "Convert files that open on Windows and Android"
  pbpaste | python3 lint.py            # macOS: lint whatever's on your clipboard
"""
import sys, re

# 2.3.10 — banned in EVERY text field (name, subtitle, keywords, promo, description)
PLATFORM_RE = re.compile(r"\bandroid\b|\bwindows\b|google play|play store", re.I)

# 2.3.7 — price references. ALLOWED in description + promotional text; BANNED in
# name / subtitle / keywords / screenshots / icon. The linter can't see which field
# your text is, so it flags them and reminds you where they're allowed.
PRICE_RE = re.compile(
    r"\$\d|\bfree\b|\bno subscription\b|\bno subscriptions\b|\bpay once\b|"
    r"\bone[- ]time\b|\bone price\b|\bforever\b|\bno ads\b|\bad[- ]free\b|"
    r"\bdiscount\b|\bsale\b|\b\d+% off\b|\blifetime\b",
    re.I)


def _finds(regex, text):
    return sorted({m.group(0) for m in regex.finditer(text)}, key=str.lower)


def lint(text):
    issues = 0
    platform = _finds(PLATFORM_RE, text)
    price = _finds(PRICE_RE, text)

    if platform:
        issues += len(platform)
        print("  ❌ Guideline 2.3.10 — third-party platform names (banned in ALL "
              "listing fields):")
        for h in platform:
            print(f"       \"{h}\"")
        print('     Fix: say "opens on any device" / "works anywhere", never name a '
              "competing platform.")
    if price:
        issues += len(price)
        print("  ⚠️  Guideline 2.3.7 — price references found:")
        for h in price:
            print(f"       \"{h}\"")
        print("     These are FINE in your description and promotional text, but WILL "
              "be rejected\n     in the app name, subtitle, keywords, icon, or "
              "screenshots. Note that Apple\n     counts \"free\", \"no subscription\", "
              "\"pay once\", \"forever\", \"no ads\" as price refs.")
    if not issues:
        print("  ✅ No 2.3.10 platform names or 2.3.7 price references found.")
    print(f"\n{issues} flag(s). Reminder: this checks two rejection reasons in text you "
          "paste.\nThe invisible submission blockers (missing review detail, the "
          "availability\nrelease-trap, IAP bundling, price schedule) can only be caught "
          "by reading your\napp's live state — that's the paid ASC Submission Preflight "
          "skill. See README.")
    return issues


def _read_input():
    args = sys.argv[1:]
    if "--text" in args:
        i = args.index("--text")
        return " ".join(args[i + 1:]) or ""
    files = [a for a in args if not a.startswith("--")]
    if files:
        with open(files[0], encoding="utf-8", errors="replace") as f:
            return f.read()
    if not sys.stdin.isatty():
        return sys.stdin.read()
    sys.exit(__doc__)


if __name__ == "__main__":
    text = _read_input()
    if not text.strip():
        sys.exit("No text to lint. Pass a file, --text \"...\", or pipe via stdin.")
    sys.exit(1 if lint(text) else 0)
