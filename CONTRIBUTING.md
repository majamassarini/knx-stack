<!--
SPDX-FileCopyrightText: 2026 Maja Massarini
SPDX-License-Identifier: MIT
-->

# Contributing to knx-stack

Pull requests are welcome. Thank you for helping!

## Before your first pull request: the CLA

knx-stack is published under the MIT license. The agreement lets the maintainer also distribute your contribution under other licenses.

Every contributor accepts the [Contributor License Agreement](https://github.com/majamassarini/automate-home/blob/main/CLA.md) once, for all the automate-home projects: tick the box "I agree to the Contributor License Agreement" in your first pull request's description (the template has it). A pull request isn't merged until every author of its commits has accepted.

## Making a change

- Open an issue first for anything bigger than a small fix.
- Every Python file starts with an SPDX header (see the README's License section); a new file carries the year it was created.
- Run `pre-commit run --all-files` before you push: it also checks the licence headers (`reuse lint`).
- Add tests for what you change.

## Changes to CI and tool configuration

A pull request that changes `.github/`, `.fullsend/`,
`.pre-commit-config.yaml`, `.devcontainer/`, `.claude/` or `.vscode/`
needs an extra review: its `sensitive-paths` check stays red until the
maintainer has reviewed it. Changes to `.claude/` and `.vscode/` aren't
accepted. See [how pull requests are
reviewed](https://github.com/majamassarini/automate-home/blob/main/CONTRIBUTING.md#reviewing-pull-requests).
