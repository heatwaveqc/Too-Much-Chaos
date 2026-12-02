# Too Much Chaos — agent bootstrap
Shared repository: heatwaveqc/Tyr-Development-Standards
Revision: ed481701adfddb3c8f0acbb6ffd1945587a40dcb
Profile: Minecraft

Before mutations retrieve the [shared core](https://github.com/heatwaveqc/Tyr-Development-Standards/blob/ed481701adfddb3c8f0acbb6ffd1945587a40dcb/AGENTS.md), applicable routes and Minecraft profile at this exact revision. If inaccessible, report blocker and stop affected mutations.

## Local contract
- Design authority: owner; approved decisions and proposals are distinguished in docs/DESIGN.md and feature specs. No mandatory pack-wide progression or horror focus. Preserve intentionally absurd balance; fix technical failures.
- Canonical work ledger: docs/WORK-LEDGER.md plus linked issues. Candidate inventory: docs/MOD-ROSTER.md; only a resolved, pinned manifest constitutes installation scope.
- Main is accepted baseline; only permanent branch initially. Temporary feature/research branches with one writer, one PR, exact SHA handoff. Owner approves merges until integration authority is delegated. Initial empty-repository README is the bootstrap exception; future work via PR.
- Quick checks: static metadata, source checks and scoped compilation/unit tests once configured. No full modded boot, full roster assembly, launcher packaging, publication or destructive actions without explicit per-run owner approval. Do not infer runtime acceptance.
- Project timezone America/Phoenix. Target 1.21.1 NeoForge Java 21 provisional; exact loader/mappings/dependency pins pending.
- Keep player-facing materials free of secret recipe ingredients and explanations of localization jokes; this public repo contains developer spoilers.
- Shared pin updates require reviewed PRs. No automatic inheritance of TMM gameplay, branch structure or automations.
