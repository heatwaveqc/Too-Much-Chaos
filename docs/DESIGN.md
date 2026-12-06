# Design record — 2026-11-28

**Historical foundation snapshot (2026-11-28). Later owner decisions in linked issues and the [catalog selection record](research/catalog/owner-decisions-2026-11-28.md) take precedence; this document is not a new approval or complete current design.**

## Confirmed direction
- Too Much Chaos: incoherent kitchen-sink modpack, no mod treated as mandatory centerpiece, no pack-wide progression. Doni Bobes non-horror mods, Integrated Boogaloo and BeanPack family are discovery sources. Beachparty, rats, ants, cyberzombies, Origins, vampires, Ice and Fire, Sophisticated Storage, Create and weird add-ons (including Estrogen), Avaritia-style extreme gear, insect/creature armies, Chaos Space Marines are requested targets. Exact providers subject to compatibility research.
- Quest book sometimes useful. Comedy, surprise and multiplayer interaction; technical stability is not optional.
- Bean Exchange: twenty items the shop buys and twenty it sells; random items and independently random prices, refreshed every five minutes. Prices in beans = d10 * 3^(exploding d2). Roll d2 until 1, summing all rolls (total 1+2k for k preceding 2s). Item value does not determine price.
- Currency is vanilla potato renamed Bean. Baked Potato -> Cooked Bean; Poisonous Potato -> Rotten Bean; Create Potato Cannon -> Bean Cannon; rename potato-related localization throughout installed mods without changing art, IDs, recipes or functionality. Never explain joke to players. Currency EMC is the actual potato EMC in the pack, not fixed at 1; 8 was an uncertain recollection, not a forced override.
- Custom plantable Magic Beans inspired by Random Things: random harvest item weighted inversely to EMC (w=1/EMC). Registry scope and missing EMC handling need technical specification.
- ProjectE Philosopher's Stone: hidden recipe of nine randomly selected items each worth 16–1600 EMC inclusive; replace default recipe.
- TMC Classic: identical content and mechanics, black-and-white rendering only. World option or separate client profile to evaluate.
- Too Easy Villagers: Easy Villagers item held, right-click air to trade without placement.
- Chaos Fairy: hangs around, says “Hey, Listen!” every 2–20 minutes and gives quest; ignoring long enough triggers random Gateway against player.
## Proposals, not settled
- Marbles as physical sanity items: loss/recovery rules, threshold and effects unresolved.
- Market server-wide offers, limited vs unlimited stock, pool weighting, UI and wallet/physical payment details.
- Philosopher's Stone recipe shapeless/distinct/world-persistent and clue acquisition through loot or quests; pending owner decision. Avoid a brute-force-only secret unless owner chooses it.
- Magic Bean tiers, harvest quantity, no-EMC handling and extra random events.
- Classic distribution via separate Prism profile (preferred candidate, not settled).
- Random starter gifts, trader stock, random bounties/events, Lucky Block custom outcomes and absurd advancements are candidates, not commitments.
