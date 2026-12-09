# PC Guardian — Windows system-monitoring utility

**Status:** Personal Python prototype; reliability refinement ongoing. The complete local source tree is not yet included in this repository.

## Purpose
A Windows utility intended to make memory pressure and resource-heavy applications easier to understand, with clear alerts and user-controlled cleanup decisions.

## Work undertaken
- Python application with daemon/interval execution mode.
- Memory-pressure monitoring and configurable threshold behaviour.
- Popup notification and audible warning concepts (including a three-beep alert).
- Identification/listing of high-resource applications for user review.
- Optional user-controlled application closing rather than silent termination.
- Automated tests developed during iterative implementation.

## Known development note
A previous local test checkpoint reported 73 tests with two failures involving the OverheadTracker / engine path. This is a historical checkpoint, not a current green test result. The suite must be rerun from the project root and the outstanding failures resolved before describing the build as passing.

## Safety priorities
Never terminate Windows services or essential system processes automatically. Explain why a process is considered optional, request confirmation for consequential actions and provide report-only behaviour and recovery guidance.

## Next verification
- [ ] Migrate and review the actual source code and test suite.
- [ ] Reproduce and fix the two historical failures; record fresh test output.
- [ ] Validate monitoring accuracy under varied memory pressure.
- [ ] Verify safe process identification and close behaviour on a clean Windows system.
- [ ] Document permissions, recovery behaviour and limitations.

This is not a certified system optimizer and does not guarantee a particular performance or battery-life improvement.
