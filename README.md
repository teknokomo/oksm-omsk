🇬🇧 **English** | 🇷🇺 [Русский](README.ru.md)

[![Version](https://img.shields.io/badge/version-0.1.0-blue)](omsk-meta-core/VERSION)
[![License: Omsk Open License](https://img.shields.io/badge/license-Omsk%20Open%20License-green)](LICENSE.md)

![Teknokomo — 73rd Meridian](docs/assets/teknokomo-om73-en.jpg)

## Developers

Developed by [Vselenskaya Gvardiya (Teknokomo)](https://universo.pro/). Author: Vladimir Levadny.

Made with the support of the [73rd Meridian Consortium](https://om73.ru).

# OKSM-OMSK — OMSK-MEA profile and reference implementation

**ОКСМ-Омск — профиль OMSK-MEA и эталонная реализация для метапроекта «Омск — столица мира»**

Status: **0.1.0 (draft)**.

This repository contains the Omsk-specific work on the **OKSM / ОКСМ** standard ([`teknokomo/oksm`](https://github.com/teknokomo/oksm)):

- **`profiles/omsk/`** — **OMSK-MEA** profile of OKSM: Omsk and Omsk Oblast, 20 renovation directions, Russian regulatory layer, pilot slices, Kiberplan/Universo Platformo links.
- **`omsk-meta-core/`** — reference implementation of the metaproject «Омск — столица мира» (skeleton v0.1.0): 20 directions, programme registry, standards/organisations registries, ontology profile, ADRs.
- **`omsk-meta-core/experimental/eep-001-ieo/`** — planned non-normative pilot of OKSM experimental pattern EEP-001 (Interpretation and Evidence Overlay / слой трактовок и доказательств) for OMSK-MEA; not part of profile conformance.

The universal, territory-agnostic core of the standard lives separately in [`teknokomo/oksm`](https://github.com/teknokomo/oksm). Rule: **Omsk-specific content never enters the universal core**; it lives here and references the core.

## Repository structure

```text
oksm-omsk/
├── README.md, README.ru.md, AGENTS.md, CLAUDE.md, LICENSE.md, LICENSE-RU.md
├── docs/assets/             # repository README banners
├── profiles/omsk/           # OMSK-MEA profile (profile.yaml, README, compliance-ru.md)
└── omsk-meta-core/          # reference implementation (portfolio, registries, ontology, ADRs, tests, experimental pilot plan)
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
- Planned experimental EEP-001 pilot (non-normative): [`omsk-meta-core/experimental/eep-001-ieo/README.md`](omsk-meta-core/experimental/eep-001-ieo/README.md)
- Agent instructions: [`AGENTS.md`](AGENTS.md) / [`CLAUDE.md`](CLAUDE.md)
- License: [`LICENSE.md`](LICENSE.md) (English) / [`LICENSE-RU.md`](LICENSE-RU.md) (Russian)
- Russian README: [`README.ru.md`](README.ru.md)
