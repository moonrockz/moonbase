---
type: Guide
title: Share conformance cases
description: Decide where portable examples belong and how to compare implementations.
---

# Share conformance cases

**Draft for trial.** Two implementations can agree on a result for the
wrong reason. Start with the public contract, give each example a stable
identity and check the same examples against both public APIs.

## Decide what to share

| Material | Proposed home |
| --- | --- |
| Conventions, templates and a catalog linking to kits | Moonbase |
| Behavior rules, portable Gherkin, fixtures and required case IDs | The project that owns the contract |
| Step definitions, adapter setup, property tests and performance checks | Each implementation |
| Checks for missing cases, mismatched revisions and incomplete reports | Mission Control |

Keep changes to a product rule and its examples reviewable together. A
port can pilot new examples locally and propose them to the contract
owner once both implementations run them. Consumers should pin the
accepted kit by commit or release with a digest. They can cache that
revision for offline runs. Avoid independently editable copies.

Consider hosting a kit in Moonbase when multiple projects jointly govern
the behavior, no single project owns it and the cases are safe to publish.
Give the kit named reviewers and a release history. If it needs independent
releases or large fixtures, consider a dedicated repository. Follow the
[sharing workflow](shared-resources.md) before publishing.

## Try a rule and an example

Use an EARS sentence when a rule applies beyond a few examples. For an
existing protocol or OpenSpec requirement, link to the relevant clause
and version. A standalone regression example can start in Gherkin.

For example, the [Moon-Lander time limit contract](https://github.com/moonrockz/moon-lander/blob/1b9e87dd62a36c3e6bf9245c921b497106ef0ee7/openspec/specs/time-limits/spec.md)
requires an unknown unit error to retain the input and the offending unit.
Try these inputs with a public parser.

| Input | Expected observation |
| --- | --- |
| `10 seconds` | The limit is 10000 milliseconds. |
| `10 Seconds` | The error preserves `10 Seconds` and the unit `Seconds`. |

A parser that lowercases text before matching can pass the first example
and fail the second. A check that accepts any error would also miss a
parser that drops the original spelling.

## Timing cases

Describe the triggering event, elapsed time and observable result in the
shared case. Leave clock control to each binding. For example, a case can
require a pending operation to remain active just before its deadline and
time out at the deadline. A Scala binding should prefer Kyo virtual time.

If a MoonBit binding cannot yet exercise that boundary reliably, run the
Scala case now and record the MoonBit coverage gap. Keep the original
expectation and any required case ID. Claim parity for that case only
after both implementations demonstrate the behavior.

## Author and audit a kit

1. **Author.** Identify the journey step and the rule. Give each Gherkin
   scenario a separate case ID. Scope requirement tags such as `@R5` to a
   capability. Include valid inputs, near misses and boundaries. Keep
   language-specific conversions in local tests. For large wire fixtures,
   reference versioned data by ID.
2. **Bind.** Run the same feature with a native runner in each language.
   For example, use Cucumber-Scala under Kyo on the JVM and MoonSpec on
   MoonBit. Have each binding observe the public result. A drafted scenario
   with no binding is unverified.
3. **Audit.** Compare executed IDs to the required list for the selected
   capability profile. Record the kit revision, implementation revision,
   target, case IDs, outcomes and evidence. Flag missing, duplicated,
   skipped, undefined or failed required cases. Report optional exclusions
   separately with their reasons. Compare results only for the same kit.
4. **Challenge.** Change an expected value in a disposable copy. Both
   runners should fail the same case. Remove a required case and confirm
   the audit detects it even when every remaining scenario passes.

Passing a set of examples supports a claim about those cases. A universal
rule such as round-tripping every valid time limit also calls for property
tests. Record that evidence separately for each target.

## Proposed Mission Control assistance

A `tck-director` skill could start with two questions. Which contract and
revision are in scope? Is the contributor authoring a kit or auditing an
implementation?

- **Author or evolve** would open guidance on rules and examples first.
  Bring in fixture formats, capability profiles or language bindings only
  when the case needs them. Return the proposed cases and any rules that
  still lack examples or laws.
- **Audit adherence** would start with the pinned case list and runner
  results. Show a row for each required case and target, including missing
  evidence. Open guidance on diagnosing skipped steps or weak assertions
  when a result needs investigation. Leave execution to the project's test
  tools and link to their output.
