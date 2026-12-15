# Too Much Chaos — agent bootstrap and local contract

Shared repository: Tyr-Development/Tyr-Development-Standards
Governance ref: main (resolve full SHA at session startup)
Profile: Minecraft

Read [current shared core](https://github.com/Tyr-Development/Tyr-Development-Standards/blob/main/AGENTS.md), applicable routes and Minecraft profile at the same resolved current main SHA, plus this local contract. Record the SHA; recheck before mutations/build decisions, material scope changes and handoff; reload at a safe transaction boundary. If unavailable stop affected mutations. Follow [adoption and downstream review](https://github.com/Tyr-Development/Tyr-Development-Standards/blob/main/workflows/adoption.md); keep executable build/CI tooling and software artifacts pinned. Before build selection/dispatch, flag pending standards-review issues, applicability and owner/next action; preserve existing authorization gates.

## Local contract
- Independent multiplayer chaos-first modpack, not horror or mandatory central progression. Owner controls gameplay, roster, balance, architecture and release decisions; approved issues and research under docs/ are the durable record. Preserve deliberately absurd balance and localization jokes while fixing technical failures. Do not expose secret recipes in player-facing material.
- Main is accepted source baseline, not a playable build. Only main is permanent initially; temporary branches have one writer, issue-linked reviewed PR and exact SHA handoff. Owner approves merges until integration authority is explicitly delegated. Preserve active PR #11's separately owned broader foundation work; reconcile governance against main before merging it. No TMM branch topology or automations inherited.
- Provisional target Minecraft 1.21.1 / NeoForge / Java 21; actual resolved pins and installation scope must be verified. No full build, assembly, game boot, launcher package, release or destructive action without explicit owner authorization per run. Quick source/metadata checks and scoped compilation/unit tests where configured do not establish gameplay acceptance.
- Use GitHub issues and linked PRs as canonical ledger. Respect shared statuses, existing workstreams and stricter local requirements. Keep pack-specific data here and reusable production code in the appropriate Tyr mod/library. Project timezone America/Phoenix.
