# BeanPack family — source inventory
Research snapshot 2026-11-28; linked to issue #1. No TMC admission or version compatibility implied.

| Pack | CurseForge project | Exact client release | Minecraft | Published | Independent catalog |
|---|---:|---|---|---|---|
| Refried | 610895 | [104R / 4914734](https://www.curseforge.com/minecraft/modpacks/beanpack-refried/files/4914734) | Forge 1.18.2 | 2023-11-30 | [44900](https://www.modpackindex.com/modpack/44900/beanpack-refried) |
| Refrigerated | 392519 | [4.3R / 5979931](https://www.curseforge.com/minecraft/modpacks/beanpack-refrigerated/files/5979931) | Forge 1.19.2 | 2024-12-10 | [60398](https://www.modpackindex.com/modpack/60398/beanpack-refrigerated) |
| Regurgitated | 646530 | [8.8R / 8245298](https://www.curseforge.com/minecraft/modpacks/beanpack-regurgitated/files/8245298) | Forge 1.20.1 | 2026-06-14 | [49423](https://www.modpackindex.com/modpack/49423/beanpack-regurgitated) |

Scope: autismobean's three previously identified projects; latest published client releases, not server packs or all historical revisions. Other unrelated BeanPack names excluded. Catalog data is independently indexed and may differ from exact release manifests; never fill missing exact membership from a catalog alone.

## Extraction and verification
Direct archive access in chat runtime failed (DNS and web binary restrictions). Repository-side research collector attempts official public CDN releases, reads only manifest.json and lists any bundled JAR paths without executing or extracting them. Stores exact CurseForge project/file IDs, required flags, archive SHA-256, loader metadata, counts, independent catalog names and union. The independent catalog API is secondary evidence; its names are joined by project ID, not fuzzy name. Missing names remain blank. See collection-results.json for each success/error; absence of generated files means not yet collected. This is not a build or installation workflow. Do not treat job dispatch as success.

## Initial evidence and screening
CurseForge project-level relations reported 496 entries for Refried and 626 for Refrigerated; these are not exact manifest counts. Release notes confirm Refrigerated added Champions Unofficial, Timeless and Classics Zero, Arcane Tablet and Ars Énergistique in 4.3R. Regurgitated 8.8R added Apothic Fishing, Armourer's Workshop, Doppler, Just Dire Things (Forge) and Sophisticated Inventory Interactions; it removed Farmer's Delight and Refined Storage among others. Earlier pack membership is not proof of current membership. These are illustrative verified changes, not a complete inventory.

Next: once exact rows available, screen each unique project for 1.21.1 NeoForge or successor, scope/side/dependencies, non-horror and chaos fit. Keep original source rows unchanged; classify candidates separately. No Boogaloo or Doni work in this slice.
