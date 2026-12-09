# Engineering notes and current evidence

## AI-assisted development workflow
The working approach is to use AI models and coding agents to help interpret requirements, inspect a repository, plan bounded changes, explain diffs and diagnose failures. Generated changes remain subject to human review and executable tests. For software touching network configuration, processes or files, safety checks and rollback behaviour matter as much as the happy path.

## Local model experiments
Ollama has been used as a local model runtime. Development notes include experiments across compact local model families such as Llama, DeepSeek, Gemma, Phi and Qwen, alongside cloud-hosted model options. Exact tags and versions change; capture them at the time of each repeatable evaluation.

## Development environment context
The main development context discussed for these projects is Windows 11 Pro on an HP EliteBook 840 G3 with approximately 8 GB RAM. This is relevant when discussing why quantized, compact local models and resource-aware workflows matter. It is not a controlled hardware benchmark.

## What the portfolio does not claim
- Professional employment as an AI engineer.
- Commercial deployment or paying customers for the listed personal projects.
- Open-source contributions that have not actually been merged or accepted.
- Fully passing current test suites without fresh execution evidence.
- Production-level security review or external audit of the VPN or PC-control software.
