<h1 align="center">Hi, I'm Anthony 👋🏽</h1>

<p align="center">
  <b>Backend Developer</b> · Lagos, Nigeria<br />
  Java &amp; Spring Boot · Node.js · TypeScript · PostgreSQL
</p>

<p align="center">
  <a href="https://anthony-obinugwu.vercel.app"><b>Portfolio</b></a> ·
  <a href="https://anthony-obinugwu.vercel.app/resume/"><b>Résumé</b></a> ·
  <a href="https://www.linkedin.com/in/anthony-obinugwu-03ba23199"><b>LinkedIn</b></a>
</p>

---

I build backend services and full-stack products, and I'm **COO & Co-Founder of
[Trix Mart](https://www.trixmart.ng)** — a marketplace for student-owned businesses
inside universities. Computer Science graduate of Nile University of Nigeria;
currently a backend developer at ActivEdge Technologies.

Open to backend and full-stack roles.

### What I'm building

| Project | What it is | Stack |
| --- | --- | --- |
| [Trix Mart](https://www.trixmart.ng) | University marketplace — shopping, auth, checkout, seller tools, vendor verification | Next.js 14, React 18, TypeScript, Supabase |
| [Artisian](https://www.thesenpcs.com) | Find nearby roadside and mobile service providers, with maps and routing | React 19, Vite, Mapbox GL, Node.js, PostGIS |
| [TdotWheels Repricer](https://github.com/Anthony-Obinugwu/TdotWheels-Repricer) | Scrapes competitor pricing and reprices Shopify listings automatically | Node.js, Shopify API, Playwright, Supabase |
| [Canton Fair PWA](https://github.com/Anthony-Obinugwu/kenscantonfairapp) | Supplier data capture that works with no network at all | Vue 3, IndexedDB, background sync |
| [Legal RAG](https://github.com/Anthony-Obinugwu/Legal-RAG) | Answers questions on Nigerian law and cites the statute it answered from | Python, vector DB, LLM |

### Toolbox

`Java` `Spring Boot` `Node.js` `Express` `TypeScript` `JavaScript` `Python`
`React` `Next.js` `Vue 3` `Tailwind CSS` `PostgreSQL` `PostGIS` `Supabase`
`Docker` `Git` `Postman` `Playwright` `AWS` `Vercel`

![My GitHub stats](./Read_Me.svg)

---

## About this repository

This repo is both my GitHub profile README and the source of my portfolio site,
deployed to Vercel at **[anthony-obinugwu.vercel.app](https://anthony-obinugwu.vercel.app)**.

It is a static site with no framework and no build step at deploy time. The four
pages are generated from a single Python template and committed, so Vercel just
serves files.

```
content/site.json          identity, contact details, links
generate_html.py           data + templates -> the HTML pages
index.html                 generated — do not edit by hand
about/  project/  resume/  generated — do not edit by hand
404.html sitemap.xml robots.txt   generated
assets/css/style.css       the whole design system
assets/js/main.js          progressive enhancement only
assets/images/opt/         optimised WebP derivatives that the site actually loads
assets/images/tech-sprite.svg   brand marks (simple-icons, CC0)
server.js                  local preview server
```

### Working on it

```bash
npm start
```

Then open <http://localhost:3000>.

After changing `generate_html.py` or `content/site.json`, regenerate the pages:

```bash
python3 generate_html.py
```

Commit the regenerated HTML — it is what gets served.

### Regenerating the CV PDF

`assets/Anthony-Obinugwu-CV.pdf` is printed from `/resume/` using the print
stylesheet in `assets/css/style.css`, so the PDF and the on-screen CV never drift
apart. Re-print it after editing the résumé data.

### Images

Only the files under `assets/images/opt/` are requested by the site. The large
originals (`assets/images/Pic.svg`, `assets/images/projects/*.png`) are kept in
git as sources but excluded from deployment by `.vercelignore`.
