# Moonbase

Moonbase is the public home for knowledge and resources shared across
[Moonrockz](https://github.com/moonrockz). Start at the [knowledge index](kb/index.md)
or [find the repository for your change](kb/catalog/repositories.md).

| I want to… | Start here |
| --- | --- |
| Understand Moonbase's purpose | [Product charter](kb/products/moonbase/product.md) |
| Contribute a guide or template | [Sharing workflow](kb/standards/shared-resources.md) and [public content policy](kb/policies/public-content.md) |
| Require screenshots for UI changes | [Setup guide](kb/standards/ui-screenshots.md) and [rule template](templates/ui-screenshots/) |
| Look up a shared term | [Organization dictionary](.mission-control/dictionary/moonrockz.ttl) |
| Understand why the website is separate | [Publishing decision](kb/decisions/0001-separate-publishing.md) |
| Improve Mission Control | [Setup findings](kb/feedback/mission-control-setup.md) and [report template](templates/setup-finding.md) |

## Check a checkout

With Python 3 and [mise](https://mise.jdx.dev/) installed, review the [tool configuration](.config/mise/config.toml)
and run these commands from the repository root.

```sh
mise trust
mise install
mise run check
```

This runs Mission Control 0.16.0 against the knowledge bundle, including its
product profile, checks dictionary formatting and terminology, and tests the
screenshot rule and its GitHub adapter offline. No server is needed.

To add a page, give it a type, title and
description, then add a bullet starting with its link in [the index](kb/index.md).
Match the description in both places.

## Open Moonbase in Mission Control

Register this checkout once with the released CLI. The dedicated instance
keeps the project list separate from other work.

```sh
mise exec -- mission-control project add . --instance moonbase --title Moonbase
mise exec -- mission-control product list . --instance moonbase
```

The list should include the existing Moonbase product. Its charter is already
in Git. Keep local preferences, memberships and account details on your machine.

### Try guided setup on a development build

Use a Mission Control build that includes `setup` and `workflow validate`
(verified at [e799016](https://github.com/moonrockz/mission-control/commit/e799016a03e6f99d4c5674787a0bcada215e45e5)).
Invoke that binary directly if mise selects the pinned release.

```sh
mission-control setup . --instance moonbase-preview
mission-control setup . --status --instance moonbase-preview
mission-control workflow validate . --instance moonbase-preview
mission-control workflow effective . --instance moonbase-preview
```

Choose **Product catalog**, select the existing **Moonbase** entry, leave the
optional component blank and confirm the link. The effective workflow should
be [Share a resource](.mission-control/workflows/shared-resource.yaml). Its
tests cover a missing review, a stale check and a reviewed pull request.
These are workflow expectations. They do not configure GitHub branch protection.

If a step surprises you, use the [report template](templates/setup-finding.md)
to capture a minimal example, the workaround and a way to verify the fix.
Check for an [existing finding](kb/feedback/mission-control-setup.md) first.
