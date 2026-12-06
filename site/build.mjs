// Builds the AI Education website from markdown files in this repo.
// Usage: node build.mjs   (output goes to site/dist/)
//
// site/nav.json lists every page, grouped into sections for the left nav.
// Each page points at a markdown file anywhere in the repo, so the repo's
// curriculum files stay the single source of truth.

import { readFileSync, writeFileSync, mkdirSync, rmSync, copyFileSync } from "node:fs";
import { dirname, join, relative, resolve, posix } from "node:path";
import { fileURLToPath } from "node:url";
import { marked } from "marked";
import matter from "gray-matter";

const SITE = dirname(fileURLToPath(import.meta.url));
const REPO = resolve(SITE, "..");
const DIST = join(SITE, "dist");
const nav = JSON.parse(readFileSync(join(SITE, "nav.json"), "utf8"));

const esc = (s = "") =>
  String(s).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[c]);

// Give headings GitHub-style ids, so "#section" links work on the site and on GitHub.
let usedIds = new Map();
const slugify = (text) =>
  text.toLowerCase().replace(/<[^>]*>/g, "").replace(/&[a-z0-9#]+;/g, "").replace(/[^\p{L}\p{N}\s_-]/gu, "").replace(/\s/g, "-");
marked.use({
  renderer: {
    heading({ tokens, depth }) {
      const html = this.parser.parseInline(tokens);
      let id = slugify(html);
      const n = usedIds.get(id) || 0;
      usedIds.set(id, n + 1);
      if (n) id = `${id}-${n}`;
      return `<h${depth} id="${id}">${html}</h${depth}>\n`;
    },
  },
});

// Flatten the nav into an ordered page list.
const pages = [];
for (const section of nav.sections) {
  for (const p of section.pages) pages.push({ ...p, section: section.title });
}

// Map repo-relative markdown paths to page URLs, so links between .md files work.
const urlFor = (slug) => (slug === "index" ? "/" : `/${slug}/`);
const sourceToUrl = new Map(pages.map((p) => [posix.normalize(p.source), urlFor(p.slug)]));

function rewriteLinks(html, sourcePath) {
  return html.replace(/href="([^"#:]+\.md)(#[^"]*)?"/g, (m, href, hash = "") => {
    const target = posix.normalize(posix.join(posix.dirname(sourcePath), href));
    const url = sourceToUrl.get(target);
    if (url) return `href="${url}${hash}"`;
    return `href="${nav.repoUrl}/blob/main/${target}${hash}"`;
  });
}

// Front matter dates arrive as Date objects at UTC midnight; show them as "Dec 5, 2026".
function formatDate(d) {
  if (!d) return "";
  const date = d instanceof Date ? d : new Date(`${d}T00:00:00Z`);
  if (isNaN(date)) return String(d);
  return date.toLocaleDateString("en-US", { year: "numeric", month: "short", day: "numeric", timeZone: "UTC" });
}

function loadPage(p) {
  const raw = readFileSync(join(REPO, p.source), "utf8");
  const { data, content } = matter(raw);
  // The page title comes from front matter or nav.json, so drop a leading H1.
  const body = content.replace(/^\s*#\s+.*\n/, "");
  const words = body.split(/\s+/).filter(Boolean).length;
  return {
    ...p,
    title: data.title || p.title,
    subtitle: data.subtitle || p.subtitle || "",
    updated: formatDate(data.updated || p.updated),
    minutes: Math.max(1, Math.round(words / 230)),
    html: rewriteLinks((usedIds = new Map(), marked.parse(body)), p.source),
  };
}

function navHtml(current) {
  return nav.sections
    .map((s) => {
      const items = s.pages
        .map((p) => {
          const active = p.slug === current.slug;
          return `<li><a href="${urlFor(p.slug)}"${active ? ' aria-current="page"' : ""}>${esc(p.navTitle || p.title)}</a></li>`;
        })
        .join("");
      return `<div class="nav-section"><h2>${esc(s.title)}</h2><ul>${items}</ul></div>`;
    })
    .join("");
}

function pagerHtml(i) {
  const prev = pages[i - 1];
  const next = pages[i + 1];
  const link = (p, label, cls) =>
    p ? `<a class="${cls}" href="${urlFor(p.slug)}"><span>${label}</span>${esc(p.navTitle || p.title)}</a>` : "<span></span>";
  return `<nav class="pager" aria-label="Previous and next page">${link(prev, "Previous", "prev")}${link(next, "Next", "next")}</nav>`;
}

function render(page, i) {
  const meta = [page.updated && `Updated ${esc(page.updated)}`, `${page.minutes} min read`].filter(Boolean).join(" · ");
  const pageTitle = page.slug === "index" ? nav.siteTitle : `${page.title} · ${nav.siteTitle}`;
  return `<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>${esc(pageTitle)}</title>
<meta name="description" content="${esc(page.subtitle || nav.siteDescription)}">
<meta property="og:title" content="${esc(page.title)}">
<meta property="og:description" content="${esc(page.subtitle || nav.siteDescription)}">
<meta property="og:type" content="article">
<meta name="theme-color" content="#0f1020">
<link rel="icon" href="/logo.svg" type="image/svg+xml">
<link rel="icon" href="/favicon-32.png" type="image/png" sizes="32x32">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<meta property="og:image" content="https://ai-ed.omegabluecs.com/logo-512.png">
<link rel="preconnect" href="https://fonts.bunny.net">
<link rel="stylesheet" href="https://fonts.bunny.net/css?family=atkinson-hyperlegible:400,400i,700,700i|space-grotesk:500,700&display=swap">
<link rel="stylesheet" href="/styles.css">
<script src="/app.js" defer></script>
</head>
<body class="page-${esc(page.slug)}">
<a class="skip" href="#main">Skip to content</a>
<header class="topbar">
  <button class="menu" type="button" aria-expanded="false" aria-controls="sidebar">
    <span class="bars" aria-hidden="true"></span><span class="sr">Menu</span>
  </button>
  <a class="brand" href="/"><img src="/logo.svg" alt="" width="28" height="28">${esc(nav.siteTitle)}</a>
</header>
<aside id="sidebar" class="sidebar">
  <a class="brand" href="/"><img src="/logo.svg" alt="" width="36" height="36"><span>${esc(nav.siteTitle)}</span><small>${esc(nav.siteTagline)}</small></a>
  <nav aria-label="Guide">${navHtml(page)}</nav>
  <p class="side-foot"><a href="${nav.repoUrl}">Source on GitHub</a> · MIT License</p>
</aside>
<div class="scrim" hidden></div>
<main id="main">
  <article>
    <p class="kicker">${esc(page.section)}</p>
    <h1>${esc(page.title)}</h1>
    ${page.subtitle ? `<p class="subtitle">${esc(page.subtitle)}</p>` : ""}
    <p class="meta">${meta}</p>
    <div class="prose">${page.html}</div>
  </article>
  ${pagerHtml(i)}
  <footer class="page-foot">
    <a href="${nav.repoUrl}/blob/main/${page.source}">View or edit this page on GitHub</a>
  </footer>
</main>
</body>
</html>
`;
}

rmSync(DIST, { recursive: true, force: true });
mkdirSync(DIST, { recursive: true });
pages.forEach((p, i) => {
  const page = loadPage(p);
  const dir = p.slug === "index" ? DIST : join(DIST, p.slug);
  mkdirSync(dir, { recursive: true });
  writeFileSync(join(dir, "index.html"), render(page, i));
});
for (const f of ["styles.css", "app.js"]) copyFileSync(join(SITE, "assets", f), join(DIST, f));
// Logo files live in resources/brand/ so they can be reused outside the website.
for (const f of ["logo.svg", "favicon-32.png", "apple-touch-icon.png", "logo-512.png"]) copyFileSync(join(REPO, "resources", "brand", f), join(DIST, f));
writeFileSync(join(DIST, "404.html"), render({ slug: "404", source: "site/nav.json", section: "", title: "Page not found", subtitle: "That page doesn't exist yet. Use the menu to find your way.", minutes: 1, html: "" }, -1).replace(/<p class="meta">.*?<\/p>/, ""));
console.log(`Built ${pages.length} pages into ${relative(REPO, DIST)}/`);
