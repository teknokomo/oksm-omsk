# OKSM-OMSK — OMSK-MEA profile and reference implementation

**ОКСМ-Омск — профиль OMSK-MEA и эталонная реализация для метапроекта «Омск — столица мира»**

Status: **0.1.0 (draft, 2026-12-27)**.

This repository contains the Omsk-specific work on the **OKSM / ОКСМ** standard ([`teknokomo/oksm`](https://github.com/teknokomo/oksm)):

- **`profiles/omsk/`** — **OMSK-MEA** profile of OKSM: Omsk and Omsk Oblast, 20 renovation directions, Russian regulatory layer, pilot slices, Kiberplan/Universo Platformo links.
- **`omsk-meta-core/`** — reference implementation of the metaproject «Омск — столица мира» (skeleton v0.1.0): 20 directions, programme registry, standards/organisations registries, ontology profile, ADRs.
- **`research/2026-12-27-metropolis-documentation-methodology/`** — Gemini/ChatGPT deep research, synthesis and sources that founded OKSM and OMSK-MEA.
- **`research/2026-12-27-suzdal-interpretation-network/`** — source corpus, video transcripts, concept documentation of the Suzdal Interpretation Network, and Gemini/ChatGPT synthesis on a possible interpretation layer for OMSK-MEA (without changing the OKSM core).

The universal, territory-agnostic core of the standard lives separately in [`teknokomo/oksm`](https://github.com/teknokomo/oksm) (local sibling checkout: `../oksm/`). Rule: **Omsk-specific content never enters the universal core**; it lives here and references the core.

## Repository structure

```text
oksm-omsk/
├── README.md, README.ru.md, AGENTS.md
├── profiles/omsk/           # OMSK-MEA profile (profile.yaml, README, compliance-ru.md)
├── omsk-meta-core/          # reference implementation (portfolio, registries, ontology, ADRs, tests)
└── research/                # deep research and synthesis (2026-12-27)
```

## Quick start

The standard repository `oksm` must be checked out next to this repository (`../oksm/`).

```bash
# validate the OMSK-MEA profile against the OKSM standard
python3 ../oksm/validators/validate.py profile profiles/omsk

# validate the reference implementation against OKSM + OMSK-MEA
python3 ../oksm/validators/validate.py project omsk-meta-core --profile profiles/omsk

# validate OKSM itself and all profiles available to it
python3 ../oksm/validators/validate.py all

# tests
python3 -m unittest discover -s omsk-meta-core/tests -v
python3 -m unittest discover -s tests -v
```

## Related documents

- OKSM standard (universal core): [`teknokomo/oksm`](https://github.com/teknokomo/oksm) — [`README.ru.md`](https://github.com/teknokomo/oksm/blob/main/README.ru.md) / [`README.md`](https://github.com/teknokomo/oksm/blob/main/README.md)
- OMSK-MEA profile: [`profiles/omsk/README.md`](profiles/omsk/README.md)
- Reference implementation: [`omsk-meta-core/README.md`](omsk-meta-core/README.md)
- Research basis: [`research/2026-12-27-metropolis-documentation-methodology/README.md`](research/2026-12-27-metropolis-documentation-methodology/README.md)
- Suzdal Interpretation Network research and interpretation-layer synthesis: [`research/2026-12-27-suzdal-interpretation-network/README.md`](research/2026-12-27-suzdal-interpretation-network/README.md)
- Repository agent rules: [`AGENTS.md`](AGENTS.md)
- Russian README: [`README.ru.md`](README.ru.md)
