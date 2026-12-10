# Contributing to Marine Data AI Resources

Thank you for contributing. This is a community project of the ESIP Marine Data Cluster, and contributions from data facilities, data users, domain experts, and agent-tool developers are welcome.

All participants must follow the [Code of Conduct](CODE_OF_CONDUCT.md).

## Ways to contribute

You can:

- create or improve a marine data facility profile;
- test a profile using a real data-discovery or access question;
- report an unclear instruction, incorrect claim, broken link, or missing facility;
- propose a reusable skill or example after its workflow has been tested; or
- contribute relevant standards, tools, and related community work.

## Contributing a facility profile

1. Copy [the facility page template](templates/data-facility-profile-template.md) to `data-facilities/<short-name>.md`.
2. Complete all required **Core** sections.
3. Keep only the interchangeable access modules and optional sections that apply.
4. Cite authoritative sources, preferably official facility documentation, for factual claims and access instructions.
5. Clearly distinguish supported services from experimental, internal, unadvertised, deprecated, or community-developed resources.
6. Identify who prepared the profile, whether a facility representative reviewed it, and when its links and instructions were last checked.
7. Remove template comments, placeholders, and empty sections.
8. Add or update its record in `data-facilities/catalog.json`, including `profile_path` and profile status. Regenerate the README tables as described below.

A profile does not need to describe an API, MCP server, skill, or every possible access method. It should accurately document what the facility can sustainably support.

## Editing catalog records

Edit `data-facilities/catalog.json`; it is the source for both the README tables and the searchable website. The tables between `<!-- catalog:...:start -->` and `<!-- catalog:...:end -->` comments are generated. Edit the surrounding README prose normally.

Each resource has these fields:

| Field | Meaning |
|---|---|
| `id` | Unique, stable lowercase identifier with hyphens, such as `cchdo`. Keep it when a name or URL changes. |
| `kind` | `facility` or `discovery`; this selects the README table and website category. |
| `name` | Display name. |
| `links` | One or more objects with a `label` and official HTTP(S) `url`. |
| `description` | Brief plain-text description of scope and role. |
| `profile_status` | `needed`, `scope-needed`, `pilot-completed`, `draft`, `community-contributed`, `facility-reviewed`, or `cluster-tested`. Describes documentation progress, not data quality or operational availability. |
| `status_note` | Plain-text clarification; use an empty string when none is needed. |
| `profile_path` | Path from the repository root to an existing Markdown profile, or `null`. |

Minimal example:

```json
{
  "id": "example-facility",
  "kind": "facility",
  "name": "Example Marine Data Facility",
  "links": [{"label": "Official website", "url": "https://example.org/"}],
  "description": "A short description of the facility and its holdings.",
  "profile_status": "needed",
  "status_note": "",
  "profile_path": null
}
```

From the repository root, run:

```bash
python3 scripts/catalog.py
python3 scripts/catalog.py --check
python3 -m unittest discover -s tests
```

Python 3.9 or later is sufficient; no Python packages need to be installed. Commit the JSON and the regenerated `data-facilities/README.md` together. Preserve uncertainty in descriptions and notes; a catalog entry does not require a completed profile.

### What GitHub Actions does

The `Catalog tables` workflow validates records and checks the generated tables on relevant pushes and pull requests. If you regenerate locally, no automatic update is needed.

If a push to a non-automation branch changes the catalog but leaves stale tables:

1. A separate update job reads the JSON and regenerates only the marked README tables.
2. It creates or updates a branch named `automation/catalog-tables-<source-branch>`.
3. It opens a pull request **back into the source branch** containing only the generated README change. For example, a JSON edit on `structured-catalog` produces a table-update PR targeting `structured-catalog`, not `main`.
4. A maintainer reviews and merges that PR. Generated changes are not automatically merged.

Once the workflow exists on the repository's default branch, it can also be run manually from Actions using **Run workflow**, selecting the branch to update. Until then, pushes to this development branch exercise it automatically. Validation errors, such as duplicate IDs or nonexistent profile paths, must be corrected in the JSON before tables can be generated. Direct changes inside generated tables are overwritten on regeneration.

For automatic PR creation, the repository must permit GitHub Actions to create pull requests under **Settings → Actions → General → Workflow permissions**. The update job requests `contents: write` and `pull-requests: write`; no personal access token is required. If ESIP policy disables this setting, the local generation commands still work. Do not enable broader organization permissions solely for this workflow.

PRs created with GitHub's built-in token may not start other workflows automatically. If branch rules require a check on that PR, a maintainer may need to run the check manually on its branch or push a reviewed commit to it.

## Searchable website

The website uses the same JSON and links to the existing Markdown profiles. See [site/README.md](site/README.md) for preview, build, and publication instructions. A branch preview does not publish a production site.

## Review expectations

Contributors and reviewers should check that:

- the profile does not overstate the facility's scope or authority;
- identifiers and relationships are described without hiding ambiguity;
- preferred access paths and safe failure behavior are clear;
- provenance, versions, citation, and known limitations are addressed;
- links and examples work as described; and
- the recorded review status is accurate.

Facility review is encouraged but is not required for an initial community-contributed draft. The profile must not imply facility endorsement until a named representative has reviewed it.

## Proposing a change

Fork the repository, create a focused branch, make the change, and submit a pull request. Keep each pull request limited to one coherent profile or project change whenever practical. Use the pull-request description to identify sources, testing performed, unresolved questions, and requested reviewers.

For help with pull requests, see [GitHub's pull-request documentation](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/proposing-changes-to-your-work-with-pull-requests/creating-a-pull-request-from-a-fork).
