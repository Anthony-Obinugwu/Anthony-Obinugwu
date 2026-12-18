#!/usr/bin/env python3
"""
Static site generator for Anthony Obinugwu's portfolio.

Everything on the site is described by the data structures below; the
functions after them render those structures into the four HTML pages
(`/`, `/about/`, `/project/`, `/resume/`), a sitemap and a 404 page.

Run:  python3 generate_html.py
"""

import json
import os

# ----------------------------------------------------------------------------
# Site-wide data
# ----------------------------------------------------------------------------

# Identity, contact details and social handles are content, not code: they live
# in content/site.json so they can be changed without touching this generator.
HERE = os.path.dirname(os.path.abspath(__file__))

with open(os.path.join(HERE, "content", "site.json"), encoding="utf-8") as _handle:
    SITE = json.load(_handle)

ROLES = [
    "Backend Developer",
    "Full Stack Developer",
    "QA Engineer",
    "COO & Co-Founder @ Trix Mart",
]

# Brand marks come from the simple-icons sprite at
# /assets/images/tech-sprite.svg. `accent` is the brand colour, already
# checked for >=3:1 contrast against the card surface; marks that are too
# dark to read on near-black fall back to the site's light ink.
TECH_GROUPS = [
    ("Languages", [
        ("java", "Java", "#e6f5ec"),
        ("typescript", "TypeScript", "#3178C6"),
        ("javascript", "JavaScript", "#F7DF1E"),
        ("python", "Python", "#3776AB"),
        ("html5", "HTML5", "#E34F26"),
        ("css3", "CSS3", "#e6f5ec"),
    ]),
    ("Frontend", [
        ("react", "React", "#61DAFB"),
        ("nextjs", "Next.js", "#e6f5ec"),
        ("vue", "Vue 3", "#4FC08D"),
        ("tailwind", "Tailwind CSS", "#06B6D4"),
        ("vite", "Vite", "#9135FF"),
        ("framer", "Framer Motion", "#0055FF"),
    ]),
    ("Backend & data", [
        ("nodejs", "Node.js", "#5FA04E"),
        ("express", "Express", "#e6f5ec"),
        ("spring", "Spring Boot", "#6DB33F"),
        ("postgresql", "PostgreSQL", "#4169E1"),
        ("supabase", "Supabase", "#3FCF8E"),
        ("docker", "Docker", "#6172FF"),
    ]),
    ("Tooling", [
        ("git", "Git", "#F03C2E"),
        ("github", "GitHub", "#e6f5ec"),
        ("vercel", "Vercel", "#e6f5ec"),
        ("postman", "Postman", "#FF6C37"),
        ("insomnia", "Insomnia", "#e6f5ec"),
        ("intellij", "IntelliJ IDEA", "#e6f5ec"),
        ("androidstudio", "Android Studio", "#3DDC84"),
        ("figma", "Figma", "#F24E1E"),
        ("shopify", "Shopify", "#7AB55C"),
        ("mapbox", "Mapbox", "#e6f5ec"),
    ]),
]

PROJECTS = [
    {
        "slug": "trixmart",
        "title": "Trix Mart",
        "role": "COO & Co-Founder \u2022 Engineering",
        "summary": (
            "A university-focused marketplace connecting students with student-owned "
            "businesses: shopping, authentication, university selection, checkout, "
            "seller tools and vendor verification. A Node.js/Express WhatsApp bot "
            "(whatsapp-web.js + PostgreSQL) handles seller onboarding."
        ),
        "tech": ["Next.js 14", "React 18", "TypeScript", "Tailwind CSS", "Supabase", "Framer Motion"],
        "image": "trixmart",
        "alt": "Trix Mart marketplace landing page",
        "repo": "https://github.com/Anthony-Obinugwu/Trixmart-frontend",
        "live": "https://www.trixmart.ng",
        "featured": True,
    },
    {
        "slug": "artisian",
        "title": "Artisian",
        "role": "Full-stack build",
        "summary": (
            "A location-based platform for finding nearby roadside and mobile service "
            "providers \u2014 vulcanizers, tailors, cobblers, barbers. GPS detection, "
            "interactive maps, routing and navigation to a provider, plus an admin "
            "dashboard for verifying the databank."
        ),
        "tech": ["React 19", "TypeScript", "Vite", "Mapbox GL", "Node.js", "PostGIS"],
        "image": "artisian",
        "alt": "Artisian map of nearby service providers",
        "repo": "https://github.com/Anthony-Obinugwu/Artisian",
        "live": "https://www.thesenpcs.com",
        "featured": True,
    },
    {
        "slug": "repricer",
        "title": "TdotWheels Repricer",
        "role": "Automation",
        "summary": (
            "An e-commerce automation service for T-Dot Wheels. It pulls competitor "
            "pricing and product data through browser automation, then updates Shopify "
            "listings from Supabase so pricing no longer has to be watched by hand."
        ),
        "tech": ["Node.js", "Express", "Shopify API", "Playwright", "Puppeteer", "Supabase"],
        "image": "repricer",
        "alt": "TdotWheels Repricer dashboard showing tracked product prices",
        "repo": "https://github.com/Anthony-Obinugwu/TdotWheels-Repricer",
        "live": None,
        "featured": True,
    },
    {
        "slug": "cantonfair",
        "title": "Canton Fair PWA",
        "role": "Offline-first PWA",
        "summary": (
            "A progressive web app for managing supplier data at the Canton Fair, built "
            "to work with no internet at all. Records are written to IndexedDB on the "
            "device and a sync engine reconciles them with the server in the background."
        ),
        "tech": ["Vue 3", "IndexedDB", "Service Worker", "Node.js", "PostgreSQL"],
        "image": "cantonfair",
        "alt": "Canton Fair offline-first supplier app",
        "repo": "https://github.com/Anthony-Obinugwu/kenscantonfairapp",
        "live": None,
        "featured": False,
    },
    {
        "slug": "legalrag",
        "title": "Nigerian Legal RAG",
        "role": "AI / retrieval",
        "summary": (
            "A retrieval-augmented generation system trained on Nigerian statutes and "
            "regulations that answers questions about Lagos State law and cites the "
            "source it answered from, rather than inventing one."
        ),
        "tech": ["Python", "Vector DB", "RAG", "LLM", "PostgreSQL"],
        "image": "legalrag",
        "alt": "Nigerian Legal RAG system",
        "repo": "https://github.com/Anthony-Obinugwu/Legal-RAG",
        "live": None,
        "featured": False,
    },
]

EXPERIENCE = [
    {
        "title": "Backend Developer",
        "org": "ActivEdge Technologies",
        "place": "Lagos, Nigeria",
        "dates": "Apr 2026 \u2013 Present",
        "points": [
            "Design and build backend services and REST APIs in Java, Spring and Node.js.",
            "Model and maintain relational data in PostgreSQL, with reliability and query performance as the constraints.",
            "Ship, test and maintain production features alongside the wider product team.",
        ],
    },
    {
        "title": "IT Professional / Software Developer",
        "org": "Outtabox Future Forward Workspaces",
        "place": "Abuja, Nigeria",
        "dates": "Feb 2025 \u2013 Feb 2026",
        "points": [
            "Integrated Zoho Workplace into daily operations, lifting process efficiency 40% and removing roughly 25 hours of manual work a week across teams.",
            "Built and optimised several websites with targeted SEO, growing organic traffic over 150% and taking core service categories to top rankings.",
            "Led staff enablement and site maintenance, improving team productivity 30% and holding first-page placement across key platforms.",
        ],
    },
    {
        "title": "Quality Assurance Engineer Intern",
        "org": "Trusted Transfers",
        "place": "Lagos, Nigeria",
        "dates": "Jul 2024 \u2013 Sep 2024",
        "points": [
            "Streamlined QA workflow with Jam, recording 100+ findings and cutting issue resolution time 30%.",
            "Performed complex PostgreSQL data manipulation across environments, raising test-data accuracy 25%.",
            "Ran API testing in Postman, surfacing issues that improved system response times 15%.",
        ],
    },
    {
        "title": "Java Backend Intern",
        "org": "ActivEdge Solutions",
        "place": "Lagos, Nigeria",
        "dates": "Jul 2023 \u2013 Sep 2023",
        "points": [
            "Built a workday randomiser on Spring with REST APIs, automating 50+ daily staff assignments.",
            "Integrated RESTful services to streamline data retrieval, reducing scheduling errors 40% and saving ~10 hours a week of admin time.",
            "Worked with cross-functional teams on performance, achieving 25% faster processing and more accurate staff allocation.",
        ],
    },
]

CERTIFICATIONS = [
    ("AWS", "AI Practitioner"),
    ("Microsoft &amp; LinkedIn", "Azure AI Essentials Professional Certificate"),
    ("Accenture", "Digital Skills: Artificial Intelligence"),
    ("freeCodeCamp", "Responsive Web Design; Python (ongoing, Apr 2026)"),
    ("Weaviate", "Vector Databases Professional (Mar 2026)"),
]

COMPETENCIES = [
    ("Languages", "Java, JavaScript, TypeScript, Python, SQL"),
    ("Frontend", "React, Next.js, Vue 3, HTML5, CSS3, Tailwind CSS, Vite, Framer Motion"),
    ("Backend", "Node.js, Express, Spring / Spring Boot, RESTful APIs"),
    ("Databases", "PostgreSQL (incl. PostGIS), Supabase, SQL"),
    ("QA &amp; automation", "Postman API testing, Jam, Playwright, Puppeteer, Cheerio, web scraping"),
    ("Cloud &amp; tools", "AWS, Vercel, Docker, Git &amp; GitHub, Mapbox GL, Shopify API"),
    ("Focus areas", "AI / machine learning, vector databases, developer tooling"),
]

ACHIEVEMENTS = [
    ("COO &amp; Co-Founder", "Trix Mart, a university-focused marketplace for student-owned businesses."),
    ("E-Mannequin application", "Signed a \u20a610M contract (Feb\u2013Jul 2025) to build an app rendering 3D animated lookalikes of individuals."),
    ("Nigerian Legal RAG system", "Initiated a \u20a62M project (Jan\u2013Mar 2026) building a generative AI model that gives Lagos State legal guidance from the laws it is trained on."),
]

ACTIVITIES = [
    ("\U0001F3C0", "Playing and watching basketball"),
    ("\U0001F916", "Exploring AI and emerging technologies"),
    ("\U0001F680", "Entrepreneurship and product development"),
]

# route -> (directory, title, description)
PAGES = {
    "home": (
        "",
        "Anthony Obinugwu \u2014 Backend Developer in Lagos",
        "Anthony Chinedu Obinugwu is a backend developer in Lagos, Nigeria, "
        "working in Java, Spring Boot, Node.js, TypeScript and PostgreSQL, and "
        "co-founder of the Trix Mart marketplace.",
    ),
    "about": (
        "about",
        "About Anthony Obinugwu \u2014 Skills & Stack",
        "The stack Anthony Obinugwu builds with \u2014 Java and Spring Boot, "
        "Node.js, TypeScript, React and Next.js, PostgreSQL, Supabase and "
        "Docker \u2014 plus background, certifications and open-source activity.",
    ),
    "project": (
        "project",
        "Projects by Anthony Obinugwu \u2014 Marketplaces, Maps & Automation",
        "Selected work: the Trix Mart student marketplace, Artisian's "
        "location-based service finder, a Shopify repricing service, an "
        "offline-first PWA and a Nigerian legal RAG system.",
    ),
    "resume": (
        "resume",
        "R\u00e9sum\u00e9 \u2014 Anthony Obinugwu, Backend Developer",
        "Experience, education, certifications and technical competencies for "
        "Anthony Chinedu Obinugwu, backend developer in Lagos, Nigeria. "
        "Downloadable as a PDF.",
    ),
}

NAV = [
    ("home", "Home", "/", "home"),
    ("about", "About", "/about/", "user"),
    ("project", "Projects", "/project/", "project"),
    ("resume", "R\u00e9sum\u00e9", "/resume/", "resume"),
]

# ---------------------------------------------------------------------------
# Inline UI icons (small, needed at first paint). Brand marks for the tech
# grid live in the external sprite instead.
# ---------------------------------------------------------------------------


ICONS = {
    "home": '<svg viewBox="0 0 1024 1024"><path d="M946.5 505L560.1 118.8l-25.9-25.9a31.5 31.5 0 0 0-44.4 0L77.5 505a63.9 63.9 0 0 0-18.8 46c.4 35.2 29.7 63.3 64.9 63.3h42.5V940h691.8V614.3h43.5c35.2 0 64.5-28.1 64.9-63.3.2-16.7-6.5-32.8-19.8-46zM559.4 868H464.6V640h94.8v228zm217.4 0H631.4V592c0-26.5-21.5-48-48-48h-143c-26.5 0-48 21.5-48 48v276H246.6V542.4l265.4-265.4 264.8 265.4V868z"/></svg>',
    "user": '<svg viewBox="0 0 1024 1024"><path d="M858.5 763.6a374 374 0 0 0-80.6-119.5 375.6 375.6 0 0 0-119.5-80.6c-.4-.2-.8-.3-1.2-.5C719.5 518 760 444.7 760 362c0-137-111-248-248-248S264 225 264 362c0 82.7 40.5 156 102.8 201-.4.2-.8.3-1.2.5-44.1 20.5-84 47.6-119.5 80.6-43.7 40.8-77.9 89.2-101.4 143.9a393.5 393.5 0 0 0-24.7 138.8c0 4.4 3.6 8 8 8h60c4.4 0 8-3.6 8-8 0-170.1 138.9-309 309-309s309 138.9 309 309c0 4.4 3.6 8 8 8h60c4.4 0 8-3.6 8-8 0-48.4-8.4-95.2-24.7-138.8-23.5-54.7-57.7-103.1-101.4-143.9zM512 538c-97.2 0-176-78.8-176-176s78.8-176 176-176 176 78.8 176 176-78.8 176-176 176z"/></svg>',
    "project": '<svg viewBox="0 0 1024 1024"><path d="M880 112H144c-17.7 0-32 14.3-32 32v736c0 17.7 14.3 32 32 32h736c17.7 0 32-14.3 32-32V144c0-17.7-14.3-32-32-32zm-40 728H184V184h656v656zM492 400h40c4.4 0 8-3.6 8-8v-40c0-4.4-3.6-8-8-8h-40c-4.4 0-8 3.6-8 8v40c0 4.4 3.6 8 8 8zm-160 96h40c4.4 0 8-3.6 8-8v-40c0-4.4-3.6-8-8-8h-40c-4.4 0-8 3.6-8 8v40c0 4.4 3.6 8 8 8zm320 0h40c4.4 0 8-3.6 8-8v-40c0-4.4-3.6-8-8-8h-40c-4.4 0-8 3.6-8 8v40c0 4.4 3.6 8 8 8zM312 688h400c4.4 0 8-3.6 8-8v-48c0-4.4-3.6-8-8-8H312c-4.4 0-8 3.6-8 8v48c0 4.4 3.6 8 8 8z"/></svg>',
    "resume": '<svg viewBox="0 0 1024 1024"><path d="M854.6 288.7L639.4 73.4c-6-6-14.1-9.4-22.6-9.4H192c-17.7 0-32 14.3-32 32v832c0 17.7 14.3 32 32 32h640c17.7 0 32-14.3 32-32V311.3c0-8.5-3.4-16.6-9.4-22.6zM790.2 320H608V137.8L790.2 320zM232 888V136h304v216c0 17.7 14.3 32 32 32h216v504H232zm160-240h240c4.4 0 8-3.6 8-8v-48c0-4.4-3.6-8-8-8H392c-4.4 0-8 3.6-8 8v48c0 4.4 3.6 8 8 8zm0-128h240c4.4 0 8-3.6 8-8v-48c0-4.4-3.6-8-8-8H392c-4.4 0-8 3.6-8 8v48c0 4.4 3.6 8 8 8z"/></svg>',
    "fork": '<svg viewBox="0 0 1024 1024"><path d="M688 176c0-53-43-96-96-96s-96 43-96 96c0 39.8 24.2 74 58.7 88.3-4.8 54.4-26.6 86.8-65.7 101-38.3-14-59.8-46.1-64.6-99.7C454.7 251.3 478.7 217.4 478.7 176c0-53-43-96-96-96s-96 43-96 96c0 42.6 25.1 79.4 61.2 96.6 9.4 97 64.9 146.5 163.6 150.3v136.2C475.2 673.4 451.2 707.3 451.2 748c0 53 43 96 96 96s96-43 96-96c0-41.4-24.8-75.9-59.5-89.2V522.6c98.1-4 153.3-53.7 162.7-150 36.2-17.2 61.6-54 61.6-96.6zM382.7 136c22.1 0 40 17.9 40 40s-17.9 40-40 40-40-17.9-40-40 17.9-40 40-40zm164.5 652c-22.1 0-40-17.9-40-40s17.9-40 40-40 40 17.9 40 40-17.9 40-40 40zm44.8-612c22.1 0 40 17.9 40 40s-17.9 40-40 40-40-17.9-40-40 17.9-40 40-40z"/></svg>',
    "star": '<svg viewBox="0 0 1024 1024"><path d="M908.1 353.1l-253.9-36.9L540.7 86.1c-11.6-23.6-45.7-23.6-57.4 0l-113.5 230-253.9 36.9c-26.1 3.8-36.5 35.9-17.6 54.3l183.7 179-43.4 252.9c-4.5 26 22.8 45.8 46.1 33.6L512 753.6l227.3 119.4c23.3 12.2 50.6-7.7 46.1-33.6l-43.4-252.9 183.7-179c18.9-18.4 8.5-50.5-17.6-54.4z"/></svg>',
    "github": '<svg viewBox="0 0 1024 1024"><path d="M511.6 76.3C264.3 76.2 64 276.4 64 523.5 64 718.9 189.3 885 363.8 946c21.8 4 30-9.6 30-21.2 0-10.4-.4-44.6-.6-80.9-122 26.5-147.8-51.8-147.8-51.8-20.9-53-51-67.2-51-67.2-40.8-27.9 3.1-27.4 3.1-27.4 45.1 3.2 68.8 46.3 68.8 46.3 40.1 68.7 105.2 48.9 130.8 37.4 4.1-29.1 15.7-48.9 28.6-60.2-97.4-11.1-199.7-48.7-199.7-216.7 0-47.9 17.1-87 45.2-117.7-4.5-11.1-19.6-55.7 4.3-116.1 0 0 36.8-11.8 120.6 45 35-9.7 72.5-14.6 109.8-14.8 37.2.2 74.8 5.1 109.9 14.8 83.7-56.9 120.4-45 120.4-45 24 60.4 8.9 105 4.4 116.1 28.2 30.7 45.1 69.8 45.1 117.7 0 168.5-102.5 205.4-200.3 216.3 16.3 14 30.8 41.7 30.8 84.1 0 60.7-.5 109.8-.5 124.8 0 11.7 8.1 25.4 30.3 21.1 174.4-61.2 299.6-227.2 299.6-422.4 0-247.2-200.4-447.3-447.8-447.3z"/></svg>',
    "linkedin": '<svg viewBox="0 0 1024 1024"><path d="M880 112H144c-17.7 0-32 14.3-32 32v736c0 17.7 14.3 32 32 32h736c17.7 0 32-14.3 32-32V144c0-17.7-14.3-32-32-32zM349.3 793.7H230.6V419.6h118.7v374.1zm-59.3-425.8c-38 0-68.8-30.8-68.8-68.8s30.8-68.8 68.8-68.8 68.8 30.8 68.8 68.8-30.7 68.8-68.8 68.8zm503.7 425.8H675V608c0-44.3-.8-101.2-61.7-101.2-61.7 0-71.2 48.2-71.2 98v188.9H423.5V419.6h113.9v51.1h1.6c15.9-30 54.6-61.7 112.3-61.7 120.1 0 142.3 79.1 142.3 181.9v202.8z"/></svg>',
    "email": '<svg viewBox="0 0 1024 1024"><path d="M928 160H96c-17.7 0-32 14.3-32 32v640c0 17.7 14.3 32 32 32h832c17.7 0 32-14.3 32-32V192c0-17.7-14.3-32-32-32zm-80.8 108.9L531.7 514.4c-12 9.8-29.4 9.8-41.4 0L174.8 268.9V224h672.4v44.9zM128 776V320.5l264.4 216.3c17.5 14.3 39.1 22.2 61.6 22.2s44.1-7.9 61.6-22.2L780 320.5V776H128z"/></svg>',
    "download": '<svg viewBox="0 0 1024 1024"><path d="M505.7 661a8 8 0 0 0 12.6 0l112-141.7c4.1-5.2.4-12.9-6.3-12.9h-74.1V168c0-4.4-3.6-8-8-8h-60c-4.4 0-8 3.6-8 8v338.3H400c-6.7 0-10.4 7.7-6.3 12.9l112 141.8zM878 626h-60c-4.4 0-8 3.6-8 8v154H214V634c0-4.4-3.6-8-8-8h-60c-4.4 0-8 3.6-8 8v198c0 17.7 14.3 32 32 32h684c17.7 0 32-14.3 32-32V634c0-4.4-3.6-8-8-8z"/></svg>',
    "arrow_up": '<svg viewBox="0 0 1024 1024"><path d="M868 545.5L536.1 213.6a31.96 31.96 0 0 0-45.1 0L159.1 545.5c-6.3 6.3-6.3 16.4 0 22.6l45.1 45.1c6.3 6.3 16.4 6.3 22.6 0L482 358.9V800c0 8.8 7.2 16 16 16h64c8.8 0 16-7.2 16-16V358.9l255.2 254.3c6.3 6.3 16.4 6.3 22.6 0l45.1-45.1c6.2-6.3 6.2-16.4-.1-22.6z"/></svg>',
    "twitter": '<svg viewBox="0 0 24 24"><path d="M18.244 2.25h3.308l-7.227 8.26 8.502 11.24H16.17l-5.214-6.817L4.99 21.75H1.68l7.73-8.835L1.254 2.25H8.08l4.713 6.231zm-1.161 17.52h1.833L7.084 4.126H5.117z"/></svg>',
    "external": '<svg viewBox="0 0 24 24"><path d="M14 3a1 1 0 0 0 0 2h3.59l-8.3 8.29a1 1 0 1 0 1.42 1.42L19 6.41V10a1 1 0 0 0 2 0V4a1 1 0 0 0-1-1h-6zM5 5a2 2 0 0 0-2 2v12a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2v-5a1 1 0 1 0-2 0v5H5V7h5a1 1 0 0 0 0-2H5z"/></svg>',
    "pdf": '<svg viewBox="0 0 24 24"><path d="M12 3a1 1 0 0 1 1 1v9.59l2.3-2.3a1 1 0 1 1 1.4 1.42l-4 4a1 1 0 0 1-1.4 0l-4-4a1 1 0 1 1 1.4-1.42l2.3 2.3V4a1 1 0 0 1 1-1zM4 17a1 1 0 0 1 1 1v2h14v-2a1 1 0 1 1 2 0v3a1 1 0 0 1-1 1H4a1 1 0 0 1-1-1v-3a1 1 0 0 1 1-1z"/></svg>',
    "print": '<svg viewBox="0 0 24 24"><path d="M7 3a1 1 0 0 0-1 1v3H5a3 3 0 0 0-3 3v5a2 2 0 0 0 2 2h2v3a1 1 0 0 0 1 1h10a1 1 0 0 0 1-1v-3h2a2 2 0 0 0 2-2v-5a3 3 0 0 0-3-3h-1V4a1 1 0 0 0-1-1H7zm9 4H8V5h8v2zm0 12H8v-5h8v5zm3-7.5a1 1 0 1 1-2 0 1 1 0 0 1 2 0z"/></svg>',
    "phone": '<svg viewBox="0 0 24 24"><path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2a1 1 0 0 1 1-.25c1.1.37 2.3.57 3.6.57a1 1 0 0 1 1 1V20a1 1 0 0 1-1 1A17 17 0 0 1 3 4a1 1 0 0 1 1-1h3.5a1 1 0 0 1 1 1c0 1.25.2 2.45.57 3.57a1 1 0 0 1-.25 1l-2.22 2.23z"/></svg>',
    "pin": '<svg viewBox="0 0 24 24"><path d="M12 2a7 7 0 0 0-7 7c0 5.25 7 13 7 13s7-7.75 7-13a7 7 0 0 0-7-7zm0 9.5A2.5 2.5 0 1 1 12 6.5a2.5 2.5 0 0 1 0 5z"/></svg>',
    "spark": '<svg viewBox="0 0 24 24"><path d="M12 2l1.9 5.6L19.5 9.5 13.9 11.4 12 17l-1.9-5.6L4.5 9.5l5.6-1.9L12 2zM19 15l.9 2.6 2.6.9-2.6.9L19 22l-.9-2.6-2.6-.9 2.6-.9L19 15z"/></svg>',
    "check": '<svg viewBox="0 0 24 24"><path d="M9.6 16.2 5.4 12l-1.4 1.4 5.6 5.6 12-12-1.4-1.4z"/></svg>',
}

SPRITE = "/assets/images/tech-sprite.svg"


def icon(name, cls=""):
    """Inline UI icon, always decorative (every use has a text label beside it)."""
    svg = ICONS[name].replace("<svg ", '<svg aria-hidden="true" focusable="false" ', 1)
    if cls:
        svg = svg.replace("<svg ", '<svg class="%s" ' % cls, 1)
    return svg


def tech_mark(slug):
    """Brand mark pulled from the external sprite."""
    return ('<svg class="tech-mark" aria-hidden="true" focusable="false">'
            '<use href="%s#%s"></use></svg>' % (SPRITE, slug))


def canonical(route):
    directory = PAGES[route][0]
    return SITE["origin"] + "/" + (directory + "/" if directory else "")


# ----------------------------------------------------------------------------
# Head
# ----------------------------------------------------------------------------

def render_head(route):
    directory, title, description = PAGES[route]
    url = canonical(route)
    og_image = SITE["origin"] + "/assets/images/og-cover.jpg"
    person = (
        '{"@context":"https://schema.org","@type":"Person",'
        '"name":"%(name)s","givenName":"Anthony","familyName":"Obinugwu",'
        '"jobTitle":"%(role)s","email":"mailto:%(email)s","telephone":"%(phone)s",'
        '"url":"%(origin)s/","image":"%(image)s",'
        '"address":{"@type":"PostalAddress","addressLocality":"Lagos","addressCountry":"NG"},'
        '"alumniOf":{"@type":"CollegeOrUniversity","name":"Nile University of Nigeria"},'
        '"worksFor":{"@type":"Organization","name":"ActivEdge Technologies"},'
        '"knowsAbout":["Java","Spring Boot","Node.js","TypeScript","React","Next.js","PostgreSQL","Docker","Quality Assurance"],'
        '"sameAs":["%(github)s","%(linkedin)s","%(x)s"]}'
    ) % {
        "name": SITE["name"], "role": SITE["role"], "email": SITE["email"],
        "phone": SITE["phone_href"], "origin": SITE["origin"], "image": og_image,
        "github": SITE["github"], "linkedin": SITE["linkedin"], "x": SITE["x"],
    }

    return f'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <meta name="color-scheme" content="dark" />
  <meta name="theme-color" content="#04120b" />

  <title>{title}</title>
  <meta name="description" content="{description}" />
  <meta name="author" content="{SITE['name']}" />
  <link rel="canonical" href="{url}" />

  <meta property="og:type" content="{'profile' if route == 'home' else 'website'}" />
  <meta property="og:site_name" content="{SITE['short_name']}" />
  <meta property="og:title" content="{title}" />
  <meta property="og:description" content="{description}" />
  <meta property="og:url" content="{url}" />
  <meta property="og:image" content="{og_image}" />
  <meta property="og:image:width" content="1200" />
  <meta property="og:image:height" content="630" />
  <meta property="og:image:alt" content="{SITE['name']} \u2014 {SITE['role']}, Lagos" />
  <meta name="twitter:card" content="summary_large_image" />
  <meta name="twitter:title" content="{title}" />
  <meta name="twitter:description" content="{description}" />
  <meta name="twitter:image" content="{og_image}" />

  <link rel="icon" href="/favicon.svg" type="image/svg+xml" />
  <link rel="apple-touch-icon" href="/assets/images/apple-touch-icon.png" />

  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link rel="stylesheet" href="/assets/css/style.css" />
  <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Raleway:wght@400;500;600;700;800;900&display=swap" media="print" onload="this.media='all'" />
  <noscript><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Raleway:wght@400;500;600;700;800;900&display=swap" /></noscript>

  <script type="application/ld+json">{person}</script>
</head>
'''


# ----------------------------------------------------------------------------
# Chrome: nav + footer
# ----------------------------------------------------------------------------

def render_nav(active):
    items = []
    for route, label, href, ico in NAV:
        is_active = route == active
        items.append(f'''        <li class="nav-item">
          <a href="{href}" id="nav-{route}" data-route="{route}" class="nav-link{' active' if is_active else ''}"{' aria-current="page"' if is_active else ''}>
            {icon(ico)}<span>{label}</span>
          </a>
        </li>''')

    return f'''    <a class="skip-link" href="#main">Skip to content</a>

    <header class="navbar">
      <a href="/" data-route="home" class="navbar-brand">
        <span class="navbar-brand-text">{SITE['initials']}<span class="navbar-brand-dot">.</span></span>
        <span class="sr-only">{SITE['short_name']} \u2014 home</span>
      </a>

      <button class="navbar-toggler" type="button" aria-label="Menu" aria-expanded="false" aria-controls="primary-nav">
        <span></span><span></span><span></span>
      </button>

      <nav id="primary-nav" aria-label="Primary">
      <ul class="navbar-nav">
{chr(10).join(items)}
        <li class="nav-item nav-item-cta">
          <a href="{SITE['github']}" target="_blank" rel="noreferrer noopener" class="fork-btn">
            {icon('github')}<span>GitHub</span>
          </a>
        </li>
      </ul>
      </nav>
    </header>
'''


def render_footer():
    return f'''    <footer class="footer">
      <div class="container footer-inner">
        <div class="footer-brand">
          <span class="footer-logo">{SITE['initials']}<span class="navbar-brand-dot">.</span></span>
          <p>{SITE['role']} in {SITE['location']}. Building things that ship.</p>
        </div>
        <nav class="footer-links" aria-label="Footer">
          <a href="/" data-route="home">Home</a>
          <a href="/about/" data-route="about">About</a>
          <a href="/project/" data-route="project">Projects</a>
          <a href="/resume/" data-route="resume">R\u00e9sum\u00e9</a>
        </nav>
        <ul class="footer-social">
          <li><a href="{SITE['github']}" target="_blank" rel="noreferrer noopener" aria-label="GitHub">{icon('github')}</a></li>
          <li><a href="{SITE['linkedin']}" target="_blank" rel="noreferrer noopener" aria-label="LinkedIn">{icon('linkedin')}</a></li>
          <li><a href="{SITE['x']}" target="_blank" rel="noreferrer noopener" aria-label="X">{icon('twitter')}</a></li>
          <li><a href="mailto:{SITE['email']}" aria-label="Email">{icon('email')}</a></li>
        </ul>
      </div>
      <p class="footer-copy">&copy; {SITE['year']} {SITE['name']}.</p>
    </footer>
'''


# ----------------------------------------------------------------------------
# View: home
# ----------------------------------------------------------------------------

def render_home():
    socials = [
        (SITE["github"], "GitHub", "github"),
        (SITE["linkedin"], "LinkedIn", "linkedin"),
        (SITE["x"], "X", "twitter"),
        ("mailto:" + SITE["email"], "Email", "email"),
    ]
    social_items = "\n".join(
        f'''              <li><a href="{href}"{'' if href.startswith('mailto:') else ' target="_blank" rel="noreferrer noopener"'} class="home-social-icons" aria-label="{label}">{icon(ico)}</a></li>'''
        for href, label, ico in socials
    )

    return f'''      <section class="home-section" aria-labelledby="hero-heading">
        <div class="container">
          <div class="hero-grid">
            <div class="home-content">
              <p class="status-pill"><span class="status-dot" aria-hidden="true"></span>{SITE['status']}</p>
              <p class="hero-eyebrow">Hi there <span class="wave" role="img" aria-label="waving hand">\U0001F44B\U0001F3FB</span></p>
              <h1 class="heading-name" id="hero-heading">I'm <strong class="main-name">Anthony Obinugwu</strong></h1>
              <p class="typewriter-container">
                <span id="typewriter-text" class="typewriter-text">{ROLES[0]}</span><span class="typewriter-cursor" aria-hidden="true">|</span>
              </p>
              <p class="hero-sub">
                I build backend services and full-stack products \u2014 Java and Spring Boot,
                Node.js, TypeScript and PostgreSQL \u2014 from first commit to production.
              </p>
              <div class="hero-actions">
                <a href="/project/" data-route="project" class="btn btn-solid">View my work</a>
                <a href="{SITE['cv_pdf']}" class="btn btn-ghost" download>{icon('pdf')}<span>Download CV</span></a>
              </div>
            </div>
            <div class="hero-media">
              <img src="/assets/images/opt/hero-500.webp"
                   alt="Halftone portrait of Anthony Obinugwu"
                   class="home-hero-img" width="500" height="500"
                   fetchpriority="high" decoding="async" />
            </div>
          </div>
        </div>
      </section>

      <section class="home-about-section" aria-labelledby="intro-heading">
        <div class="container">
          <h2 class="section-title" id="intro-heading">Let me <span class="purple">introduce</span> myself</h2>
          <div class="prose">
            <p>
              I'm <b class="purple">Anthony Chinedu Obinugwu</b>, a <b class="purple">software developer</b>
              based in <b class="purple">Lagos, Nigeria</b>. I like problems that end in something
              people actually use, and most of my work sits on the server side of that.
            </p>
            <p>
              I'm a Computer Science graduate of <b class="purple">Nile University of Nigeria</b>.
              Today I work as a backend developer at ActivEdge Technologies, and I'm
              <b class="purple">COO &amp; Co-Founder of Trix Mart</b>, a marketplace for student-owned
              businesses inside universities.
            </p>
            <p>
              Day to day that means <b class="purple">Java, Spring Boot, Node.js, TypeScript,
              React and Next.js</b> over <b class="purple">PostgreSQL and Supabase</b>, shipped with
              Docker and Git. I spend my spare cycles on AI/ML and developer tooling.
            </p>
            <p>
              Away from the keyboard it's <b class="purple">basketball</b> \u2014 the other thing I
              never get tired of.
            </p>
          </div>

          <div class="stat-row">
            <div class="stat"><span class="stat-value">4+</span><span class="stat-label">years writing software</span></div>
            <div class="stat"><span class="stat-value">2</span><span class="stat-label">products live in production</span></div>
            <div class="stat"><span class="stat-value">5</span><span class="stat-label">certifications earned</span></div>
          </div>
        </div>
      </section>

      <section class="featured-section" aria-labelledby="featured-heading">
        <div class="container">
          <h2 class="section-title" id="featured-heading">Selected <span class="purple">work</span></h2>
          <ul class="project-grid">
{render_project_cards(featured_only=True, lazy=True)}
          </ul>
          <p class="section-more"><a href="/project/" data-route="project" class="text-link">See all projects {icon('external')}</a></p>
        </div>
      </section>

      <section class="contact-section" id="contact" aria-labelledby="contact-heading">
        <div class="container">
          <h2 class="section-title" id="contact-heading">Let's <span class="purple">work</span> together</h2>
          <p class="contact-lead">
            I'm {SITE['status'].lower()}. If you have something to build \u2014 or just want to
            talk shop about backends \u2014 my inbox is open.
          </p>
          <div class="hero-actions hero-actions-center">
            <a href="mailto:{SITE['email']}" class="btn btn-solid">{icon('email')}<span>Email me</span></a>
            <a href="{SITE['linkedin']}" target="_blank" rel="noreferrer noopener" class="btn btn-ghost">{icon('linkedin')}<span>Connect on LinkedIn</span></a>
          </div>
          <div class="home-about-social">
            <p>Or find me on</p>
            <ul class="home-about-social-links">
{social_items}
            </ul>
          </div>
        </div>
      </section>
'''


# ----------------------------------------------------------------------------
# View: about
# ----------------------------------------------------------------------------

def render_about():
    activities = "\n".join(
        f'                  <li><span class="activity-icon" aria-hidden="true">{emoji}</span>{text}</li>'
        for emoji, text in ACTIVITIES
    )

    groups = []
    for group_name, items in TECH_GROUPS:
        cards = "\n".join(
            f'''              <li class="tech-icon-card" style="--brand: {accent}">
                {tech_mark(slug)}<span class="tech-icon-name">{label}</span>
              </li>'''
            for slug, label, accent in items
        )
        groups.append(f'''          <div class="skills-group">
            <h3 class="skills-group-title">{group_name}</h3>
            <ul class="skills-grid">
{cards}
            </ul>
          </div>''')

    return f'''      <section class="about-section" aria-labelledby="about-heading">
        <div class="container">
          <div class="about-grid">
            <div>
              <h1 class="section-title section-title-left" id="about-heading">Know who <span class="purple">I am</span></h1>
              <div class="about-card-view prose">
                <p>Hello! I'm <span class="purple">Anthony Chinedu Obinugwu</span>, from <span class="purple">Lagos, Nigeria</span>.</p>
                <p>I hold a B.Sc. in Computer Science from <span class="purple">Nile University of Nigeria</span>, and I've spent the years since building backends, shipping products and breaking them on purpose as a QA engineer.</p>
                <p>Apart from coding, a few things keep me going:</p>
                <ul class="about-activity">
{activities}
                </ul>

                <blockquote class="about-quote">
                  <p class="quote-text">I'm not a great programmer; I'm just a good programmer with great habits.</p>
                  <footer class="quote-author">\u2014 Kent Beck</footer>
                </blockquote>
              </div>
            </div>
            <div class="about-media">
              <img src="/assets/images/about.svg" alt="" width="520" height="416" loading="lazy" decoding="async" class="img-fluid" />
            </div>
          </div>

          <h2 class="section-title" id="skills-heading">Professional <span class="purple">skillset</span></h2>
          <p class="section-lead">The tools I reach for most. Grouped by where they sit in the stack.</p>
          <div class="skills-groups" aria-labelledby="skills-heading">
{chr(10).join(groups)}
          </div>

          <h2 class="section-title">Days I <span class="purple">code</span></h2>
          <div class="calendar-wrapper">
            <div class="calendar-header">
              <span>GitHub contributions \u00b7 @{SITE['github_handle']}</span>
              <a href="{SITE['github']}" target="_blank" rel="noreferrer noopener">View on GitHub {icon('external')}</a>
            </div>
            <a href="{SITE['github']}" target="_blank" rel="noreferrer noopener" class="gh-contrib-link">
              <img src="https://ghchart.rshah.org/1db954/{SITE['github_handle']}"
                   alt="GitHub contribution graph for @{SITE['github_handle']}"
                   class="gh-contrib-img" width="663" height="104" loading="lazy" decoding="async" />
            </a>
          </div>
        </div>
      </section>
'''


# ----------------------------------------------------------------------------
# View: projects
# ----------------------------------------------------------------------------

def render_project_cards(featured_only=False, lazy=False, heading="h3"):
    cards = []
    items = [p for p in PROJECTS if p["featured"]] if featured_only else PROJECTS

    for index, project in enumerate(items):
        badges = "\n".join(
            f'                    <li class="tech-badge">{t}</li>' for t in project["tech"]
        )
        links = [
            f'''                    <a href="{project['repo']}" target="_blank" rel="noreferrer noopener" class="btn btn-solid btn-sm">{icon('github')}<span>Code</span><span class="sr-only"> for {project['title']}</span></a>'''
        ]
        if project["live"]:
            links.append(
                f'''                    <a href="{project['live']}" target="_blank" rel="noreferrer noopener" class="btn btn-ghost btn-sm">{icon('external')}<span>Live site</span><span class="sr-only"> for {project['title']}</span></a>'''
            )

        loading = ' loading="lazy"' if (lazy or index > 1) else ""
        slug = project["image"]
        cards.append(f'''            <li class="project-card">
              <div class="project-img-wrapper">
                <img src="/assets/images/opt/{slug}-800.webp"
                     srcset="/assets/images/opt/{slug}-480.webp 480w, /assets/images/opt/{slug}-800.webp 800w"
                     sizes="(max-width: 700px) 92vw, (max-width: 1100px) 46vw, 360px"
                     alt="{project['alt']}" width="800" height="450"{loading} decoding="async" />
              </div>
              <div class="project-card-body">
                <p class="project-role">{project['role']}</p>
                <{heading} class="project-title">{project['title']}</{heading}>
                <p class="project-desc">{project['summary']}</p>
                <ul class="project-tech-badges">
{badges}
                </ul>
                <div class="project-btn-row">
{chr(10).join(links)}
                </div>
              </div>
            </li>''')

    return "\n".join(cards)


def render_projects():
    return f'''      <section class="project-section" aria-labelledby="projects-heading">
        <div class="container">
          <h1 class="section-title" id="projects-heading">My recent <span class="purple">works</span></h1>
          <p class="section-lead">
            Products and tools I've designed, built or helped run \u2014 two of them
            serving real users today.
          </p>

          <ul class="project-grid">
{render_project_cards(heading="h2")}
          </ul>

          <p class="section-more">
            <a href="{SITE['github']}" target="_blank" rel="noreferrer noopener" class="text-link">More on GitHub {icon('external')}</a>
          </p>
        </div>
      </section>
'''


# ----------------------------------------------------------------------------
# View: resume
# ----------------------------------------------------------------------------

def render_resume():
    experience = []
    for job in EXPERIENCE:
        points = "\n".join(f'                <li>{p}</li>' for p in job["points"])
        experience.append(f'''            <article class="cv-item">
              <div class="cv-item-header">
                <h4>{job['title']}</h4>
                <span class="cv-dates">{job['dates']}</span>
              </div>
              <p class="cv-item-sub">{job['org']} \u00b7 {job['place']}</p>
              <ul class="cv-bullet-list">
{points}
              </ul>
            </article>''')

    certs = "\n".join(
        f'              <li><strong>{org}</strong> \u2014 {what}</li>' for org, what in CERTIFICATIONS
    )
    competencies = "\n".join(
        f'            <li><strong>{area}:</strong> {what}</li>' for area, what in COMPETENCIES
    )
    achievements = "\n".join(
        f'            <li><strong>{what}</strong> \u2014 {detail}</li>' for what, detail in ACHIEVEMENTS
    )

    highlights = []
    for project in PROJECTS:
        highlights.append(f'''            <article class="cv-item">
              <h4>{project['title']}</h4>
              <p class="cv-item-sub">{' \u00b7 '.join(project['tech'])}</p>
              <p class="cv-text">{project['summary']}</p>
            </article>''')

    contact_rows = [
        ("Email", f'<a href="mailto:{SITE["email"]}">{SITE["email"]}</a>'),
        ("Phone", f'<a href="tel:{SITE["phone_href"]}">{SITE["phone_display"]}</a>'),
        ("Location", SITE["location"]),
        ("GitHub", f'<a href="{SITE["github"]}" target="_blank" rel="noreferrer noopener">{SITE["github_handle"]}</a>'),
        ("LinkedIn", f'<a href="{SITE["linkedin"]}" target="_blank" rel="noreferrer noopener">{SITE["linkedin_handle"]}</a>'),
        ("X", f'<a href="{SITE["x"]}" target="_blank" rel="noreferrer noopener">{SITE["x_handle"]}</a>'),
    ]
    contact_items = "\n".join(
        f'''              <div class="contact-item"><dt>{label}</dt><dd>{value}</dd></div>'''
        for label, value in contact_rows
    )

    actions = f'''          <div class="hero-actions hero-actions-center">
            <a href="{SITE['cv_pdf']}" class="btn btn-solid" download>{icon('pdf')}<span>Download PDF</span></a>
            <button type="button" class="btn btn-ghost" data-print-cv>{icon('print')}<span>Print</span></button>
          </div>'''

    return f'''      <section class="resume-section" aria-labelledby="resume-heading">
        <div class="container">
          <h1 class="section-title" id="resume-heading">My professional <span class="purple">CV</span></h1>
          <p class="section-lead">{SITE['tagline']}</p>

{actions}

          <div class="resume-contact-card">
            <h2 class="contact-card-title">Contact &amp; professional links</h2>
            <dl class="contact-grid">
{contact_items}
            </dl>
          </div>

          <article class="cv-viewer-container" id="printable-cv">
            <header class="cv-header">
              <h2 class="cv-name">{SITE['name']}</h2>
              <p class="cv-title">{SITE['tagline']}</p>
              <ul class="cv-contacts">
                <li>{SITE['email']}</li>
                <li>{SITE['phone_display']}</li>
                <li>{SITE['location']}</li>
                <li>github.com/{SITE['github_handle']}</li>
                <li>linkedin.com/in/{SITE['linkedin_handle']}</li>
              </ul>
            </header>

            <h3 class="cv-section-title">Professional summary</h3>
            <p class="cv-text">
              Computer Science graduate and backend developer with hands-on experience
              across full-stack development, backend engineering and quality assurance.
              I build practical, scalable products \u2014 from university marketplaces to
              e-commerce automation \u2014 in Java, Spring, JavaScript/TypeScript, React,
              Next.js, Node.js and PostgreSQL. COO and Co-Founder of Trix Mart, with a
              standing interest in AI/ML and developer tooling.
            </p>

            <h3 class="cv-section-title">Professional experience</h3>
{chr(10).join(experience)}

            <h3 class="cv-section-title">Education &amp; certifications</h3>
            <article class="cv-item">
              <div class="cv-item-header">
                <h4>B.Sc. in Computer Science</h4>
                <span class="cv-dates">Graduated Oct 2025</span>
              </div>
              <p class="cv-item-sub">Nile University of Nigeria \u00b7 Abuja, Nigeria</p>
              <ul class="cv-bullet-list">
{certs}
              </ul>
            </article>

            <h3 class="cv-section-title">Technical competencies</h3>
          <ul class="cv-bullet-list">
{competencies}
          </ul>

            <h3 class="cv-section-title">Highlighted projects</h3>
{chr(10).join(highlights)}

            <h3 class="cv-section-title">Leadership &amp; notable achievements</h3>
          <ul class="cv-bullet-list">
{achievements}
          </ul>
          </article>

{actions}
        </div>
      </section>
'''


# ----------------------------------------------------------------------------
# Page assembly
# ----------------------------------------------------------------------------

VIEWS = {
    "home": render_home,
    "about": render_about,
    "project": render_projects,
    "resume": render_resume,
}


def render_page(active):
    """One view per document.

    Each route is a real page carrying only its own content, so the four URLs
    are not near-duplicates of each other, and each ships roughly a quarter of
    the markup. Navigation between them is a normal browser navigation, made
    seamless by the cross-document view transition declared in the stylesheet.
    """
    return f'''{render_head(active)}
<body data-route="{active}">
  <canvas id="tsparticles-canvas" aria-hidden="true"></canvas>

  <div class="site-content">
{render_nav(active)}
    <main id="main" class="view" data-view="{active}">
{VIEWS[active]()}    </main>

{render_footer()}
    <button id="scroll-top-btn" class="scroll-to-top" type="button" aria-label="Scroll to top">
      {icon('arrow_up')}
    </button>
  </div>

  <script src="/assets/js/main.js" defer></script>
</body>
</html>
'''


def write(path, text):
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    print("wrote %-28s %6d bytes" % (path, len(text.encode("utf-8"))))


def render_sitemap():
    urls = "\n".join(
        '  <url><loc>%s</loc><changefreq>monthly</changefreq><priority>%s</priority></url>'
        % (canonical(route), "1.0" if route == "home" else "0.8")
        for route in PAGES
    )
    return ('<?xml version="1.0" encoding="UTF-8"?>\n'
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
            + urls + '\n</urlset>\n')


def render_robots():
    return ("User-agent: *\n"
            "Allow: /\n\n"
            "Sitemap: %s/sitemap.xml\n" % SITE["origin"])


def render_404():
    body = '''      <section class="error-section">
        <div class="container">
          <p class="error-code">404</p>
          <h1 class="section-title">This page took a wrong turn</h1>
          <p class="section-lead">The link is broken or the page has moved. Here's the way back.</p>
          <div class="hero-actions hero-actions-center">
            <a href="/" class="btn btn-solid">Back home</a>
            <a href="/project/" class="btn btn-ghost">See my work</a>
          </div>
        </div>
      </section>
'''
    head = render_head("home").replace(
        "<title>%s</title>" % PAGES["home"][1],
        "<title>Page not found \u2014 %s</title>" % SITE["short_name"],
    ).replace('<link rel="canonical"', '<meta name="robots" content="noindex" />\n  <link rel="canonical"')

    return f'''{head}
<body>
  <canvas id="tsparticles-canvas" aria-hidden="true"></canvas>
  <div class="site-content">
{render_nav("home")}
    <main id="main">
{body}    </main>
{render_footer()}
  </div>
  <script src="/assets/js/main.js" defer></script>
</body>
</html>
'''


if __name__ == "__main__":
    for route, (directory, _title, _desc) in PAGES.items():
        target = os.path.join(directory, "index.html") if directory else "index.html"
        write(target, render_page(route))

    write("404.html", render_404())
    write("sitemap.xml", render_sitemap())
    write("robots.txt", render_robots())
    print("\nDone.")
