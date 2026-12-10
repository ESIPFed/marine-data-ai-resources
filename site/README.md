# Searchable catalog website

This static website reads the same `data-facilities/catalog.json` used to generate the README tables. It provides text search, resource-type and profile-status filters, alphabetical results, table and card views, and links to official websites and existing Markdown profiles. All search happens in the visitor's browser. There is no application server, external JavaScript library, or submission form.

## Preview locally

From the repository root:

```bash
python3 scripts/catalog.py
python3 scripts/build_site.py
python3 -m http.server 8765 --bind 127.0.0.1 --directory _site
```

Open [the local preview](http://127.0.0.1:8765/). Stop the server with Ctrl+C when finished. Python 3.9 or later is sufficient; no package installation is required. The generated `_site/` folder is ignored by Git. Rebuild and reload after changing catalog or site files; opening `site/index.html` directly as a local file will not load the catalog.

The build copies the canonical JSON and any existing profile Markdown files into `_site/`. **Read profile** links open the profile on GitHub at the build's branch or commit, so branch previews can reference profiles before they are merged. The copied Markdown files are also available directly under their repository-relative paths for agents or downloads. They are not rendered as separate HTML pages in this first version.

Text search requires every search word to match somewhere in the name, description, links, stable ID, or status text. Filters can be combined. Search terms and view selections are reflected in the URL so a result view can be bookmarked. No user queries are sent to an external search service.

## GitHub Actions and publication

`.github/workflows/pages.yml` separates building from publishing:

- A relevant push to `structured-catalog` builds an artifact for review. It does **not** deploy a website.
- A pull request builds an artifact for review. It does **not** deploy a website.
- After this work is merged into `main`, relevant pushes build and deploy the site. Manual workflow runs on `main` can also deploy; manual runs on other branches build only.

Download the `github-pages` artifact from a successful **Build catalog site** workflow to inspect the generated files. Artifacts are build outputs, not hosted preview URLs; to view one, extract it and serve the extracted files with a local HTTP server.

Before the first production deployment, a repository maintainer must select **Settings → Pages → Build and deployment → Source → GitHub Actions**. Check that repository/organization policy permits the actions used by the workflow. This setup is separate from preparing and reviewing the branch. The deployment job uses GitHub's built-in token with `pages: write` and `id-token: write`; it does not require a personal token or hosting account.

The expected project-site address is `https://esipfed.github.io/marine-data-ai-resources/`. No changes to ESIP's organization homepage or DNS are needed. The website will be public unless ESIP explicitly configures a supported restricted-access arrangement; repository visibility alone is not a website access control.

See [GitHub's publishing instructions](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site) and [custom workflow documentation](https://docs.github.com/en/pages/getting-started-with-github-pages/using-custom-workflows-with-github-pages).

## Maintaining the website

- Edit catalog entries in `data-facilities/catalog.json`, not in the HTML or generated README tables.
- Edit interface structure in `site/index.html`, styling in `site/styles.css`, and browser behavior in `site/catalog.js`.
- Validate records and generated tables with `python3 scripts/catalog.py --check`.
- Run the Python tests with `python3 -m unittest discover -s tests`.
- After rebuilding, check search, combined filters, profile links, empty results, both views, keyboard access, and a narrow viewport.
- Keep profile review status distinct from service availability, data quality, and endorsement.

The interface follows the static catalog pattern used by the ESIP Disasters Cluster's [Trusted Data Now](https://github.com/ESIPFed/disasters-trusted-data-now) project. This implementation is original to the Marine Data Cluster repository. Submission forms and ingestion workflows are future work.
