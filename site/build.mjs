// Builds the AI Education website from markdown files in this repo.
// Usage: node build.mjs   (output goes to site/dist/)
//
// site/nav.json lists every page, grouped into sections for the left nav.
// Each page points at a markdown file anywhere in the repo, so the repo's
// curriculum files stay the single source of truth.

import { readFileSync, writeFileSync, mkdirSync, rmSync, copyFileSync, existsSync, readdirSync, statSync } from "node:fs";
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

// Course repos (nav.json "courses"): their markdown is published as a course
// section, read straight from a local checkout so each lesson has one source.
// A checkout is looked for in .courses/<dir> (CI) or next to this repo (../<dir>).
const COURSE_SKIP = [/^CLAUDE\.md$/, /^course-guide\/templates\//, /^archive\//];
function walk(dir, base = "") {
  return readdirSync(join(dir, base)).sort().flatMap((name) => {
    const rel = base ? `${base}/${name}` : name;
    if (name.startsWith(".")) return [];
    if (statSync(join(dir, rel)).isDirectory()) return walk(dir, rel);
    return rel.endsWith(".md") && !COURSE_SKIP.some((r) => r.test(rel)) ? [rel] : [];
  });
}
const courseOrder = (rel) =>
  rel === "README.md" ? "0" : rel.startsWith("course-guide/") ? `1${rel}` : rel.startsWith("units/") ? `2${rel.replace(/\/README\.md$/, "/!")}` : `3${rel}`;
for (const c of nav.courses || []) {
  const root = [join(REPO, ".courses", c.dir), resolve(REPO, "..", c.dir)].find((d) => existsSync(join(d, "README.md")));
  if (!root) throw new Error(`Course repo ${c.repo} not found. Clone it to .courses/${c.dir} or ../${c.dir}.`);
  const section = { title: c.section, pages: [] };
  for (const rel of walk(root).sort((a, b) => courseOrder(a).localeCompare(courseOrder(b)))) {
    const slug = `${c.slug}/${rel.replace(/(^|\/)README\.md$/, "").replace(/\.md$/, "")}`.replace(/\/$/, "");
    const unit = rel.match(/^units\/[^/]+\//)?.[0];
    const inNav = rel === "README.md" || /^course-guide\/[^/]+\.md$/.test(rel) || /^(units|projects)\/[^/]+\/README\.md$/.test(rel);
    section.pages.push({
      slug,
      source: `courses/${c.slug}/${rel}`,
      file: join(root, rel),
      editUrl: `https://github.com/${c.repo}/blob/main/${rel}`,
      courseRepo: `https://github.com/${c.repo}`,
      hidden: !inNav,
      navParent: !inNav && unit ? `${c.slug}/${unit.slice(0, -1)}` : undefined,
      navTitle: rel === "README.md" ? "Course overview" : undefined,
    });
  }
  nav.sections.splice(nav.sections.findIndex((s) => s.title === c.before), 0, section);
}
// Re-flatten so the previous/next pager follows the nav order, course pages included.
pages.length = 0;
for (const section of nav.sections) {
  for (const p of section.pages) pages.push({ ...p, section: section.title });
}

// Map repo-relative markdown paths to page URLs, so links between .md files work.
const urlFor = (slug) => (slug === "index" ? "/" : `/${slug}/`);
const sourceToUrl = new Map(pages.map((p) => [posix.normalize(p.source), urlFor(p.slug)]));

function rewriteLinks(html, sourcePath) {
  // Root-relative links (starting with "/") already point at site URLs; leave them alone.
  return html.replace(/href="(?!\/)([^"#:]+(?:\.md|\/))(#[^"]*)?"/g, (m, href, hash = "") => {
    let target = posix.normalize(posix.join(posix.dirname(sourcePath), href));
    if (href.endsWith("/")) target = posix.join(target, "README.md");
    const url = sourceToUrl.get(target);
    if (url) return `href="${url}${hash}"`;
    const course = target.match(/^courses\/([^/]+)\/(.*)$/);
    if (course) {
      const c = (nav.courses || []).find((x) => x.slug === course[1]);
      // A folder with no README page links to the folder on GitHub.
      if (c && href.endsWith("/")) return `href="https://github.com/${c.repo}/tree/main/${course[2].replace(/\/?README\.md$/, "")}${hash}"`;
      if (c) return `href="https://github.com/${c.repo}/blob/main/${course[2]}${hash}"`;
      console.warn(`Broken link in ${sourcePath}: ${href}`);
    }
    if (href.endsWith("/") && !existsSync(join(REPO, target))) return `href="${nav.repoUrl}/tree/main/${target.replace(/\/?README\.md$/, "")}${hash}"`;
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

// The learning robots: a band page shows its robot in the header; the home page shows the family.
// Images come from resources/brand/character/web/ (made by tools/web_images.py).
const ROBOTS = [
  { band: "TK-2", name: "Blip", file: "blip", label: "Grades TK–2" },
  { band: "3-5", name: "Ping", file: "ping", label: "Grades 3–5" },
  { band: "6-8", name: "Jank", file: "jank", label: "Grades 6–8" },
  { band: "9-12", name: "Proto", file: "proto", label: "Grades 9–12" },
];
function robotImg(r) {
  return `<img src="/robots/${r.file}.webp" alt="${r.name}, the ${r.label.toLowerCase()} learning robot" width="120" height="160">`;
}
function bandRobotHtml(page) {
  const r = ROBOTS.find((x) => x.band === String(page.robot || ""));
  return r ? `<figure class="band-robot">${robotImg(r)}<figcaption>${r.label}</figcaption></figure>` : "";
}
function familyHtml() {
  const cells = ROBOTS.map((r) => `<li>${robotImg(r)}<strong>${r.name}</strong><span>${r.label}</span></li>`).join("");
  return `<section class="family" aria-label="The learning robots"><ul>${cells}</ul><p>One learning robot per grade band. Each year brings a new robot; what students taught it carries over. They are machines that learn from examples, never friends.</p></section>`;
}

function loadPage(p) {
  const raw = readFileSync(p.file || join(REPO, p.source), "utf8");
  const { data, content } = matter(raw);
  const h1 = content.match(/^\s*#\s+(.*)\n/)?.[1];
  // The page title comes from front matter or nav.json, so drop a leading H1.
  const body = content.replace(/^\s*#\s+.*\n/, "");
  const words = body.split(/\s+/).filter(Boolean).length;
  return {
    ...p,
    title: data.title || p.title || h1,
    subtitle: data.subtitle || p.subtitle || "",
    updated: formatDate(data.updated || p.updated),
    robot: data.robot || p.robot,
    family: data.family || p.family,
    minutes: Math.max(1, Math.round(words / 230)),
    html: rewriteLinks((usedIds = new Map(), marked.parse(body)), p.source),
  };
}

function navHtml(current) {
  // Sections collapse to keep the left column short. A section opens when it holds
  // the current page; "Start here" is always open. Course guide pages fold into
  // their own sub-group under each course.
  const link = (p) => {
    const active = p.slug === current.slug || p.slug === current.navParent;
    return `<li><a href="${urlFor(p.slug)}"${active ? ' aria-current="page"' : ""}>${esc(p.navTitle || p.title || titles.get(p.slug))}</a></li>`;
  };
  const holds = (list) => list.some((p) => p.slug === current.slug || p.slug === current.navParent);
  return nav.sections
    .map((s, i) => {
      const shown = s.pages.filter((p) => !p.hidden);
      const guide = shown.filter((p) => p.courseRepo && p.source.includes("/course-guide/"));
      const main = shown.filter((p) => !guide.includes(p));
      let items = main.map(link).join("");
      if (guide.length) {
        const sub = `<li><details class="nav-sub"${holds(guide) ? " open" : ""}><summary>Course guide</summary><ul>${guide.map(link).join("")}</ul></details></li>`;
        const first = main.length ? link(main[0]) : "";
        items = first + sub + main.slice(1).map(link).join("");
      }
      const open = i === 0 || holds(s.pages);
      return `<details class="nav-section"${open ? " open" : ""}><summary><h2>${esc(s.title)}</h2></summary><ul>${items}</ul></details>`;
    })
    .join("");
}

function pagerHtml(i) {
  const prev = pages[i - 1];
  const next = pages[i + 1];
  const link = (p, label, cls) =>
    p ? `<a class="${cls}" href="${urlFor(p.slug)}"><span>${label}</span>${esc(p.navTitle || p.title || titles.get(p.slug))}</a>` : "<span></span>";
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
  <article>${bandRobotHtml(page)}
    <p class="kicker">${esc(page.section)}</p>
    <h1>${esc(page.title)}</h1>
    ${page.subtitle ? `<p class="subtitle">${esc(page.subtitle)}</p>` : ""}
    <p class="meta">${meta}</p>
    ${page.courseRepo ? `<p class="course-note">This page is published from the <a href="${page.courseRepo}">course repository</a>, which is the source of truth.</p>` : ""}
    ${page.family ? familyHtml() : ""}<div class="prose">${page.html}</div>
  </article>
  ${pagerHtml(i)}
  <footer class="page-foot">
    <a href="${page.editUrl || `${nav.repoUrl}/blob/main/${page.source}`}">View or edit this page on GitHub</a>
  </footer>
</main>
</body>
</html>
`;
}

rmSync(DIST, { recursive: true, force: true });
mkdirSync(DIST, { recursive: true });
const loaded = pages.map(loadPage);
const titles = new Map(loaded.map((p) => [p.slug, p.title]));
loaded.forEach((page, i) => {
  const p = page;
  const dir = p.slug === "index" ? DIST : join(DIST, p.slug);
  mkdirSync(dir, { recursive: true });
  writeFileSync(join(dir, "index.html"), render(page, i));
});
for (const f of ["styles.css", "app.js"]) copyFileSync(join(SITE, "assets", f), join(DIST, f));
// Logo files live in resources/brand/ so they can be reused outside the website.
for (const f of ["logo.svg", "favicon-32.png", "apple-touch-icon.png", "logo-512.png"]) copyFileSync(join(REPO, "resources", "brand", f), join(DIST, f));
// Learning-robot images (see ROBOTS above).
mkdirSync(join(DIST, "robots"), { recursive: true });
for (const r of ROBOTS) copyFileSync(join(REPO, "resources", "brand", "character", "web", `${r.file}.webp`), join(DIST, "robots", `${r.file}.webp`));
writeFileSync(join(DIST, "404.html"), render({ slug: "404", source: "site/nav.json", section: "", title: "Page not found", subtitle: "That page doesn't exist yet. Use the menu to find your way.", minutes: 1, html: "" }, -1).replace(/<p class="meta">.*?<\/p>/, ""));
console.log(`Built ${pages.length} pages into ${relative(REPO, DIST)}/`);
