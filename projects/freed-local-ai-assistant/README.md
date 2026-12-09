# FreeD — Local AI assistant prototype

**Status:** Personal Python prototype. Desktop-control capabilities are exploratory and are not presented as a completed autonomous agent.

## Purpose
A local assistant project built around Python and an Ollama-hosted language model. The longer-term idea is to provide controlled assistance with desktop workflows while retaining clear user permission boundaries.

## Work undertaken
- Python orchestration prototype in `freed_core.py`.
- Communication with the local Ollama generation endpoint (`/api/generate`).
- Local model experimentation, with `llama3.2:3b` used as a default in a development configuration.
- Experiments with model choice, local resource constraints, prompt handling and response generation.
- Exploration of future file, application, browser and terminal workflows.

## Current boundaries
Local inference does not make an action safe by itself. Any future desktop-control feature should require explicit permissions, use a limited allowlist, preview consequential actions, log actions and offer a reliable stop/abort path. Terminal access should not be invoked unless an approved task requires it.

## Next verification
- [ ] Migrate the actual source tree, including `freed_core.py` and dependency declarations.
- [ ] Remove local paths, secrets and machine-specific configuration.
- [ ] Document exact Python and Ollama requirements and tested model tags.
- [ ] Add tests for timeouts, API errors, malformed responses and cancellation.
- [ ] Separate model suggestions from verified system facts in the UI and logs.

The current portfolio does not claim a full Jarvis-style desktop agent or production-grade autonomous control.
