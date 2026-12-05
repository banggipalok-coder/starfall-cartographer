# Starfall Cartographer

A complete, original space-exploration game in a single offline HTML file.
Open `index.html` in any desktop browser — no network, no build step, no external assets.

## The game

You captain the survey ship **ISV Meridian** on the edge of known space.
Chart a procedurally generated galaxy of 45 star systems and reach the
**Galactic Core** at the far side of the chart within 60 days.

- **Jump** between systems inside your range ring — longer jumps burn more fuel.
- **Scan** systems to chart planets, mineral belts, and anomalies; earn score and data cores.
- **Mine** scanned systems for credits (up to 3 digs each) — but mining attracts attention.
- **Dock** at ringed stations to refuel and repair for credits.
- **Events**: pirate ambushes, derelict arks, solar flares, wandering traders,
  strange signals, and rescue beacons — every choice has consequences.
- **Hazards**: radiation belts around some stars scorch your hull.
- **Endings**: reach the Core for a big bonus, or run out of hull, fuel, or days.
  Final score combines discoveries, data cores, credits, and distance charted,
  graded S / A / B / C / D, with a saved personal best.

## Controls

- Mouse: click a system to select it, click again to jump
- `Enter` jump · `←`/`→` cycle targets · `S` scan · `M` mine · `R` refuel/repair
- `H` help · `N` new expedition

Animated canvas starfield with nebulae, pulsing stars, dashed route plotting,
and an animated ship with engine trail. Optional WebAudio sound effects.

## Files

- `index.html` — the whole game (self-contained)
- `screenshots/` — real headless-Chromium renders of the game
- `LICENSE` — MIT

Built for the make.fun bounty "Make the best space exploration game".
Entry fee was not stated on the bounty page at build time (unverified);
nothing has been submitted yet.
