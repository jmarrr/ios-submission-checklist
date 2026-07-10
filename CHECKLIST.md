# iOS submission checklist (free)

A plain, manual pre-submission checklist. Walk it before you hit Submit. It won't
tell you which items are *currently* missing on your app — for that you need the
live API audit in the paid skill (see the README) — but it's the map of what has to
be true.

## Listing text (run `lint.py` on each field)

- [ ] No third-party platform names anywhere — no "Android", "Windows", "Google
      Play", "Play Store" (Guideline **2.3.10**, banned in every field).
- [ ] No price references in the **name / subtitle / keywords / icon / screenshots**
      (Guideline **2.3.7**). This includes "free", "no subscription", "pay once",
      "forever", "no ads" — not just "$4.99". Price is fine in the **description**
      and promotional text only.
- [ ] Each locale has a description, keywords, and a support URL.
- [ ] `whatsNew` is **empty** on a first 1.0 (it's rejected there) and **filled** on
      every later version.

## Required fields people forget

- [ ] **App review contact details** are filled in for the version. (Missing these
      throws a generic "this version cannot be reviewed" with no hint why.)
- [ ] **Privacy policy URL** is set for every locale, not just the primary one.
- [ ] **Primary category** is chosen.
- [ ] **Age rating** questionnaire is completed.
- [ ] **Content rights** declaration is set.
- [ ] **Price** is actually scheduled (a new app ships with an empty price shell that
      looks set but isn't).
- [ ] A **build** is uploaded, processed, and attached to the version.
- [ ] The **App Privacy** label (data-collection questionnaire) is published — this
      one is web-UI only and is the last thing that unblocks submission.

## The trap that bites *after* approval

- [ ] **App Availability is set.** If it's unset, your app passes review and then
      **cannot be released** — it sits approved-but-not-live with no obvious cause.
      Confirm your territories are selected before you submit.

## If you have an in-app purchase

- [ ] The IAP is fully configured (localization, price, review screenshot,
      availability) **before** you create any review submission.
- [ ] After submitting, **verify** the IAP actually went to review with the app —
      the first-submission bundling is a known failure point.

---

**This is the checklist. The paid [ASC Submission Preflight skill] reads your app's
live state over the App Store Connect API and tells you exactly which of these are
missing right now** — plus a guarded submit dry-run that returns Apple's own blocker
list, the IAP-bundling logic, and the rejection-recovery playbook (the 2.3.7/2.3.10
fixes and the resubmission "409 dance"). See the README for where to get it.
