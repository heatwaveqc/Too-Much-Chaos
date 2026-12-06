# Compressed TMC source catalog — research snapshot 2026-11-28
Issue #1; source main 012e0b5fec1d61c93219037164177b866ffcbfee; TMM Atlas evaluation tree a77d300d96a42ab229f41544c9c120e7cc2e0f38. Foundation roster snapshot cd76153358601c79aa6b61491e955ce5282e3d15 included even though PR #11 remains unmerged. Research only; no mod admission, installation, pin, removal, code or build.

## Inventory method
All 1,181 source-pack project IDs preserved with exact source file IDs. Named Doni leads, the original roster, and concrete Doni evidence projects cross-referenced by exact normalized name and explicit lineage aliases. Addons are distinct records with a parent ecosystem; ports and rewritten successors are grouped without assuming interchangeability. Identical project IDs across releases are one record. Distinct mods solving the same problem remain separate families in a common functional subgroup. Seven additional publisher-verified IDs for named leads recorded separately from source membership. Some name-only leads are unresolved variants/umbrella concepts; not claimed to be unique real projects or confirmed installable. Source catalog category fields were empty; manual name/known-function routing plus a second-pass review of unclassified entries used instead. This is a preliminary functional inventory, not a full source audit of every item.

## Counts
- source_project_ids: 1181
- publisher_verified_additional_ids: 7
- total_numeric_project_ids: 1188
- source_id_families: 1167
- known_id_families: 1169
- lead_only_families: 113
- member_records: 1305
- total_families: 1282
- unresolved_identity: 26
- unresolved_function: 0
- major_review_rows: 39
- lineage_groups: 19

## Catalogs
- families.csv: one row per family/lead, primary function, subgroup, ecosystem, member IDs, aliases, type, provenance, Major status where assessed.
- members.csv: each source project and separate publisher-verified variant/lead, with original source file IDs retained. Blank source file columns = not present in these source manifests.
- major-review.csv: shortlist and comparisons; exact TMM classifications, provisional source-based ratings and estimated candidates separated.
- summary.json: counts and functional buckets.
- major-shortlist.md: compact review list and exceptions.
- functional-overlap.md: comparison queues. No provider winner or removals approved.
- unresolved-identities.csv: source project IDs without verified names, retained losslessly.

## Atlas standard
[11-domain formal rubric](https://github.com/heatwaveqc/Too-Much-Magic-Modpack/blob/a77d300d96a42ab229f41544c9c120e7cc2e0f38/docs/mod-capabilities/mods/advanced-magic-evaluations.md): 0 absent, 1 assistance, 2 significant assistance, 3 independent, 4 superior, 5 transformative. Major = 9–11 independent domains (score >=3), with both personal adventuring and base development breadth; Substantial = 4–8, Minor = 0–3. Combat, protection, survival, gathering, industry, construction, transportation, logistics/storage, life/agriculture, death/recovery, advancement. No external or creative-only capability credits; family scores only where explicit. Previous TMM conversation's Ars Major, Occultism and Iron's Substantial verdicts distinguished from exact committed formal scores. Not every technology or magic mod has a formal rating; numeric ranges are rough screening estimates, not audited ratings. This is not a complexity or power-ceiling ranking.

## Limits / next action
26 exact source IDs still have no verified names (including one placeholder). 0 named entries remain unresolved function. Source identity grouping is conservative; some unverified modern ports, renamed projects and candidate names still need project ID reconciliation, and non-equivalent competitors must not be collapsed. Functional categories are primary editorial navigation, not exhaustive capability claims. Prior TMM classifications are version/family-specific; don't apply blindly to old release variants. No technical compatibility or survival-acquisition validation. Next: resolve remaining unknowns and select target-version providers; owner decides major removal/exceptions. No coding.

## Selection decisions — 2026-11-28
[Owner decision record](owner-decisions-2026-11-28.md) and [selection crosswalk](selection-decisions.csv) record the first exclusion pass. The families.csv owner_selection_status column supersedes earlier editorial dispositions. Historical counts remain unchanged; selection counts are separate in summary.json.

## Review batches — 2026-11-28
See [review guide](review-batches.md), [sortable review table](review-batches.csv), and per-domain group documents. Futurepack referred to TMT #19; All the Wizard Gear excluded under existing Iron's Spells dependency rule. No other owner choices changed. Prior decision document is a historical snapshot; live selection column controls.
