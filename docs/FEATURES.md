# First-party feature specifications

**Historical initial specifications; later owner decisions and live linked issues supersede this snapshot. Do not infer implementation approval or current completeness from these notes.**

Status: design/research only. No implementation or runtime acceptance claimed. See linked issues in WORK-LEDGER.md.

## Bean Exchange (#2)
Roll d10 uniformly and k consecutive 2s before first 1; price d10 * 3^(1+2k). Probability of k is 2^(-k-1); unbounded mathematical mean. Example k=0 prices 3–30, k=2 prices 243–2430. No EMC scaling. Exactly 20 buy and 20 sell positions refresh every 300 seconds. Proposed server authoritative shared snapshot, countdown, stale-offer rejection, overflow-safe exact arithmetic, atomic debit/credit and item transfer. Avoid unbounded numeric serialization or silent overflow; representable range policy and stock limits need owner resolution. Test deterministic RNG fixtures, rollover, concurrency, insufficient funds, full inventories, crash/restart and currency integration.

## Magic Beans (#3)
Grow plantable magic beans; harvest random survival items with positive known EMC weighted 1/EMC (normalized over eligible pool). Exclude zero/negative EMC and technical items as proposed technical safeguards; document no-EMC policy before shipping. Build after ProjectE mappings ready; invalidate on supported mapping reload. Do not equate relative weight with absolute chance. Keep ordinary farming automation possible. Test weights, extreme values, empty pool, reload, server authority, automation and item validity.

## Hidden Philosopher's Stone (#4)
Nine random ingredients with 16 <= EMC <= 1600. Disable default recipe and hide replacement from recipe viewers/book. Research registry/mapping initialization and recipe sync exposure; avoid claiming secrecy from server operators or modified clients. Proposal: persistent per-world selection, shapeless, distinct, hidden clues; owner to settle lifecycle, shape, duplicate and clue policy. Test all nine eligible, correct craft only, normal recipe gone, no ordinary recipe viewer discovery, reload consistency if persistence approved.

## Too Easy Villagers (#5)
Dependency Easy Villagers. Right-click in air with held villager item opens normal trade interface while villager stays an inventory item. Right-click block preserves normal placement. Investigate exact data components and merchant API. Server verifies hand/slot and item identity for each transaction; close menu if item moved, consumed or replaced. Persist offers, uses, XP, profession, discounts and identity to same item; do not duplicate villager or offers on close/reconnect. Determine restock rules by native parity or owner decision. Test ordinary trades, repeated trades/exhaustion, two players, moving/dropping item, disconnect, save/reload and block placement. No actual integration yet.

## Chaos Fairy (#6)
A fairy hangs around player. At random intervals from 2 to 20 minutes, “Hey, Listen!” and a quest. If player ignores it long enough, trigger a randomly selected Gateway on that player. Candidate dependency: Gateways to Eternity. Proposed server-side per-player state machine: idle -> prompt/quest -> resolved or ignored -> gateway -> idle; persistent quest ID and timers, once-only escalation; no duplicate active gateway. Research actual gateway API and eligible quest/provider integration. Open owner choices: grace period, repeat reminders, acknowledgment vs completion, rewards, quest pool, which gateways count, spawning constraints (claims, unsafe terrain, offline/AFK, concurrent gateway), fairy acquisition/visibility. Preserve intended disruption rather than neuter it. Test time bounds, quest delivery, ignored expiry, random gateway activation, acknowledgment path, reload, disconnect and simultaneous players. Use original assets/audio or licensed assets; no unlicensed game audio assumed.

## Localization (#7)
Resource pack overrides, canonical vanilla potato currency; scan mod language keys and review potato-related text. No art or mechanics changes. Actual native potato EMC retained. Check Bean Cannon, crops and foods; untranslated locales are not yet scoped. Keep explanation out of player-facing materials.

## Classic (#8)
Evaluate client-only grayscale postprocess that includes gameplay, HUD and menus where feasible, same mod manifest and multiplayer server. No world behavior changes; check rendering coverage, shader stack, accessibility and performance.

## Marbles (#9)
Concept only. Physical sanity items; owner to determine consequences and loss/recovery. Avoid horror conventions.
