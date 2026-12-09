# Udoka Ifeanyi Ugwu | Software & AI Engineering Portfolio

[![PC Agent tests](https://github.com/udokablake-prog/udoka-ai-engineering-portfolio/actions/workflows/pc-agent-tests.yml/badge.svg)](https://github.com/udokablake-prog/udoka-ai-engineering-portfolio/actions/workflows/pc-agent-tests.yml) [![Portfolio website](https://img.shields.io/badge/portfolio-live-brightgreen)](https://udokablake-prog.github.io/udoka-ai-engineering-portfolio/)

**Live portfolio:** https://udokablake-prog.github.io/udoka-ai-engineering-portfolio/

I build and iterate on Python software prototypes spanning Windows utilities, networking and local AI. My current interests are AI-native software development, practical LLM evaluation, developer tooling and permission-aware agentic systems.

- **Base:** Port Harcourt, Nigeria
- **Focus:** Python · local LLMs · AI-assisted development · Windows systems · networking
- **GitHub:** [@udokablake-prog](https://github.com/udokablake-prog)
- **X:** [@udokaugwu111](https://x.com/udokaugwu111)

## Selected projects

| Project | What it explores | Status |
|---|---|---|
| [CountryVPN](projects/countryvpn/README.md) | A Windows desktop VPN prototype using WireGuard, routing and network diagnostics. | Prototype; source migration and further network testing pending |
| [PC Guardian](projects/pc-guardian/README.md) | A Python Windows utility for memory-pressure monitoring, alerts and user-directed process review. | Prototype; historical test failures require a fresh run |
| [FreeD](projects/freed-local-ai-assistant/README.md) | A Python assistant prototype communicating with locally hosted Ollama models. | Prototype; desktop-agent capabilities remain exploratory |
| [PC Agent](projects/pc-agent/README.md) | A separate Windows command-line assistant using local Ollama intent classification and Python-validated actions. | Source included; Windows integration testing pending |

## AI-assisted engineering approach

I use coding agents to help translate requirements into bounded changes, inspect code, debug issues and compare approaches. Generated changes remain subject to review, tests and safety checks. The [model-evaluation framework](docs/model-evaluation-framework.md) documents criteria for comparing models and coding tools; it is a framework, not a fabricated benchmark report.

## Repository contents

- Project summaries and known limitations.
- A source-backed PC Agent prototype and unit tests.
- A model and coding-agent evaluation framework.
- Security and public-release checklists.
- A static portfolio page in [index.html](index.html).

## Evidence and limitations

This repository contains documentation, a static portfolio page and a source-backed PC Agent prototype. It does not yet contain the complete source code for CountryVPN, PC Guardian or FreeD. Those project descriptions are based on recorded development work; their source trees must be migrated, reviewed for secrets and tested before being represented as public source repositories. Prototypes are not described as production-ready products.
