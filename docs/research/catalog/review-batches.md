# TMC candidate review batches — 2026-11-28
Scope: all 1282 catalog families/leads at f089d4a441e9a8555bf230ec3813dbeff15d52b5. Each family assigned a single primary review group, plus role, action and triage lane. This is **editorial grouping**, not full upstream verification, provider selection or admission. Existing decisions preserved except Futurepack referral at owner request and one derived excluded-parent row (All the Wizard Gear). No code/pins/build.

## Triage lanes
- A: gameplay-first — chaos, powers, creatures, encounters, physics and travel; explicit keeps.
- B: secondary gameplay, lifestyle, worlds, machines, storage, and provider comparison.
- C: optional cosmetics/presentation.
- D: infrastructure/dependency/stack review after feature selection. Recipe viewers/maps get a provider comparison instead.
- R: unresolved identities, umbrella leads, fan projects, pack-specific or permission-limited holds, proposed horror omissions.
- X: excluded history or referred to TMT; not active. Existing historical source records remain immutable.
These are review order hints, not approvals. A retained family addon may be in A if its own mechanic is a high-priority functional competitor.

## Counts
| Review domain | Active/review/hold entries | Subgroups |
|---|---:|---:|
| Atmosphere and cosmetics | 68 | 13 |
| Building and lifestyle | 72 | 7 |
| Chaos and random events | 37 | 9 |
| Character and equipment | 110 | 13 |
| Conflict and encounters | 52 | 6 |
| Creatures and companions | 38 | 5 |
| Evidence and holds | 29 | 3 |
| Food and renewable resources | 60 | 6 |
| Infrastructure | 367 | 19 |
| Machines and gadgets | 80 | 10 |
| Pack and multiplayer systems | 28 | 6 |
| Reality and identity | 58 | 16 |
| Storage and transport of goods | 69 | 6 |
| Travel and vehicles | 22 | 4 |
| Worlds and exploration | 85 | 9 |
| **Total** | **1175** | **132** |

## Recommended review sequence
1. Chaos and random events; reality and identity. Select disaster, scaling, morphing, physics, cloning and prank providers. Test coexistence only after choices.
2. Creatures and companions; conflict and encounters; character and equipment. Preserve existing owner keeps, inspect insect army candidates and superhero/Warhammer dependencies, screen horror and broad progression. Keep absurd gear without forcing a quest chain.
3. Travel and vehicles; building and lifestyle; food and renewable resources; worlds and exploration. Compare vehicles, biomes, structure density, cozy activities and bean-related features. Not all similar decor/food mods are mutually exclusive.
4. Machines and gadgets; storage and transport of goods; pack and multiplayer systems. Decide basic utilities and Create addons, not wholesale tech progression by inertia. FTB quest/claim/teams and custom bean economy remain distinct.
5. Atmosphere and cosmetics; infrastructure. Choose renderer, recipe viewer, maps, performance stack; close mandatory dependencies for chosen features rather than installing every collected library.
6. Resolve remaining identities and holds in parallel. Preserve exact source IDs; no fuzzy guesses or forced modern ports.

## Group files
- [Atmosphere and cosmetics (68)](groups/atmosphere-and-cosmetics.md)
- [Building and lifestyle (72)](groups/building-and-lifestyle.md)
- [Chaos and random events (37)](groups/chaos-and-random-events.md)
- [Character and equipment (110)](groups/character-and-equipment.md)
- [Conflict and encounters (52)](groups/conflict-and-encounters.md)
- [Creatures and companions (38)](groups/creatures-and-companions.md)
- [Evidence and holds (29)](groups/evidence-and-holds.md)
- [Food and renewable resources (60)](groups/food-and-renewable-resources.md)
- [Infrastructure (367)](groups/infrastructure.md)
- [Machines and gadgets (80)](groups/machines-and-gadgets.md)
- [Pack and multiplayer systems (28)](groups/pack-and-multiplayer-systems.md)
- [Reality and identity (58)](groups/reality-and-identity.md)
- [Storage and transport of goods (69)](groups/storage-and-transport-of-goods.md)
- [Travel and vehicles (22)](groups/travel-and-vehicles.md)
- [Worlds and exploration (85)](groups/worlds-and-exploration.md)
Full sortable machine-readable table: [review-batches.csv](review-batches.csv), including X history rows. Each lane file lists every non-X family, subgroup, triage, selection status and identity pointer.

## Focused source checks
- [Beansources](https://www.curseforge.com/minecraft/mc-mods/beansources): Refried-exclusive content, not a random bean feature.
- [All the Wizard Gear dependencies](https://www.curseforge.com/minecraft/mc-mods/all-the-wizard-gear/relations/dependencies): requires owner-excluded Iron's Spells; exclude by established parent rule.
- [Boogaloo Core](https://www.curseforge.com/minecraft/mc-mods/boogaloo-core) / [source pack](https://www.curseforge.com/minecraft/modpacks/integrated-boogaloo): pack-specific features, not verified standalone.
- [AntOS](https://www.curseforge.com/minecraft/mc-mods/antos): computer-based guidebook tools.
- [Phobia Filter](https://modrinth.com/mod/phobia-filter): client accessibility/presentation, not horror content.
- [Electric Boogaloo](https://modrinth.com/mod/electric-boogaloo): zombie content.
- [TMT #19](https://github.com/heatwaveqc/Too-Much-Tech-Modpack/issues/19): Futurepack referred for compatibility research. No approval or platform change.

All other grouping uses prior source evidence and known/name-inferred functions, not a new per-project source audit. 26 unknown exact IDs remain, 113 name-only leads remain. Some known-ID ports and names still require reconciliation; no compatibility or dependency closure assumed.
