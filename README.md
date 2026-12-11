# AI Education

An open-source, vertically aligned TK–12 curriculum guide for teaching artificial intelligence. It is planned backward from a grade 12 graduate profile and built in phases, starting with a CTE Digital Technology pathway.

- **Website:** the guide is published as a website built from the markdown in this repo.
- **Specification:** [SPEC.md](SPEC.md) explains the goals, scope and decisions.
- **Collaboration rules:** [CLAUDE.md](CLAUDE.md).

## Build the website

```sh
cd site
npm install
node build.mjs     # writes the site to site/dist/
```

Pages are listed in `site/nav.json`. Each entry points to a markdown file anywhere in the repo.

The site also publishes four course repositories (`k0b41t/apcsp-course-repo`, `k0b41t/apnet-course-repo`, `k0b41t/apsec-course-repo`, `k0b41t/math1-course-repo`). Clone them next to this repo (`../<repo>`) before building, or their pages are left out.

## License

MIT — see [LICENSE](LICENSE).

<!-- Deploy check: repo moved to parallax-labs-hq on 2026-12-11. -->
