---
name: ios-submission-checklist
description: >-
  Free pre-submission checklist for iOS App Store apps, plus a zero-dependency
  linter that catches the two most common metadata rejections in your listing
  copy — Guideline 2.3.10 (third-party platform names like Android/Windows) and
  2.3.7 (price references in the wrong fields). Use before submitting an iOS app,
  when writing App Store listing text, or to sanity-check a name/subtitle/keywords
  for rejection triggers. For the live App Store Connect API audit of what's
  actually missing on your app, see the paid ASC Submission Preflight skill.
---

# iOS Submission Checklist (free)

A quick pre-submission pass for iOS App Store apps: walk the checklist, and lint
your listing text for the two rejections you're most likely to hit.

## Use it

**1. Lint your listing copy** — paste each field (name, subtitle, keywords,
description) and check it for banned platform names and misplaced price words:

```bash
python3 lint.py --text "your app name / subtitle / description here"
# or a file:            python3 lint.py listing.txt
# or the clipboard:     pbpaste | python3 lint.py     (macOS)
```

It flags **Guideline 2.3.10** third-party platform names (Android/Windows/Google
Play — banned everywhere) and **Guideline 2.3.7** price references ("free", "no
subscription", "pay once", "$4.99" — fine in the description, rejected in the
name/subtitle/keywords/screenshots). Zero dependencies, no network, no credentials.

**2. Walk the checklist** in `CHECKLIST.md` before you submit — the required fields
people forget (app review contact, per-locale privacy URL, price schedule, age
rating, the published App Privacy label) and the trap that strands your app
*approved-but-not-live* (App Availability).

## What this does and doesn't do

This is a **static** checklist plus a **text** linter. It tells you what has to be
true, and catches two rejection reasons in copy you paste. It does **not** read your
app — so it can't tell you which fields are actually missing on *your* version right
now, whether your IAP will bundle, or whether your availability is set.

For that, the paid **ASC Submission Preflight** skill reads your app's live state
over the App Store Connect API, reports exactly what's still missing, runs a guarded
submit dry-run that returns Apple's own blocker list, and includes the full
rejection-recovery playbook. See the README for where to get it.
