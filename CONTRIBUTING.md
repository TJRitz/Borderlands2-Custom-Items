# Contributing an item

Thanks for sharing your gear. Here's how an item gets into the catalog.

## What every submission needs

1. **Name** — what you call it.
2. **Code** — the `BL2(...)` code, copied from
   [TJ Ritz's Borderlands 2 Save Editor](https://github.com/TJRitz/Gibbed.Borderlands2)
   (select the item → copy code). Codes must be made or verified in the
   editor.
3. **Description** — what the item does and what makes it modded, in a
   sentence or two. Say what it needs to work: a DLC, a game mod (UCP etc.),
   or the sanity check disabled ([OpenBLCMM](https://github.com/BLCM/OpenBLCMM) hex edit or the [Sanity Saver](https://bl-sdk.github.io/mods/SanitySaver/) SDK mod) for hybrids.
4. **Screenshot — required.** A picture of the item in game (item card or in
   hand). Any level is fine; what matters is seeing what the item looks
   like. **Submissions without a screenshot don't get merged.**
5. **Author name** — the credit shown in the editor. Your own work only;
   don't submit someone else's item as yours.

The item's level is optional information — the editor re-levels Custom Items
to the player's Sync All cap, so the code's baked-in level is just a starting
point.

## Route 1: issue form (easiest)

Open a [Submit an item](https://github.com/TJRitz/Borderlands2-Custom-Items/issues/new/choose)
issue, fill in the fields, and attach the screenshot. TJ or Aurora will
verify the code loads in the editor, add it to `items.json`, and close the
issue when it's live.

## Route 2: pull request

1. Add your entry to `items.json` (schema below).
2. Save the screenshot as `screenshots/<slug>.png` (slug = item name,
   lowercase, hyphens).
3. Run `python3 tools/generate-pages.py` to regenerate `items/`.
4. Open the PR. Keep it to one item per PR so review stays quick.

### items.json entry schema

```json
{
  "name": "Wisp Jar — Blue (Shock)",
  "author": "YourName",
  "type": "Usable Item",
  "description": "What it does, in a sentence or two.",
  "code": "BL2(...)",
  "screenshot": "screenshots/wisp-jar-blue-shock.png",
  "date_added": "2026-12-01",
  "note": "Optional warning/requirement line shown in the editor.",
  "group": "Community"
}
```

`screenshot` is a required field and the file must exist in the PR.
`date_added` is the day the item joins the catalog (ISO date).

## Review flow

- TJ/Aurora paste the code into the editor and confirm it loads and matches
  the description and screenshot.
- Entries that don't decode, don't match their screenshot, or claim someone
  else's work are sent back with a note on the issue/PR.
- Once merged, the item appears in the editor's Custom Items category on the
  next catalog refresh — no editor update needed.

## Hybrids and warnings

Impossible part combos (hybrids) are welcome, but label them: the game's
sanity check deletes hybrids on load in a patched game unless the Cheat
Engine bypass is running, so the note should say to keep the item in the
Bank. Items that need a game mod (UCP replacers etc.) or a DLC must say so
in the description/note.
