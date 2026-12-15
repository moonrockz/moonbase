---
type: Guide
title: Scala port roadmap
description: Coordinate Moon-Lander tooling and the Mission Control Scala port for enterprise use.
---

# Scala port roadmap

Some enterprises cannot install a MoonBit toolchain or deploy software built
with it. The first delivery goal is to let those teams automate a repository,
use the Mission Control CLI and run a headless server on an approved JVM.
The long-term goal is full functional parity with
[Mission Control](https://github.com/moonrockz/mission-control), including
the web and desktop applications.

This is a delivery plan. Each port will track implementation and evidence
against a pinned upstream revision in its own repository.

## Start two workstreams

**Moon-Lander Scala, J0.1.** Make Scala CLI the default for repository
scripts. This work can start independently of the Mission Control port.

- Pin Scala CLI in mise. Move the CI selection, reuse and aggregation logic
  and its regression fixtures from JavaScript to Scala scripts. Preserve
  task names, workflow outputs, failure behavior and platform coverage.
- Replace the local Bash and MoonBit comparison harness with a Scala script
  that checks the Scala results against pinned upstream evidence. Arrange
  for the upstream project to run MoonSpec against the same portable cases
  before retiring the existing comparison. Keep Cucumber-Scala running
  locally. Include every required case at migration time.
- Exercise a clean checkout without the MoonBit toolchain, including hooks,
  the full check, the conformance comparison and release preparation.
  Retain Node.js for Scala.js, OpenSpec and Docusaurus where needed.

**Mission Control Scala, foundation.** Establish `moonrockz/mission-control-scala`
with Scala 3, sbt 2, Kyo for effects and tests, Scala CLI scripts and
Cucumber-Scala for portable journeys. Inventory the upstream capabilities,
including deferred ones. Use Moon-Lander Scala for configuration, hosting
and lifecycle as those contracts become available. Feed gaps back into the
framework through runnable examples.

Both projects can use the released Mission Control binaries during the
transition. Bootstrap the Scala tools with the JDK and Scala build tools
so they can eventually build and verify themselves. A deployment that
excludes MoonBit-built executables needs a separate clean run with those
binaries absent as well.

## Prefer virtual time in both Scala ports

Use Kyo's clock controls by default for tests of deadlines, retries,
backoff, expiry and scheduled work. Keep time reads and timer scheduling
under the same test clock. Fixed sleeps slow CI and make results depend
on runner load. Use explicit signals to coordinate concurrent work.

For example, to test a retry after one second, wait for the retry timer
to be registered. Advance virtual time by 999 ms and check that the
attempt count is still one. Advance the final millisecond, let the
scheduled work run and check that the count is two.

Keep real-time measurements for benchmarks and integration checks that
depend on an external clock. A bounded real-time timeout can stop a hung
test. Use the observed behavior to decide whether the timing rule passed.

Apply this guidance even when MoonBit lacks equivalent clock controls.
Follow the [timing case guidance](../standards/conformance-cases.md#timing-cases)
to record coverage independently for each implementation.

## Deliver Mission Control in user journeys

The first three journeys have equal priority. Start with a small repository
fixture that the tools, CLI and server can all use. Keep the server usable
without the desktop application or a bundled web UI.

| Priority | Journey | Evidence for the first delivery |
| --- | --- | --- |
| P1 | Validate a repository with `mission-control-tools` | Check OpenSpec and factory bundles, port status and a changed lock. Compare diagnostics, output and exit codes with the pinned implementation. |
| P1 | Manage a project from `mission-control` | Register a project, list it, validate its knowledge bundle and report an invalid document. Verify persisted state across invocations. |
| P1 | Run the server on an enterprise JVM | Start headlessly, connect the CLI, exercise allowed and denied project operations, handle concurrent requests, stop and restart with state intact. |
| P2 | Run agents concurrently | Use Kyo to bound parallel work, cancel a job and release its resources while unrelated jobs finish. Test failure and shutdown under load. |
| P2 | Run extensions in approved languages | Exercise the same contract and failure cases on each enabled runtime. |
| P3 | Complete remaining parity | Cover web and desktop journeys and close outstanding gaps in all earlier capabilities against the upstream inventory. |

## Keep extension runtimes optional

Ship a standard JVM distribution for the CLI, tooling and server. Offer a
polyglot distribution with individually selectable runtimes. Explore GraalVM
Native Image for standalone CLI and tooling releases after verifying the
same command contracts on each target.

Begin with the existing extension fixtures and the Scala and TypeScript guest
kits. Define one host contract for invocation, permissions, limits,
cancellation and diagnostics. Verify the imports and calling convention
required by existing Extism guests before claiming Wasm compatibility.

- Start with GraalWasm for Wasm, GraalJS for JavaScript and TypeScript
  compiled to JavaScript, and GraalPy for Python.
- Later, evaluate Endive as an alternative JVM Wasm runtime. Run the same
  guest modules and contract cases on both engines, then compare startup,
  throughput and resource use. Existing Rego tests are a starting point
  for investigation. Extension compatibility needs its own evidence.

## Switch consumers one command at a time

Use the [shared conformance process](../standards/conformance-cases.md).
Pin the kit and record each implementation revision, target, required IDs
and observed results. Missing or stale evidence leaves parity unverified.
An upstream run can happen separately so a restricted environment can
verify a cached report without executing upstream code.

For example, run `mission-control-tools port status` from a Moon-Lander
Scala checkout. Capture the capability counts and expect exit code 0. In a
disposable copy, withhold `openspec/specs/time-limits/spec.md` and repeat.
Require the Scala command to name the missing path and exit with code 1.
Compare both runs with the pinned reference before switching the mise task.
Repeat for each command used by hooks, CI and release automation.

The final enterprise check starts with a clean environment containing
neither the MoonBit toolchain nor MoonBit-built factory binaries. Verify
both repositories' required workflows and the deployed server journeys
without downloading or invoking either dependency.
