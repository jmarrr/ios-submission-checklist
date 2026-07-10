# iOS Submission Checklist + Listing Linter (free)

**A free pre-submission checklist for iOS App Store apps, plus a zero-dependency
linter that catches the two most common metadata rejections in your listing copy.**

Two of the most common App Store rejections are entirely avoidable and live in your
listing text:

- **Guideline 2.3.10** — naming a third-party platform ("Android", "Windows",
  "Google Play") anywhere in your listing.
- **Guideline 2.3.7** — price references ("free", "no subscription", "pay once",
  "$4.99") in the app name, subtitle, keywords, icon, or screenshots. (They're only
  allowed in the description and promotional text.)

The linter catches both in any text you paste. No install, no dependencies, no
account, no credentials — it's one Python file.

```bash
python3 lint.py --text "Convert files that open on Windows and Android. Free forever!"
```
```
  ❌ Guideline 2.3.10 — third-party platform names: "Android", "Windows"
  ⚠️  Guideline 2.3.7 — price references: "Free", "forever"
```

Then walk [`CHECKLIST.md`](CHECKLIST.md) before you submit — the required fields
people forget and the App Availability trap that strands an approved app *not-live*.

## Install

Drop the folder into your skills directory as
`~/.claude/skills/ios-submission-checklist`, or just run `lint.py` directly — it's a
standalone script (Python 3.8+, standard library only).

## This is the free checklist. Here's what it can't do.

It's static — it tells you *what* has to be true and lints text you paste. It cannot
read your app, so it can't tell you which fields are missing on your version right
now, whether your in-app purchase will actually bundle at submission, or whether
your App Availability is set (the trap that passes review and then blocks release).

**The paid _ASC Submission Preflight_ skill does exactly that** — it reads your app's
live state over the App Store Connect API and reports precisely what's still missing
(the required review-detail behind the generic "cannot be reviewed" error, the price-
schedule empty shell, the availability 404 release-trap, the age-rating schema, IAP
bundling), runs a guarded submit dry-run that returns Apple's own authoritative
blocker list, and includes the full rejection-recovery playbook (the 2.3.7/2.3.10
fixes and the resubmission "409 dance").

➡️ **Get the full skill:** <!-- LISTING URL: paste your paid listing link here before posting -->
questions: **overlapjho@yahoo.com**

---

*Free to use and share. Built by an indie iOS developer from shipping their own apps
through App Store review.*
