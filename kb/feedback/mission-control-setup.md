---
type: Report
title: Mission Control setup findings
description: Reproduce setup problems and verify improvements.
---

# Mission Control setup findings

We set up Moonbase on Windows with Mission Control 0.16.0 and a build of
[revision e799016](https://github.com/moonrockz/mission-control/commit/e799016a03e6f99d4c5674787a0bcada215e45e5).
All three findings below were resolved on Mission Control's `main` branch in
[campaign #222](https://github.com/moonrockz/mission-control/issues/222) and
[PR #224](https://github.com/moonrockz/mission-control/pull/224)
([revision d1d7870](https://github.com/moonrockz/mission-control/commit/d1d7870e6bbbd950a890ba88f8ad6854825cf5a9));
the workarounds still apply to the released 0.16.0 CLI.
Use a disposable Git repository and a fresh instance for these checks.

## 1. A new product fails its first strict check

Resolved in [Mission Control #219](https://github.com/moonrockz/mission-control/issues/219)
via [PR #224](https://github.com/moonrockz/mission-control/pull/224).

Run the following in an empty repository with 0.16.0.

```sh
mission-control project add . --instance example
mission-control product create . --instance example --kind product --title Moonbase --bundle kb --path /products/moonbase/product.md --description "Public knowledge and reusable resources for Moonrockz." --charter "Help contributors share resources."
mission-control kb validate kb --use product --strict
```

The product exists and appears in the catalog. The new index contains a
heading but no entry for the product. Validation reports
`concept-not-indexed` and exits with code 1. We saw the same warning after
creating a product from the development build.

**Workaround.** Add a list item to the root index, as in the Moonbase bundle.

```md
- [Moonbase](products/moonbase/product.md) - Public knowledge and reusable resources for Moonrockz.
```

**Acceptance check.** Product creation adds one matching index entry, preserves
existing prose and entries, and passes strict validation. Retrying creation
must never duplicate the entry.

## 2. A working Markdown link can still leave a page unindexed

Resolved in [Mission Control #220](https://github.com/moonrockz/mission-control/issues/220)
via [PR #224](https://github.com/moonrockz/mission-control/pull/224).

Replace that list item with a plain paragraph linking to the same page.
Run the strict check again (`mission-control kb validate kb --strict` in
Moonbase, which already enables the product profile in `mission-control.toml`).
The link resolves, but the warning says no index links to the page. Only a
bullet starting with the link counts as an entry.

**Acceptance check.** When the index contains a prose link, the diagnostic
explains the required list format and suggests a copyable entry with the
correct relative path. Applying it clears the warning.

## 3. Getting started depends on the installed version

Resolved in [Mission Control #221](https://github.com/moonrockz/mission-control/issues/221)
via [PR #224](https://github.com/moonrockz/mission-control/pull/224).

In 0.16.0, `mission-control setup --help` reports an unknown command.
The development build offers guided setup, detects the existing product and
can save a local link without creating a second product.

**Acceptance check.** The setup guide identifies which builds support each
command and gives the released alternative, `mission-control project add .`.
A contributor following the released instructions should be able to see the
existing product without creating any files.

Keep future observations small enough to reproduce from a fresh checkout.
Follow the [public content policy](../policies/public-content.md) when
including command output.
