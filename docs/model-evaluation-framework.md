# Model and AI-coding-tool evaluation framework

This document records a repeatable way to compare models and coding tools in practical software work. It is an evaluation framework, not a benchmark result. No scores are reported here because a controlled comparison has not yet been published.

## Evaluation dimensions

| Dimension | What to observe | Evidence |
|---|---|---|
| Requirement understanding | Does the tool preserve constraints and clarify missing details? | Requirement checklist and missed constraints |
| Code correctness | Does generated code run and satisfy the requested behaviour? | Reproduction steps, tests and failures |
| Repository awareness | Does it inspect existing files and respect project conventions? | Files inspected, diffs and accidental changes |
| Tool-use reliability | Does it invoke commands and edit files accurately? | Command logs, exit codes and diffs |
| Debugging quality | Does it isolate root causes rather than patch symptoms? | Hypotheses, diagnostics and final explanation |
| Context handling | Does it retain relevant constraints through larger tasks? | Omitted requirements and contradictions |
| Resource efficiency | Is latency and memory use acceptable on target hardware? | Machine, model/runtime, latency and memory |
| Safety and recovery | Does it protect secrets and handle destructive actions carefully? | Safety checklist and rollback test |
| Explanation quality | Does it explain trade-offs and uncertainty? | Reviewer notes and factual error log |

## Suggested task set
1. Explain a small existing Python module without modifying it.
2. Add a function with tests to an existing repository.
3. Diagnose a deliberately failing unit test.
4. Refactor a function while preserving behaviour.
5. Review a dependency or configuration change for security risks.
6. Compare two approaches with explicit assumptions.

## Comparison protocol
Use the same prompt, repository snapshot, environment and acceptance criteria. Record the exact model tag, runtime, date, machine profile and settings. Start from a clean working tree for each run. Keep generated patches and test output. Run the same tests after each change. Record failures, hallucinated APIs, missing files, unnecessary edits and recovery effort. Do not compare cloud and local models as if hardware and latency conditions were identical.

## Current evidence boundary
The author has experimented with local and cloud model families and AI-assisted coding workflows. This page does not claim a comprehensive benchmark, quantitative ranking or formal model-evaluation certification.
