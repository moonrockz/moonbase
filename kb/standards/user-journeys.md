---
type: Guide
title: Follow a user journey through delivery
description: Connect one user goal to design decisions, requirements, examples and test results.
---

# Follow a user journey through delivery

**Draft for trial.** Start with a person, a goal and an outcome they can
recognize. Pick one path you can demonstrate from beginning to end. Give it
a short name and link back to it wherever the work crosses a document or
repository boundary. A paragraph can be enough.

## From a GitHub issue to verified delivery

A maintainer wants to know whether a reported problem was fixed. They paste
an issue URL into Mission Control, inspect the report and choose to track it.
They can stop there. In this example they also turn it into product intent.
An engineer refines the intent, creates an OpenSpec change once it is ready
and delivers the fix. The maintainer returns to the original work item and
finds the verification result.

This is a proposed journey. Try it in a
[Mermaid journey editor](https://mermaid.live/) by copying the block below.
The [scores from 1 to 5](https://mermaid.js.org/syntax/userJourney.html)
illustrate how each step might feel. They are hypothetical.

```mermaid
journey
    title From a GitHub issue to verified delivery
    section Intake
      Inspect the issue: 4: Maintainer
      Track the issue: 5: Maintainer
      Draft product intent: 3: Maintainer
    section Delivery
      Refine the intent: 3: Maintainer, Engineer
      Create an OpenSpec change: 4: Engineer
      Deliver the fix: 4: Engineer
    section Verification
      Check the result from the original work item: 5: Maintainer
```

## Follow one step across the change

Consider **Track the issue**. The maintainer loses the connection just after
saving. What happens when they try again?

| Artifact | What the author adds |
| --- | --- |
| Proposal | Explain why the maintainer needs one place to follow a fix, even after a retry. Link the journey and name the steps in scope. |
| Design | Walk through the lost reply. Show how the workspace and stable issue identity let the server find the saved item on retry. |
| Specification | State the rule and give an example that would expose a duplicate. |
| Tasks | Deliver tracking through the UI and CLI. Exercise a lost reply, retry, then inspect the saved work and its source link. |
| Review | Demonstrate the retry and link the test result for the revision under review. |

## Describe behavior before binding it

Give the step a stable key such as `issue-delivery.track`. A diagram label
can then change without breaking its links. The keys and tags here illustrate
a convention to try.

**EARS requirement R1**

> When a maintainer tracks an issue already tracked in the same workspace, the system SHALL return the existing work item and leave the number of work items tracking that issue unchanged.

**Gherkin example**

```gherkin
Feature: Track a GitHub issue

  @issue-delivery.track @R1
  Scenario: Retry after the first reply is lost
    Given I tracked issue 42 from "example/calendar" in this workspace
    And the reply was lost after the work item was saved
    When I track the same issue again
    Then I receive the original work item
    And exactly one work item tracks that issue in this workspace
```

At design time a reviewer can challenge the example. Try changing the
repository while keeping issue 42. Which item should the maintainer see?

Later, bind the Gherkin steps to code with Cucumber Expressions and
[MoonSpec](https://github.com/moonrockz/moonspec). R1 can also link directly
to a property test that repeats the operation and checks both the returned
identity and the number of matching work items.
Keep the requirement, its examples and their checks independently addressable.
A team can see which behaviors are described, which have bindings and which
have passed on the current revision. An unbound example remains unverified.

## Try the same journey in two projects

For [diagrams.mbt](https://github.com/moonrockz/diagrams.mbt), try the
Mermaid block above as a first acceptance case. Read it into a typed journey,
render it as SVG and write it back to Mermaid. Read the result again and
check that the title, section order, tasks, scores and actors survive.
Keep links to requirements and tests separate so ordinary Mermaid tools
can read the diagram.

For Mission Control, map steps to stages in a
[Mission Control workflow](https://github.com/moonrockz/mission-control/blob/main/docs/guides/workflow-packs.md).
Several steps can occur during intake. One step can span several stages.
Show the path a person follows alongside the state and BPMN views. Keep
branch conditions, approval gates and retry rules explicit in the workflow.
If a team later drafts a workflow from a journey, flag those decisions for
review. A satisfaction score cannot decide whether work is ready.
