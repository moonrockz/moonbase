---
type: Decision
title: Keep shared resources separate from the organization website
status: stable
description: Keep the organization website independent from Moonbase.
---

# Keep shared resources separate from the organization website

A project should be able to link to a shared guide or select a workflow
without depending on a website build.

Moonbase holds the public source material. The organization website has a
separate repository and publishing process. Website maintainers can link to
a guide here or publish selected content from a specific revision.

A change here does not deploy a website. When the site copies material, its
maintainers must decide when to refresh it. The [public content policy](../policies/public-content.md)
applies even to files that never appear on the site.
