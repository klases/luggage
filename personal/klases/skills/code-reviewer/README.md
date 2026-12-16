# Code reviewer

A second reviewer for PRs and local changes. It checks whether the change does what its task or spec asks, what it breaks elsewhere, whether the tests would catch a mistake, and where the code could be easier to read or test. When the change touches TypeScript, a separate TypeScript pass also looks for type-system escapes, anti-patterns, hidden side effects and logic that would be easier to test as a pure function.

It is read-only: it reports findings and never fixes, commits, comments on GitHub or merges.

## Get started

### 1. Requirements

- [Claude Code](https://docs.claude.com/en/docs/claude-code)
- `git`, `jq`, and the GitHub CLI `gh`, logged in with `gh auth login` to an account that can read the repos you review

### 2. Install the plugin

The skill ships in the `klases` plugin of the Luggage marketplace. In a terminal:

```sh
claude plugin marketplace add klases/luggage
claude plugin install klases@luggage
```

Restart Claude Code. Type `/klases:code-reviewer` and it should appear in the command menu.

Third-party marketplaces don't auto-update. To get a newer version, run `claude plugin marketplace update luggage` (or turn on auto-update under `/plugin` → Marketplaces) and restart.

### 3. Create your config (once)

Open Claude Code in a checkout of a repo you review and run:

```text
/klases:code-reviewer setup
```

It asks where reports should go, which GitHub account to use, and where that repo's specs and rule files live, then shows the config it will write. Nothing is written until you say yes. Every review needs this config; without it the skill stops and offers setup.

### 4. Review something

```text
/klases:code-reviewer report 1234
```

This reviews PR #1234 of the repo you are in, writes the full report to your `report_path` and prints a summary like:

```markdown
**request-changes** · <owner>/<repo>#1234 @ a1b2c3d..9f8e7d6
Report: ~/notes/pr-reviews/your-org_your-repo_1234.md

| ID | Kind | Rating | Blocks | Finding | Suggestion |
|----|------|--------|--------|---------|------------|
| F1 | defect | high | yes | Refund skips tax line on partial cancel | Use cancelLine() in both paths |
| M1 | maint. | should | – | priceFor() mixes I/O and rules; untestable without DB | Extract pure computePrice() |

Owner questions: 1 · Not covered: integration tests
```

`report` also takes a PR URL or a `<base>..<head>` range. Reviewing the same PR again overwrites its report and marks earlier findings as fixed or still open.

To review together in the conversation instead, run the skill with a request, or with nothing and it asks:

```text
/klases:code-reviewer Review my staged changes for behaviour changes and weak tests. Read-only.
/klases:code-reviewer Review https://github.com/<owner>/<repo>/pull/1234 with me, focusing on the refund flow.
```

## Reading the result

- **Verdict:** approve, approve-with-comments or request-changes.
- **Findings (F):** defects, rated critical, high, medium or low, each with its location, the input or state that triggers it, and the evidence. Only defects can block a merge.
- **Maintainability suggestions (M):** up to five ways to make the change easier to read, test or hold in your head, rated should, consider or nit. They never block.
- **Small issues:** up to ten one-line defects and nits, such as an unchecked cast or a broken convention.
- **Owner questions:** decisions the code cannot settle, for the PR author or product owner.
- **Coverage:** what was checked, which convention rules and API producers were opened, and what could not be verified. Zero findings is a valid result, not proof the change is correct.

## What a review does

```mermaid
flowchart TD
    S[Invoke] --> K{Config found?}
    K -->|No| Y[Stop and offer setup]
    K -->|Yes| B[Pin the reviewed revisions; read the task, spec and the repo's convention docs]
    B --> E[Main pass: task, implementation and impact, tests, maintainability, conventions]
    B --> T[TypeScript pass, when the change has TypeScript logic]
    B --> G[Extra specialists on large or risky changes]
    E --> H[Reconcile into one result]
    T --> H
    G --> H
    H --> I[Report file and summary, or discussion]
```

Reviews stay close to the change: the changed lines and the code right around them. Problems in older code the change does not touch are out of scope.

## Config

The config is one local file, `~/.config/klases/code-reviewer.json`, outside any repository. `setup` writes it for you; this section is for when you want to change it.

```json
{
  "global": {
    "report_path": "~/notes/pr-reviews/{owner}_{repo}_{id}.md",
    "execution": "source-only",
    "gh_account": "your-github-login",
    "default_focus": ["correctness", "tests", "maintainability"]
  },
  "repos": {
    "your-org/your-repo": {
      "spec_roots": ["~/code/your-specs-repo/openspec/changes"],
      "policy": ["~/notes/rules/your-repo.md"],
      "execution": "unit"
    }
  }
}
```

- **`global`** is required and applies to every repo.
- **`repos`** entries are optional, keyed by `owner/name` from the checkout's `origin` remote, and override `global` field by field. Use one for a repo with its own specs, rule files, GitHub account or report location.
- **`report_path`** must contain `{id}` (the PR number, or `range-<base7>-<head7>`); `{owner}` and `{repo}` are optional.
- **`spec_roots`** are folders where the task's spec lives (for example OpenSpec changes). **`policy`** files are extra review rules of your own. The repo's committed `CLAUDE.md`, `AGENTS.md` and `.claude/skills/` conventions are read automatically.
- **`execution`** caps what target code a review may run: `source-only`, `unit` or `unit+integration`. It never grants more than your Claude Code session already allows.

All fields: [config reference](references/config.md) and [config.example.json](config.example.json). You can also edit the file by hand and run `scripts/setup.sh check` to validate it.

## Other hosts (Codex, pi, Hermes)

Without the Claude Code plugin, point the agent at the skill file in a Luggage clone:

```text
Read <luggage-clone>/personal/klases/skills/code-reviewer/SKILL.md and follow it, loading its references as needed.
Review my staged changes for regressions and test gaps. Read-only; report here.
```

Create the config first by running `<luggage-clone>/personal/klases/skills/code-reviewer/scripts/setup.sh` in a terminal. Activation and tool limits per host: [hosts](references/hosts.md).

## Troubleshooting

- **`/klases:code-reviewer` is not in the menu:** check `/plugin` that `klases@luggage` is installed and enabled, run `claude plugin marketplace update luggage`, and restart Claude Code.
- **"Setup required":** run `/klases:code-reviewer setup` in a checkout of the repo.
- **The PR cannot be found or pinned:** check that `gh` is logged in to an account with access (`gh api user`), or set `gh_account` for that repo in the config.

## Further reading

- [SKILL.md](SKILL.md): the coordinating instructions.
- [Investigation](references/investigation.md): the task, implementation, verification, maintainability and conventions steps.
- [TypeScript](references/typescript.md): the TypeScript checklist.
- [Review contract](references/review-contract.md): evidence, severity, priorities, the blocks-merge flag.
- [Report mode](references/report.md) and [workflows](references/workflows.md): the report file and the other ways to run a review.
- [Sources](references/sources.md) and [NOTICE.md](NOTICE.md): inspiration and adapted material.
- [Evaluation recorder](evaluation/README.md): developer tooling, not needed for normal use.
