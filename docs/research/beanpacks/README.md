# BeanPack family — source inventory
Research snapshot 2026-11-28; linked to issue #1. No TMC admission or version compatibility implied.

| Pack | CurseForge project | Exact client release | Minecraft | Published | Independent catalog |
|---|---:|---|---|---|---|
| Refried | 610895 | [104R / 4914734](https://www.curseforge.com/minecraft/modpacks/beanpack-refried/files/4914734) | Forge 1.18.2 | 2023-11-30 | [44900](https://www.modpackindex.com/modpack/44900/beanpack-refried) |
| Refrigerated | 392519 | [4.3R / 5979931](https://www.curseforge.com/minecraft/modpacks/beanpack-refrigerated/files/5979931) | Forge 1.19.2 | 2024-12-10 | [60398](https://www.modpackindex.com/modpack/60398/beanpack-refrigerated) |
| Regurgitated | 646530 | [8.8R / 8245298](https://www.curseforge.com/minecraft/modpacks/beanpack-regurgitated/files/8245298) | Forge 1.20.1 | 2026-06-14 | [49423](https://www.modpackindex.com/modpack/49423/beanpack-regurgitated) |

Scope: autismobean's three previously identified projects; latest published client releases, not server packs or all historical revisions. Other unrelated BeanPack names excluded. Catalog data is independently indexed and may differ from exact release manifests; never fill missing exact membership from a catalog alone.

## Extraction and verification
Direct archive access in chat runtime failed (DNS and web binary restrictions). Repository-side research collector attempts official public CDN releases, reads only manifest.json and lists any bundled JAR paths without executing or extracting them. Stores exact CurseForge project/file IDs, required flags, archive SHA-256, loader metadata, counts, independent catalog names and union. The independent catalog API is secondary evidence; its names are joined by project ID, not fuzzy name. Missing names remain blank. See collection-results.json for the recorded results. This is not a build or installation workflow. Do not treat job dispatch as success.

## Initial evidence and screening
CurseForge project-level relations reported 496 entries for Refried and 626 for Refrigerated; these are not exact manifest counts. Release notes confirm Refrigerated added Champions Unofficial, Timeless and Classics Zero, Arcane Tablet and Ars Énergistique in 4.3R. Regurgitated 8.8R added Apothic Fishing, Armourer's Workshop, Doppler, Just Dire Things (Forge) and Sophisticated Inventory Interactions; it removed Farmer's Delight and Refined Storage among others. Earlier pack membership is not proof of current membership. These are illustrative verified changes, not a complete inventory.



## Verified collection result (2026-11-28)
[Run 46158061203](https://github.com/heatwaveqc/Too-Much-Chaos/actions/runs/46158061203) completed successfully and pushed evidence commit `ce578495f5741230f7424ac6e248965c62bda369`. The one-shot workflow is removed from the proposed baseline; the reproducible collector remains. It is not invoked by any automatic workflow.

| Pack | Exact manifest entries | Named via same-pack catalog | Primary loader |
|---|---:|---:|---|
| Refried | 497 | 487 | forge-40.2.10 |
| Refrigerated | 626 | 611 | forge-43.4.6 |
| Regurgitated | 653 | 637 | forge-47.4.15 |

1,776 total manifest rows; 1,060 unique CurseForge projects; 229 common to all three; 119 Refried-only, 165 Refrigerated-only, 289 Regurgitated-only. 26 union rows have no resolved catalog name; exact IDs preserved. Regurgitated includes one additional bundled JAR path (MemoryLeakFix), separately recorded; no claims about non-JAR overrides. Counts include library and other manifest projects, not necessarily gameplay mods. Catalogs are independent name metadata, not exact membership authority.

Static verification: reread all three committed CSVs and the union at the evidence SHA; row counts agree with logs and all manifest project/file pairs appear in the corresponding union column, with zero mismatches. All 1,060 unique IDs present; no game was booted. Archive hashes and catalog timestamps are in collection-results.json.

### Confirmed source discoveries (not admission decisions)
| Project | CurseForge ID | Source |
|---|---:|---|
| Shrink. | 426386 | Regurgitated |
| Animal Tamer | 426266 | Refried |
| Budschie's Morph Mod | 476409 | Refried |
| Identity | 391390 | Refrigerated |
| Inventory Pets | 229380 | Refrigerated |
| Chance Cubes | 233113 | Refried, Refrigerated |
| Buddycards | 425991 | Refried |
| Advanced Hook Launchers | 244849 | Refrigerated |
| Grappling Hook Mod | 238911 | Refried, Refrigerated |
| Avaritia 1.1x | 261348 | Refried |
| Gobber | 301700 | All three |
| Easy Villagers | 400514 | All three |
| Gateways to Eternity | 417802 | All three |
| Rats | 323596 | Regurgitated |
| Ice and Fire: Dragons | 264231 | Refried |
| Armourer's Workshop | 229523 | Refrigerated, Regurgitated |
| Apothic Fishing | 1567024 | Regurgitated |
| Doppler | 1405911 | Regurgitated |
| Beansources | 678936 | Refried |
| Immersive Aircraft | 666014 | Refrigerated |

Next steps: resolve 26 unnamed union IDs, inspect the bundled JAR's provenance, screen gameplay candidates and verify modern versions/ports as a separate admission pass. The source manifest inventory itself is complete for the three selected releases; Boogaloo and Doni remain separate research slices.
