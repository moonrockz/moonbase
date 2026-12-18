---
type: Guide
title: Show UI changes in pull requests
description: Require screenshots for visible changes and configure the software factory check.
---

# Show UI changes in pull requests

A reader should be able to see what changed without building the branch.
For each new or changed view, embed a screenshot of the result in the
pull request description. Explain what the user can now see or do. When
a control moves or a layout changes, show **Before** and **After** at the
same size. For a removal, show where the user goes instead.

## Write the description

Capture the current build with fictional data. Check the entire image for
names, addresses, access links and secrets before uploading it. Follow the
[public content policy](../policies/public-content.md). Use a PR attachment
or a stable image URL that readers can open. Replace the example URL below.

```markdown
## Screenshots

The account menu now lets you sign out of this browser while other sessions stay open.

![Sign out at the bottom of the account menu](https://example.org/account-menu.png)
```

See the [account menu and sign-out comparison](https://github.com/moonrockz/mission-control/pull/289)
for an example with several views. A reviewer checks that the pictures load,
match the current UI and cover each visible change. Refresh them after a
visual revision. Updating a guide alone leaves PR readers without that context.

## Adopt the check

The [Moonbase template](https://github.com/moonrockz/moonbase/tree/main/templates/ui-screenshots)
pairs a Mission Control rule pack (`rule.yaml`) with a read-only GitHub
check (`check.py`). Each project chooses whether to enable it.
A project that uses the Mission Control factory can put the author and
reviewer instructions above in its `.agents/factory/local.md`.

1. Copy the template directory to `.github/ui-screenshots/` in the consuming
   repository. Set the paths in `workflow.yaml`
   to match that repository. Land the directory first. The workflow reads
   the check and policy from the PR's base commit.
2. Move the configured workflow to `.github/workflows/ui-screenshots.yaml`.
   It runs when a PR opens, its description or labels change, or new commits
   arrive. It never runs the contributor's code or downloads images.
3. Try a UI pull request without a screenshot. Expect `ui-pr-screenshots`
   to fail. Add the section above with a real picture and expect a pass.
   Make **UI screenshots** a required status check in the repository's
   merge rules to block merges on failure.

| Setting | Effect |
| --- | --- |
| `--ui-path 'apps/web/*'` | Match a repository-relative path, including nested files. Repeat for more paths. Both sides of a rename count. |
| `--exclude '*_test.mbt'` | Ignore a matching path. Repeat for nonvisual files such as tests. Patterns are case-sensitive and `*` includes slashes. |
| `--label ui-change` | Also require screenshots on PRs with this label, even outside the selected paths. Use it for a shared component or a change driven by data. |
| `minimum := 1` in the rule | Require this many distinct image sources. If raising it, update the passing fixture to match. |
| `severity: error` in the rule | Fail on missing evidence. Set to `warn` for an advisory trial. |

The check counts rendered images with an HTTPS source and nonblank alt text
under **Screenshots** or **Screens**, through the next level-one or level-two
heading. Markdown and HTML images work, including those in tables. A plain
link, comment, code sample or image elsewhere in the description cannot
satisfy the rule. Paths approximate UI impact, so review the scope when
the project layout changes.

## Try it locally

From Moonbase with Python 3, mise and an authenticated GitHub CLI, run
the check on a public PR with a before-and-after comparison.

```sh
GH_REPO=moonrockz/mission-control mise exec -- \
  python3 templates/ui-screenshots/check.py 289 --ui-path 'apps/web/*'
```

The adapter reads all pages of changed files and the rendered PR description.
It sends only a boolean `ui_change` and an integer `screenshot_count` to
Mission Control in a temporary `Pull request` document. Other pipelines can
supply the same fields using the examples in `fixtures/prs/`.
The rule also runs offline with `mise run check`. Its fixture expects a
finding only for the UI change without a screenshot.
