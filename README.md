# Borderlands 2 Custom Items

A community catalog of modded Borderlands 2 gear for
[TJ Ritz's Borderlands 2 Save Editor](https://github.com/TJRitz/Gibbed.Borderlands2).

Make a custom item in the editor, save its code, and share it here — it shows up
in everyone's editor under **Custom Items** (New Weapon / New Item → Custom Items,
or the Custom Items filter in the gear browser), with your name on it.

## How it works

- [`items.json`](items.json) is the catalog and the single source of truth. The
  editor downloads it, caches it, and lists every entry with author credit and
  its screenshot. Offline, the editor falls back to its built-in catalog.
- [`items/`](items/) holds one readable page per item, generated from
  `items.json` (`python3 tools/generate-pages.py`).
- [`screenshots/`](screenshots/) holds the in-game screenshot for each item.

## Submit your item

Two ways — pick whichever you like:

1. **Issue form (easiest):** open a
   [Submit an item](https://github.com/TJRitz/Borderlands2-Custom-Items/issues/new/choose)
   issue and fill it in. You need:
   - the item's name,
   - its `BL2(...)` code (copy it from the editor),
   - a description of what it does,
   - **a screenshot of the item in game — required.** Any level is fine; what
     matters is seeing what the item looks like.
2. **Pull request:** add your entry to `items.json`, drop the screenshot in
   `screenshots/`, run `python3 tools/generate-pages.py`, and open the PR.

Every submission is verified before it merges: the code must load in TJ Ritz's
Borderlands 2 Save Editor and produce the item described. See
[CONTRIBUTING.md](CONTRIBUTING.md) for the full flow.

## Rules

- Codes must be made or verified in TJ Ritz's Borderlands 2 Save Editor.
- A screenshot is required with every submission. No screenshot, no merge.
- Credit stays with the maker — don't submit someone else's item as your own.
- Say what the item needs: some modded gear only works with a mod installed
  in game, some needs a DLC, and hybrids (impossible part combos) are deleted
  by the game's sanity check unless it is disabled — via Settings →
  Game Patches in the editor, an
  [OpenBLCMM](https://github.com/BLCM/OpenBLCMM) hex edit, or the
  [Sanity Saver](https://bl-sdk.github.io/mods/SanitySaver/) SDK mod — keep
  those in the Bank. Put that in the description/note so nobody loses gear
  by surprise.
- No stolen credit, no malware links, no drama. This is a gear shelf, not a
  billboard.

## The seed catalog

The first 41 entries are TJ's seed set: cut content (the Wisp Jars and Bloody
Harvest Candies), max-roll class mods, and the classic hybrid set, each
verified against the editor's codec. Their screenshots are being captured in
game and will land in `screenshots/` — until then those entries show without
an image in the editor.

## License

Catalog content (codes, descriptions, screenshots) is shared for community
use under the [MIT License](LICENSE). Submitters keep credit through the
`author` field. Borderlands is a trademark of Gearbox Software / 2K; this is
a fan project, not affiliated with them.
