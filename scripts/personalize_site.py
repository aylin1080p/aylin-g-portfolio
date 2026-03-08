#!/usr/bin/env python3

from __future__ import annotations

import html
import re
import shutil
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent

PROFILE_IMG = "/assets/profile-placeholder.svg"
OG_IMG = "/assets/og-aylin.svg"
FAVICON = "/assets/favicon.svg"
EMAIL = "4ylingunes@gmail.com"
LINKEDIN = "https://www.linkedin.com/in/aylin-g%C3%BCne%C5%9F-1ab99a215/"
GITHUB = "https://github.com/aylin1080p"

HOME_TITLE = "Aylin G."
HOME_DESCRIPTION = (
    "Computer engineer building end-to-end product experiences and full stack web "
    "applications from concept to launch."
)
TAGLINE = (
    "Computer engineer focused on end-to-end product development and full stack web "
    "engineering. I build modern digital products with a strong balance of usability, "
    "performance, and technical clarity."
)
SHORT_BIO = "Engineer. Developer. Solution partner."
LONG_BIO = (
    "<p>I graduated from Namik Kemal University with a degree in Computer Engineering in "
    "2022, completing my education as an honors student. That experience shaped the way I "
    "think and build: with discipline, curiosity, and a strong technical foundation.</p>"
    "<p>Technology is not something I only studied. It is something I care about deeply. "
    "I have always been drawn to the process of turning ideas into real, working products "
    "and improving them until they become clear, useful, and reliable. For me, software "
    "development is not only about code. It is about building solutions that people can "
    "actually use, trust, and grow with.</p>"
    "<p>My focus is end-to-end product development and full stack web development. I enjoy "
    "working across the entire product lifecycle, from interface decisions and frontend "
    "implementation to backend structure, application logic, and deployment-ready systems. "
    "I like bringing technical and product thinking together so that what gets built is not "
    "only functional, but purposeful.</p>"
    "<p>I also see myself as a solution partner, not just a developer. I care about "
    "ownership, detail, communication, and long-term value. Whether I am building from "
    "scratch, refining an existing platform, or exploring new ideas through side projects, "
    "I approach the work with genuine commitment and a strong enthusiasm for technology.</p>"
)


def write_asset(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")


def replace_between(text: str, start: str, end: str, replacement: str) -> str:
    start_idx = text.find(start)
    if start_idx == -1:
        raise ValueError(f"start marker not found: {start}")
    end_idx = text.find(end, start_idx)
    if end_idx == -1:
        raise ValueError(f"end marker not found: {end}")
    return text[:start_idx] + replacement + text[end_idx:]


def set_meta(text: str, title: str, description: str, og_title: str | None = None) -> str:
    og_title = og_title or title
    replacements = {
        r"<title>.*?</title>": f"<title>{html.escape(title)}</title>",
        r'<meta content="[^"]*" name="description"/>':
            f'<meta content="{html.escape(description)}" name="description"/>',
        r'<meta content="[^"]*" property="og:title"/>':
            f'<meta content="{html.escape(og_title)}" property="og:title"/>',
        r'<meta content="[^"]*" property="og:description"/>':
            f'<meta content="{html.escape(description)}" property="og:description"/>',
        r'<meta content="[^"]*" property="twitter:title"/>':
            f'<meta content="{html.escape(og_title)}" property="twitter:title"/>',
        r'<meta content="[^"]*" property="twitter:description"/>':
            f'<meta content="{html.escape(description)}" property="twitter:description"/>',
        r'<meta content="[^"]*" property="og:image"/>':
            f'<meta content="{OG_IMG}" property="og:image"/>',
        r'<meta content="[^"]*" property="twitter:image"/>':
            f'<meta content="{OG_IMG}" property="twitter:image"/>',
    }
    for pattern, replacement in replacements.items():
        text = re.sub(pattern, replacement, text, count=1, flags=re.S)
    return text


def global_replacements(text: str) -> str:
    text = text.replace("Jose Ocando", "Aylin G.")
    text = text.replace("About Jose", "About Aylin")
    text = text.replace("Brand Designer", "Computer Engineer")
    text = text.replace("Webflow Developer", "Full Stack Developer")
    text = text.replace("Designer &amp; Developer", "Engineer &amp; Developer")
    text = text.replace("Designer & Developer", "Engineer & Developer")
    text = text.replace("a.jose.ocando@gmail.com", EMAIL)
    text = text.replace("https://www.linkedin.com/in/jocando/", LINKEDIN)
    text = text.replace("/assets/external/cdn.prod.website-files.com/66245c2c8b72c9616045fa9b/6624741c5ec7146127cb1873_Jose%20Portrait%20SM.webp", PROFILE_IMG)
    text = text.replace("/assets/external/cdn.prod.website-files.com/66245c2c8b72c9616045fa9b/66253ed840f55447fc000aec_Jose%20Portrait.webp", PROFILE_IMG)
    text = text.replace("/assets/external/cdn.prod.website-files.com/66245c2c8b72c9616045fa9b/6677760d2a6f276c22d1aaa5_OG%20Image.webp", OG_IMG)
    text = re.sub(
        r'<link href="[^"]*favicon-sm[^"]*" rel="shortcut icon" type="image/x-icon"/>',
        f'<link href="{FAVICON}" rel="shortcut icon" type="image/svg+xml"/>',
        text,
        count=1,
    )
    text = re.sub(
        r'<link href="[^"]*favicon-lg[^"]*" rel="apple-touch-icon"/>',
        f'<link href="{FAVICON}" rel="apple-touch-icon"/>',
        text,
        count=1,
    )
    text = text.replace("alt=\"Jose Ocando\"", 'alt="Aylin G."')
    text = text.replace("alt=\"Portrait of Jose Ocando\"", 'alt="Portrait placeholder for Aylin G."')
    text = re.sub(
        r'<a aria-label="X \(Formerly Twitter\)".*?</a>',
        (
            f'<a aria-label="GitHub" rel="noreferrer" href="{GITHUB}" target="_blank" '
            'class="icon-box cc-social-link w-inline-block"><svg xmlns="http://www.w3.org/2000/svg" '
            'width="100%" viewBox="0 0 24 24" fill="none" class="sm-icon"><path '
            'd="M12 2C6.477 2 2 6.596 2 12.264c0 4.534 2.865 8.381 6.839 9.739.5.096.682-.223.682-.496 '
            '0-.245-.009-.894-.014-1.754-2.782.62-3.369-1.373-3.369-1.373-.455-1.187-1.11-1.503-1.11-1.503-.908-.636.069-.623.069-.623 '
            '1.004.072 1.532 1.058 1.532 1.058.892 1.567 2.341 1.115 2.91.852.091-.664.349-1.115.635-1.371-2.221-.259-4.555-1.14-4.555-5.074 '
            '0-1.121.39-2.038 1.029-2.757-.103-.26-.446-1.307.097-2.724 0 0 .84-.277 2.75 1.053A9.325 9.325 0 0 1 12 6.84c.85.004 1.705.118 '
            '2.504.346 1.909-1.33 2.748-1.053 2.748-1.053.544 1.417.202 2.464.099 2.724.64.719 1.028 1.636 1.028 2.757 0 3.944-2.338 4.812-4.566 '
            '5.066.359.32.678.95.678 1.915 0 1.381-.013 2.494-.013 2.833 0 .275.18.597.688.495A10.27 10.27 0 0 0 22 12.264C22 6.596 17.523 2 12 2Z" '
            'fill="currentColor"></path></svg></a>'
        ),
        text,
        flags=re.S,
    )
    text = text.replace("https://twitter.com/jaocando", GITHUB)
    text = text.replace("Twitter(X)", "GitHub")
    text = re.sub(
        r'"author":\s*\[\s*\{\s*"@type": "Person",\s*"name": "Aylin G\."\s*\}\s*\]',
        '"author":[{"@type":"Person","name":"Aylin G."}]',
        text,
    )
    return text


def extract_first(pattern: str, text: str) -> str:
    match = re.search(pattern, text, flags=re.S)
    if not match:
        raise ValueError(f"pattern not found: {pattern}")
    return match.group(1)


PROJECTS = [
    {
        "slug": "greenharvest",
        "title": "GreenHarvest",
        "source": ROOT / "work/greenhouse/index.html",
        "summary": "A responsive product website for an organic brand, built with reusable sections and polished front-end execution.",
        "about": (
            "GreenHarvest started as a structured front-end implementation challenge focused on translating a strong visual identity "
            "into a complete marketing site. I used it to sharpen layout systems, spacing decisions, and responsive behavior across the full page."
        ),
        "what": (
            "I built the interface in HTML, CSS, JavaScript, and Vite, organized the page into reusable partials, and paid close attention "
            "to consistency across cards, sections, and mobile breakpoints. The result is a clean brand presentation that feels product-ready."
        ),
        "role": "Frontend Developer",
        "with": "GOIT Frontend Coursework",
        "tags": ["Responsive UI", "HTML", "CSS", "JavaScript", "Vite"],
        "cta": "https://aylin1080p.github.io/greenharvest/",
        "cta_label": "Visit the website",
        "date": "Mar 6, 2026",
    },
    {
        "slug": "notebook-app",
        "title": "Notebook App",
        "source": ROOT / "work/intellicheck/index.html",
        "summary": "A full-stack product scaffold for notes and tasks, built around React, TypeScript, Supabase, and mobile-ready architecture.",
        "about": (
            "Notebook App is where I started shaping a more complete product direction instead of only a front-end surface. The goal was to define "
            "a scalable foundation for authentication, data handling, app structure, and future iOS delivery."
        ),
        "what": (
            "I set up a React and TypeScript foundation with Vite, integrated product-oriented dependencies like Supabase and React Query, "
            "and structured the repository around future backend, app-store, and mobile delivery requirements."
        ),
        "role": "Product Engineer",
        "with": "Personal R&D Project",
        "tags": ["React", "TypeScript", "Supabase", "Capacitor", "Architecture"],
        "cta": "https://github.com/aylin1080p/notebook-app",
        "cta_label": "View repository",
        "date": "Mar 8, 2026",
    },
    {
        "slug": "brand-site",
        "title": "Brand Site",
        "source": ROOT / "work/aspect/index.html",
        "summary": "A modern brand-facing website focused on hierarchy, visual rhythm, and clean front-end presentation.",
        "about": (
            "This project represents my interest in building polished brand experiences that feel intentional from the first scroll. "
            "The main objective was to create a site that communicates clearly while still feeling visually refined."
        ),
        "what": (
            "I worked on layout direction, section pacing, typography contrast, and visual hierarchy while keeping the implementation lightweight. "
            "It is a portfolio-relevant example of translating brand feeling into a tangible web experience."
        ),
        "role": "Frontend Developer & UI Implementer",
        "with": "Personal Build",
        "tags": ["Frontend", "UI Systems", "CSS", "Brand Presentation"],
        "cta": "https://github.com/aylin1080p/brand",
        "cta_label": "View repository",
        "date": "Mar 8, 2026",
    },
    {
        "slug": "webstudio",
        "title": "WebStudio",
        "source": ROOT / "work/whiteboard/index.html",
        "summary": "A structured marketing website used to strengthen semantic HTML, responsive CSS, and system-based page building.",
        "about": (
            "WebStudio was an important practice project for building a full multi-section website with clear visual order and responsive consistency. "
            "It gave me room to focus on fundamentals that matter in production work."
        ),
        "what": (
            "I implemented the layout with semantic markup, responsive section behavior, and reusable patterns for headers, cards, navigation, and content blocks. "
            "It is a good example of my ability to turn a static brief into a complete, polished interface."
        ),
        "role": "Frontend Developer",
        "with": "GOIT Frontend Coursework",
        "tags": ["Semantic HTML", "Responsive CSS", "JavaScript", "Landing Page"],
        "cta": "https://aylin1080p.github.io/Goit-markup-hw-06/",
        "cta_label": "Visit the website",
        "date": "Feb 13, 2026",
    },
    {
        "slug": "js-interaction-lab",
        "title": "JS Interaction Lab",
        "source": ROOT / "work/overflow/index.html",
        "summary": "A JavaScript-focused interface exercise centered on DOM logic, gallery behavior, and form interaction.",
        "about": (
            "This project let me focus less on large page composition and more on interaction details. It was a way to practice writing cleaner JavaScript "
            "for user-facing features and utility behavior."
        ),
        "what": (
            "I built small interaction modules, worked with gallery and form patterns, and used Vite to keep the development workflow lightweight. "
            "The result is a compact project that highlights front-end logic rather than only static layout work."
        ),
        "role": "JavaScript Developer",
        "with": "GOIT Frontend Coursework",
        "tags": ["JavaScript", "DOM", "Forms", "Gallery", "Vite"],
        "cta": "https://aylin1080p.github.io/goit-js-hw-09/",
        "cta_label": "Visit the website",
        "date": "Feb 26, 2026",
    },
]


ARTICLES = [
    {
        "slug": "building-end-to-end-digital-products",
        "source": ROOT / "blog/24-things-that-make-a-great-marketing-website/index.html",
        "date": "Mar 8, 2026",
        "title": "Building end-to-end digital products as an engineer",
        "summary": "What changes when you think beyond code and start building products from idea to delivery.",
        "bullets": [
            "Product work gets stronger when engineering decisions stay connected to user outcomes.",
            "End-to-end ownership helps you move faster because interface, logic, and delivery stay aligned.",
            "A good product engineer thinks in systems, not isolated tasks.",
            "Shipping is not the finish line. Stability, clarity, and iteration matter just as much.",
        ],
        "body": (
            "<p>I enjoy software most when it is tied to a real product. Not just a feature in isolation, and not just a technical task list, but a complete product decision: what should exist, how it should work, how it should feel, and how it should be delivered.</p>"
            "<h2>Engineering gets sharper when it stays close to the product</h2>"
            "<p>When I work end to end, I can make better decisions because I am not only thinking about implementation. I am also thinking about the person using the product, the business goal behind it, and the long-term maintainability of what gets shipped.</p>"
            "<p>That mindset changes the quality of the work. A component is no longer just a component. It becomes part of a wider system. An API is not just a route. It becomes part of a user flow that should feel reliable and understandable.</p>"
            "<h2>Ownership creates momentum</h2>"
            "<p>One of the biggest advantages of end-to-end product work is momentum. When one person can understand the frontend, the backend, the structure of the data, and the deployment path, it becomes easier to keep moving without losing coherence.</p>"
            "<p>That does not mean doing everything alone forever. It means being able to connect the pieces well enough to move the product forward with clarity.</p>"
            "<h2>I think in systems first</h2>"
            "<p>I like to build with systems in mind: reusable sections, consistent interaction patterns, clear data models, and architecture that does not fight the product. This way of thinking helps products grow more cleanly over time.</p>"
            "<p>It also creates better collaboration. Even when a project becomes larger, system thinking makes it easier for other people to step in, understand the structure, and continue building with confidence.</p>"
            "<h2>Shipping is only one part of the work</h2>"
            "<p>I care about launching, but I care just as much about what happens after launch. Does the product hold up? Is it understandable? Can it be improved without friction? Does it still feel intentional after the first version?</p>"
            "<p>That is the part of engineering I value most: creating products that are not only built, but built with enough care to last.</p>"
        ),
        "tags": ["Product Engineering", "Full Stack", "Architecture"],
        "drafts": [
            "How I scope a product before writing code",
            "What makes a frontend feel production-ready",
            "Balancing speed and maintainability in client work",
        ],
        "pullquotes": [
            "The strongest engineering decisions are the ones that still make sense when you zoom out to the product level.",
            "End-to-end ownership is less about control and more about keeping the product coherent while it grows.",
        ],
    },
    {
        "slug": "how-i-approach-full-stack-web-development",
        "source": ROOT / "blog/my-approach-to-creative-direction-for-the-web/index.html",
        "date": "Mar 8, 2026",
        "title": "How I approach full stack web development",
        "summary": "My working model for building modern web experiences that stay fast, clear, and scalable.",
        "bullets": [
            "I start with the product goal, then shape the stack around it.",
            "Frontend quality matters because it is the product layer people feel first.",
            "Backend structure should support clarity, not only complexity.",
            "Good delivery means thinking about implementation, maintainability, and handoff at the same time.",
        ],
        "body": (
            "<p>My approach to full stack web development is grounded in balance. I want interfaces to feel polished, but I also want the codebase under them to stay stable. I want backend logic to be flexible, but not overbuilt. I want fast progress, but not at the expense of long-term clarity.</p>"
            "<h2>I start with the job the product needs to do</h2>"
            "<p>I do not like choosing technology in a vacuum. The right structure depends on what the product actually needs: content-heavy pages, authenticated workflows, data-heavy dashboards, or interactive experiences with more client-side behavior.</p>"
            "<p>Once the product direction is clear, the stack decisions become easier and more honest.</p>"
            "<h2>Frontend work should feel intentional</h2>"
            "<p>I care a lot about the quality of the frontend because it is the layer that users experience directly. Good spacing, visual rhythm, responsive behavior, accessible interaction, and performance all change how credible a product feels.</p>"
            "<p>Even a technically solid product can feel unfinished if the frontend lacks that level of attention.</p>"
            "<h2>Backend decisions should reduce friction</h2>"
            "<p>For me, backend work is not about making something look complex. It is about making the product easier to maintain and easier to trust. That means clear API boundaries, sensible data flow, and a structure that supports future changes without unnecessary chaos.</p>"
            "<h2>I value build quality and delivery readiness</h2>"
            "<p>I like projects where the final result is not only implemented, but genuinely ready to move forward. That includes repository structure, environment setup, deployment thinking, and enough technical clarity for the next iteration to happen without friction.</p>"
            "<p>That is what full stack work means to me: not touching every layer just because I can, but connecting them well enough that the final product feels complete.</p>"
        ),
        "tags": ["Frontend", "Backend", "Web Development"],
        "drafts": [
            "What I look for in a scalable project structure",
            "Design detail that improves developer output",
            "Why product thinking improves engineering work",
        ],
        "pullquotes": [
            "A good stack is not the one with the most tools. It is the one that supports the product clearly.",
            "Full stack work becomes valuable when the layers of a product reinforce each other instead of competing for attention.",
        ],
    },
]


def project_assets(source_path: Path) -> dict[str, str]:
    text = source_path.read_text(encoding="utf-8", errors="ignore")
    return {
        "hero": extract_first(r'<figure class="container"><div class="w-embed"><img class="transition-img border-radius-xl" loading="eager" src="([^"]+)"', text),
        "thumb": extract_first(r'<a id="[^"]+" aria-label="[^"]+" [^>]*class="work-thumbnail w-inline-block"><img src="([^"]+)"', text),
    }


def project_card(project: dict[str, str], image: str) -> str:
    tags = "".join(
        f'<div role="listitem" class="u-flex-no-shrink w-dyn-item"><div class="label-tag">{html.escape(tag)}</div></div>'
        for tag in project["tags"]
    )
    slug = project["slug"]
    title = html.escape(project["title"])
    return (
        f'<div role="listitem" class="swiper-slide is-work w-dyn-item"><a id="{slug}" aria-label="{title}" '
        f'data-w-id="872df808-8396-69fe-20b7-6daf3d4365f9" href="/work/{slug}" class="work-thumbnail w-inline-block">'
        f'<img src="{image}" loading="lazy" alt="{title}" sizes="75vw" class="u-img-cover"/>'
        '<div data-w-id="872df808-8396-69fe-20b7-6daf3d4365fb" class="card-hover"><div class="card-icon-move">'
        '<div shadow="sm" data-w-id="872df808-8396-69fe-20b7-6daf3d4365fd" class="card-icon-outer"><div class="btn-arrow w-embed">'
        '<svg width="16" height="16" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg">'
        '<path d="M0 8H14M14 8L9 3M14 8L9 13" stroke="currentColor" stroke-width="1.5"/></svg>'
        '</div></div></div></div></a><div aria-hidden="true" class="card-content"><h3 class="text-xl">'
        f'{title}</h3><div class="w-dyn-list"><div role="list" class="categories-list w-dyn-items">{tags}'
        '</div></div></div></div>'
    )


def featured_block(project: dict[str, str], image: str) -> str:
    title = html.escape(project["title"])
    return (
        '<div role="listitem" class="feature-block w-dyn-item"><div class="feature-block-inner"><div class="feature-block__content">'
        f'<div><h2 class="text-5xl u-mb-0">{title}</h2></div>'
        f'<div><div class="eyebrow u-text-midgray">From the case study</div><p class="text-lg">{html.escape(project["summary"])}</p></div>'
        f'<div class="button-group"><a href="/work/{project["slug"]}" class="btn animated-btn w-inline-block"><div class="btn-bg"></div>'
        '<div class="btn-text">Read Case Study</div><div class="arrow-wrap"><div class="btn-arrow w-embed">'
        '<svg width="16" height="16" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg">'
        '<path d="M0 8H14M14 8L9 3M14 8L9 13" stroke="currentColor" stroke-width="1.5"/></svg>'
        '</div></div></a></div></div>'
        f'<a parent-animate="parent" href="/work/{project["slug"]}" class="feature-img-wrap w-inline-block"><img src="{image}" loading="lazy" alt="{title}" class="u-img-cover"/></a>'
        '</div></div>'
    )


def work_section(projects: list[dict[str, str]], assets: dict[str, dict[str, str]]) -> str:
    count_items = "".join(f'<div role="listitem" class="w-dyn-item"><div>{html.escape(p["title"])}</div></div>' for p in projects)
    cards = "".join(project_card(p, assets[p["slug"]]["thumb"]) for p in projects)
    return (
        '<section id="work" class="cards-section"><div class="container"><div class="v-stack cc-center cc-lg">'
        '<div class="superscript-wrap"><h2 class="u-mb-0">Selected work</h2><div fs-countitems-element="value" class="eyebrow">5</div>'
        f'<div class="u-d-none"><div class="w-dyn-list"><div fs-countitems-element="list" role="list" class="w-dyn-items">{count_items}</div></div></div></div>'
        f'<div id="work-slider" class="swiper is-work w-dyn-list"><div role="list" class="swiper-wrapper is-work w-dyn-items">{cards}</div>'
        '<div class="work-controls"><button id="work-prev" class="btn cc-previous"><div class="btn-arrow w-embed">'
        '<svg width="16" height="16" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg">'
        '<path d="M16 8H2M2 8L7 3M2 8L7 13" stroke="currentColor" stroke-width="1.5"/></svg>'
        '</div></button><button id="work-next" class="btn cc-next"><div class="btn-arrow w-embed">'
        '<svg width="16" height="16" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg">'
        '<path d="M0 8H14M14 8L9 3M14 8L9 13" stroke="currentColor" stroke-width="1.5"/></svg>'
        '</div></button></div></div></div></div></section>'
    )


def home_work_section(projects: list[dict[str, str]], assets: dict[str, dict[str, str]]) -> str:
    nav_items = []
    slides = []
    for index, project in enumerate(projects, start=1):
        title = html.escape(project["title"])
        meta = " • ".join(project["tags"][:3])
        nav_items.append(
            f'<button class="selected-work-item{" is-active" if index == 1 else ""}" type="button" '
            f'data-selected-work-trigger="{index - 1}" aria-pressed="{"true" if index == 1 else "false"}">'
            f'<span class="selected-work-kicker">{index:02d}</span>'
            f'<span class="selected-work-copy"><span class="selected-work-title">{title}</span>'
            f'<span class="selected-work-meta">{html.escape(meta)}</span>'
            '<span class="selected-work-hint">Open case study</span></span></button>'
        )
        slides.append(
            f'<article class="selected-work-slide" data-selected-work-slide="{index - 1}">'
            '<div class="selected-work-browser">'
            '<div class="selected-work-dots"><span></span><span></span><span></span></div>'
            f'<div class="selected-work-url">{title}</div></div>'
            f'<a href="/work/{project["slug"]}" class="selected-work-visual">'
            f'<img src="{assets[project["slug"]]["hero"]}" loading="lazy" alt="{title}" class="selected-work-image"/>'
            '<div class="selected-work-overlay"></div>'
            f'<div class="selected-work-caption"><div class="selected-work-caption-inner"><p class="selected-work-caption-title">{title}</p>'
            f'<p class="selected-work-caption-text">{html.escape(project["summary"])}</p>'
            '<span class="selected-work-caption-link">Read case study</span></div></div></a></article>'
        )
    return (
        '<section id="work" class="cards-section selected-work-shell"><div class="container"><div class="v-stack cc-center cc-lg">'
        '<div class="superscript-wrap"><h2 class="u-mb-0">Selected work</h2><div class="eyebrow">Slide the display or use the list</div></div>'
        '<div class="selected-work-grid" data-selected-work-root><div class="selected-work-nav">'
        f'{"".join(nav_items)}</div><div class="selected-work-stage"><div class="selected-work-monitor"><div class="selected-work-frame">'
        '<div class="selected-work-track" data-selected-work-track>'
        f'{"".join(slides)}</div></div><div class="selected-work-stand"></div><div class="selected-work-base"></div></div></div></div></div></div></section>'
    )


def blog_card(article: dict[str, str]) -> str:
    title = html.escape(article["title"])
    summary = html.escape(article["summary"])
    return (
        '<div parent-animate="parent" role="listitem" class="blog-item w-dyn-item"><div class="v-stack cc-xs">'
        f'<div><div class="eyebrow">{article["date"]}</div><h3 class="text-xl">{title}</h3></div>'
        f'<div><p class="text-lg u-line-clamp">{summary}</p></div><div><div class="u-d-inline-block"><div class="eyebrow parent-animated-underscore">Read</div></div></div></div>'
        f'<a href="/blog/{article["slug"]}" class="u-link-cover w-inline-block"><div class="u-sr-only">{title}</div></a></div>'
    )


def make_homepage(text: str, assets: dict[str, dict[str, str]]) -> str:
    hero = (
        '<div class="header-inner"><div class="container"><div class="row row-align-end row-justify-center"><div class="col col-lg-4 col-md-10 col-sm-12">'
        '<div><div class="v-stack cc-lg"><h1 class="h1-name">Aylin G.</h1><div><p class="text-3xl u-text-balance">'
        f'{html.escape(TAGLINE)}</p><div class="profile-row cc-home-hero"><div shadow="sm" class="pfp-img-wrap"><img src="{PROFILE_IMG}" loading="lazy" alt="Aylin G." class="u-img-cover"/></div>'
        '<div class="profile-row-meta"><div class="input-label">Computer Engineer</div><div class="input-label">Full Stack Developer</div></div></div></div></div></div></div>'
        '<div class="col col-lg-1 col-md-12"></div><div class="col col-lg-3 col-md-10 col-sm-12"><div><div class="input-label u-mb-lg">Where you can start</div>'
        '<ul role="list" class="icon-link-list">'
        '<li class="icon-link-item"><a href="/about" class="icon-link w-inline-block"><div class="icon-box"><svg xmlns="http://www.w3.org/2000/svg" width="100%" viewBox="0 0 16 16" fill="none" class="sm-icon"><circle cx="8" cy="4" r="3" stroke="currentColor" stroke-width="1.5"></circle><path d="M2 15C2 13.4087 2.63214 11.8826 3.75736 10.7574C4.88258 9.63214 6.4087 9 8 9C9.59129 9 11.1174 9.63214 12.2426 10.7574C13.3679 11.8826 14 13.4087 14 15" stroke="currentColor" stroke-width="1.5"></path></svg></div><div>Read my background and approach</div></a></li>'
        '<li class="icon-link-item"><a href="/about#work-history" class="icon-link w-inline-block"><div class="icon-box"><svg xmlns="http://www.w3.org/2000/svg" width="100%" viewBox="0 0 16 16" fill="none" class="sm-icon"><rect x="2" y="1" width="12" height="14" rx="2" stroke="currentColor" stroke-width="1.5"></rect><line x1="4" y1="4.75" x2="9" y2="4.75" stroke="currentColor" stroke-width="1.5"></line><line x1="4" y1="7.75" x2="12" y2="7.75" stroke="currentColor" stroke-width="1.5"></line><line x1="4" y1="10.75" x2="12" y2="10.75" stroke="currentColor" stroke-width="1.5"></line></svg></div><div>Explore my experience</div></a></li>'
        '<li class="icon-link-item"><a href="#featured-work" class="icon-link w-inline-block"><div class="icon-box"><svg xmlns="http://www.w3.org/2000/svg" width="100%" viewBox="0 0 16 16" fill="none" class="sm-icon"><path d="M3 3C3 1.89543 3.89543 1 5 1H11C12.1046 1 13 1.89543 13 3V14.0397C13 14.4442 12.5447 14.6813 12.2133 14.4493L8.28673 11.7007C8.11457 11.5802 7.88543 11.5802 7.71327 11.7007L3.78673 14.4493C3.45534 14.6813 3 14.4442 3 14.0397V3Z" stroke="currentColor" stroke-width="1.5"></path></svg></div><div>See featured product case studies</div></a></li>'
        f'<li class="icon-link-item"><a href="/blog/{ARTICLES[0]["slug"]}" class="icon-link w-inline-block"><div class="icon-box"><svg xmlns="http://www.w3.org/2000/svg" width="100%" viewBox="0 0 17 16" fill="none" class="sm-icon"><path d="M13.8891 6.85354L15.1317 5.6109C15.9128 4.82985 15.9128 3.56352 15.1317 2.78247L13.7175 1.36825C12.9364 0.587206 11.6701 0.587205 10.8891 1.36825L9.64643 2.6109" stroke="currentColor" stroke-width="1.5"></path><path d="M14.0104 6.7322L9.76776 2.48956L2.40033 9.85699C2.32383 9.93349 2.27421 10.0327 2.25891 10.1398L1.66965 14.2646C1.62251 14.5946 1.90536 14.8775 2.23534 14.8303L6.36013 14.2411C6.46723 14.2258 6.56647 14.1761 6.64297 14.0996L14.0104 6.7322Z" stroke="currentColor" stroke-width="1.5"></path></svg></div><div>Read an engineering note</div></a></li>'
        '</ul></div></div></div></div></div></header><main id="main" class="page-main">'
    )
    featured_projects = PROJECTS[:4]
    featured = (
        '<section id="featured-work" class="u-pt-0"><div class="container cc-wide"><div class="hr-intro"><div class="eyebrow u-mb-0">Featured Work</div><hr class="hr"/><div class="eyebrow u-mb-0">Selected case studies</div></div>'
        f'<div class="w-dyn-list"><div role="list" class="featured-list w-dyn-items">{"".join(featured_block(p, assets[p["slug"]]["hero"]) for p in featured_projects)}</div></div></div></section>'
    )
    blog = (
        '<section id="blog"><div class="container"><div class="row row-justify-center"><div class="col col-lg-3 col-md-10 col-sm-12"><div class="blog-title-block"><div><div class="superscript-wrap cc-blog"><h2 class="u-mb-0">Writing</h2><div class="icon-box"><svg xmlns="http://www.w3.org/2000/svg" width="100%" viewBox="0 0 17 16" fill="none" class="sm-icon"><path d="M13.8891 6.85354L15.1317 5.6109C15.9128 4.82985 15.9128 3.56352 15.1317 2.78247L13.7175 1.36825C12.9364 0.587206 11.6701 0.587205 10.8891 1.36825L9.64643 2.6109" stroke="currentColor" stroke-width="1.5"></path><path d="M14.0104 6.7322L9.76776 2.48956L2.40033 9.85699C2.32383 9.93349 2.27421 10.0327 2.25891 10.1398L1.66965 14.2646C1.62251 14.5946 1.90536 14.8775 2.23534 14.8303L6.36013 14.2411C6.46723 14.2258 6.56647 14.1761 6.64297 14.0996L14.0104 6.7322Z" stroke="currentColor" stroke-width="1.5"></path></svg></div></div></div><div class="u-d-tablet-none"><div><div class="input-label u-mb-xs">In my drafts</div><ul role="list" class="icon-link-list cc-bordered"><li class="icon-link-item"><div class="icon-link cc-static"><svg xmlns="http://www.w3.org/2000/svg" width="100%" viewBox="0 0 16 16" fill="none" class="sm-icon"><path d="M4.4 11.6L6.50896 3.16417C6.68 2.47998 7.29475 2 8 2V2C8.70525 2 9.32 2.47998 9.49104 3.16417L11.6 11.6M4.4 11.6H2V14H14V11.6H11.6M4.4 11.6H11.6" stroke="currentColor" stroke-width="1.5"></path><line x1="6" y1="7.25" x2="10" y2="7.25" stroke="currentColor" stroke-width="1.5"></line></svg><div>Shipping fast without losing structure</div></div></li><li class="icon-link-item"><div class="icon-link cc-static"><svg xmlns="http://www.w3.org/2000/svg" width="100%" viewBox="0 0 16 16" fill="none" class="sm-icon"><path d="M4.4 11.6L6.50896 3.16417C6.68 2.47998 7.29475 2 8 2V2C8.70525 2 9.32 2.47998 9.49104 3.16417L11.6 11.6M4.4 11.6H2V14H14V11.6H11.6M4.4 11.6H11.6" stroke="currentColor" stroke-width="1.5"></path><line x1="6" y1="7.25" x2="10" y2="7.25" stroke="currentColor" stroke-width="1.5"></line></svg><div>Designing clean developer workflows</div></div></li><li class="icon-link-item"><div class="icon-link cc-static"><svg xmlns="http://www.w3.org/2000/svg" width="100%" viewBox="0 0 16 16" fill="none" class="sm-icon"><path d="M4.4 11.6L6.50896 3.16417C6.68 2.47998 7.29475 2 8 2V2C8.70525 2 9.32 2.47998 9.49104 3.16417L11.6 11.6M4.4 11.6H2V14H14V11.6H11.6M4.4 11.6H11.6" stroke="currentColor" stroke-width="1.5"></path><line x1="6" y1="7.25" x2="10" y2="7.25" stroke="currentColor" stroke-width="1.5"></line></svg><div>Structuring interfaces for scale</div></div></li></ul></div></div></div></div>'
        '<div class="col col-lg-1 col-md-12"></div><div class="col col-lg-6 col-md-10 col-sm-12"><div class="v-stack cc-sm">'
        + "".join(blog_card(article) for article in ARTICLES)
        + '</div></div></div></div></section>'
    )
    text = replace_between(text, '<div class="header-inner">', '<section id="featured-work"', hero)
    text = replace_between(text, '<section id="featured-work"', '<section id="work"', featured)
    text = replace_between(text, '<section id="work"', '<section id="blog"', home_work_section(PROJECTS, assets))
    text = replace_between(text, '<section id="blog"', '<footer class="footer">', blog)
    text = set_meta(text, "Aylin G. | Full Stack Product Engineer", HOME_DESCRIPTION, "Aylin G.")
    return text


def make_about() -> str:
    return (
        '<main class="page-main"><section class="u-pt-0"><div class="container"><div class="row row-justify-center"><div class="col col-lg-5 col-md-10 col-sm-12"><div class="v-stack cc-sm"><h1 class="text-xl u-mb-0">About</h1><div class="rich-text text-3xl u-mb-0 w-richtext">'
        f'{LONG_BIO}</div></div></div><div class="col col-lg-1 col-md-12"></div><div class="col col-lg-2 col-md-10 col-sm-12"><div class="about-sidebar"><div class="v-stack cc-sm"><p class="text-xl u-mb-0">Get to know me</p><ul role="list" class="icon-link-list"><li class="icon-link-item"><a href="#fun-facts" class="icon-link w-inline-block"><div class="icon-box"><svg xmlns="http://www.w3.org/2000/svg" width="100%" viewBox="0 0 16 16" fill="none" class="sm-icon"><circle cx="8" cy="4" r="3" stroke="currentColor" stroke-width="1.5"></circle><path d="M2 15C2 13.4087 2.63214 11.8826 3.75736 10.7574C4.88258 9.63214 6.4087 9 8 9C9.59129 9 11.1174 9.63214 12.2426 10.7574C13.3679 11.8826 14 13.4087 14 15" stroke="currentColor" stroke-width="1.5"></path></svg></div><div>Core Facts</div></a></li><li class="icon-link-item"><a href="#skills" class="icon-link w-inline-block"><div class="icon-box"><svg xmlns="http://www.w3.org/2000/svg" width="100%" viewBox="0 0 16 16" fill="none" class="sm-icon"><path d="M9 6.00003C9.55229 5.44775 10.4477 5.44775 11 6.00003V6.00003C11.5523 6.55232 11.5523 7.44775 11 8.00003L10 9.00003L8 7.00003L9 6.00003Z" stroke="currentColor" stroke-width="1.5"></path><path d="M8.00002 7.00002L9.99998 9.00005L3.99958 14.5719C3.44299 15.0887 2.57623 15.0689 2.0438 14.5272V14.5272C1.49047 13.9643 1.51009 13.0559 2.0872 12.5174L8.00002 7.00002Z" stroke="currentColor" stroke-width="1.5"></path><line x1="14.3148" y1="2.34054" x2="12.1934" y2="4.46186" stroke="currentColor" stroke-width="1.5"></line><line x1="15.6089" y1="9.17015" x2="12.7111" y2="8.3937" stroke="currentColor" stroke-width="1.5"></line><line x1="7.48519" y1="1.04646" x2="8.26164" y2="3.94423" stroke="currentColor" stroke-width="1.5"></line></svg></div><div>Skills</div></a></li><li class="icon-link-item"><a href="#work-history" class="icon-link w-inline-block"><div class="icon-box"><svg xmlns="http://www.w3.org/2000/svg" width="100%" viewBox="0 0 16 16" fill="none" class="sm-icon"><rect x="2" y="1" width="12" height="14" rx="2" stroke="currentColor" stroke-width="1.5"></rect><line x1="4" y1="4.75" x2="9" y2="4.75" stroke="currentColor" stroke-width="1.5"></line><line x1="4" y1="7.75" x2="12" y2="7.75" stroke="currentColor" stroke-width="1.5"></line><line x1="4" y1="10.75" x2="12" y2="10.75" stroke="currentColor" stroke-width="1.5"></line></svg></div><div>Experience</div></a></li><li class="icon-link-item"><a href="#recognition" class="icon-link w-inline-block"><div class="icon-box"><svg xmlns="http://www.w3.org/2000/svg" width="100%" viewBox="0 0 16 17" fill="none" class="sm-icon"><path d="M4 3C4 1.89543 4.89543 1 6 1H10C11.1046 1 12 1.89543 12 3V7C12 8.10457 11.1046 9 10 9H9V11.6415C9 12.3311 9.35524 12.972 9.94 13.3375L11.7354 14.4596C11.9 14.5625 12 14.7429 12 14.937V14.937C12 15.2479 11.7479 15.5 11.437 15.5H4.56297C4.25205 15.5 4 15.2479 4 14.937V14.937C4 14.7429 4.1 14.5625 4.2646 14.4596L6.06 13.3375C6.64476 12.972 7 12.3311 7 11.6415V9H6C4.89543 9 4 8.10457 4 7V3Z" stroke="currentColor" stroke-width="1.5"></path><path d="M12 2C12.7956 2 13.5587 2.31607 14.1213 2.87868C14.6839 3.44129 15 4.20435 15 5C15 5.79565 14.6839 6.55871 14.1213 7.12132C13.5587 7.68393 12.7956 8 12 8" stroke="currentColor" stroke-width="1.5"></path><path d="M4 8C3.20435 8 2.44129 7.68393 1.87868 7.12132C1.31607 6.55871 1 5.79565 1 5C1 4.20435 1.31607 3.44129 1.87868 2.87868C2.44129 2.31607 3.20435 2 4 2" stroke="currentColor" stroke-width="1.5"></path></svg></div><div>Links</div></a></li></ul></div><div class="about-img"><img src="/assets/profile-placeholder.svg" loading="lazy" alt="Profile placeholder for Aylin G." class="u-img-cover"/></div></div></div></div></div></section>'
        '<section id="fun-facts"><div class="container"><div class="row row-justify-center"><div class="col col-lg-8 col-md-10 col-sm-12"><div class="v-stack"><div><h2 class="text-5xl">Core Facts</h2><div class="input-label">Updated Mar 8, 2026</div></div><div class="grid__2-col"><div><div class="fact-img-wrap"><div shadow="md" class="fact-img"><img src="/assets/profile-placeholder.svg" loading="lazy" alt="Profile placeholder" class="u-img-cover"/></div><div class="label-tag cc-favorite">Based In</div></div><div><h3 class="text-xl u-mb-2xs">Netherlands</h3><p class="text-sm u-mb-0">Remote-first collaboration</p></div></div><div><div class="fact-img-wrap"><div shadow="md" class="fact-img cc-sq"><img src="/assets/profile-placeholder.svg" loading="lazy" alt="Profile placeholder" class="u-img-cover"/></div><div class="label-tag cc-favorite">Degree</div></div><div><h3 class="text-xl u-mb-2xs">B.S. in Computer Engineering</h3><p class="text-sm u-mb-0">Honors graduate, Namik Kemal University, 2022</p></div></div><div><div class="fact-img-wrap"><img src="/assets/profile-placeholder.svg" loading="lazy" alt="Profile placeholder" class="u-img-cover"/><div class="label-tag cc-favorite">Focus</div></div><div><h3 class="text-xl u-mb-2xs">End-to-end product building</h3><p class="text-sm u-mb-0">From interface to logic to delivery</p></div></div><div><div class="fact-img-wrap"><img src="/assets/profile-placeholder.svg" loading="lazy" alt="Profile placeholder" class="u-img-cover"/><div class="label-tag cc-favorite">Mindset</div></div><div><h3 class="text-xl u-mb-2xs">Engineer. Developer. Solution partner.</h3><p class="text-sm u-mb-0">I care about clarity, ownership, and momentum.</p></div></div></div></div></div></div></div></section>'
        '<section id="skills"><div class="container"><div class="row row-justify-center"><div class="col col-lg-8 col-md-10 col-sm-12"><div class="v-stack"><h2 class="text-5xl u-mb-0">Skills</h2><div class="grid__2-col"><div class="skill-block"><div class="icon-box u-text-darkgray"><svg xmlns="http://www.w3.org/2000/svg" width="100%" viewBox="0 0 16 16" fill="none" class="sm-icon"><path d="M4 3C4 1.89543 4.89543 1 6 1H13C14.1046 1 15 1.89543 15 3V9C15 10.1046 14.1046 11 13 11H6C4.89543 11 4 10.1046 4 9V3Z" stroke="currentColor" stroke-width="1.5"></path><path d="M4 4H3C1.89543 4 1 4.89543 1 6V12C1 13.1046 1.89543 14 3 14H10C11.1046 14 12 13.1046 12 12V11" stroke="currentColor" stroke-width="1.5"></path><path d="M4 4L15 4" stroke="currentColor" stroke-width="1.5"></path></svg></div><div><h3 class="text-xl">End-to-End Product Development</h3><div class="w-richtext"><p>I like owning the full path from concept to working product. That means shaping interfaces, structuring code, planning delivery, and making sure the final experience feels coherent.</p></div></div></div><div class="skill-block"><div class="icon-box u-text-darkgray"><svg xmlns="http://www.w3.org/2000/svg" width="100%" viewBox="0 0 16 16" fill="none" class="sm-icon"><rect x="1" y="2.5" width="14" height="11" rx="2" stroke="currentColor" stroke-width="1.5"></rect><circle cx="5" cy="6.5" r="2" stroke="currentColor" stroke-width="1.5"></circle></svg></div><div><h3 class="text-xl">Frontend Engineering</h3><div class="w-richtext"><p>I focus on responsive layouts, component thinking, visual hierarchy, and clean interaction design. I care about frontends that feel sharp, fast, and production-ready.</p></div></div></div><div class="skill-block"><div class="icon-box u-text-darkgray"><svg xmlns="http://www.w3.org/2000/svg" width="100%" viewBox="0 0 16 16" fill="none" class="sm-icon"><path d="M3.98005 6.01995L5.91421 4.08579C6.28929 3.71071 6.79799 3.5 7.32843 3.5H8.67157C9.20201 3.5 9.71071 3.71071 10.0858 4.08579L12.0199 6.01995C12.6095 6.60946 12.7715 7.50281 12.4265 8.26177L9.82073 13.9944C9.11019 15.5576 6.88981 15.5576 6.17927 13.9944L3.57353 8.26177C3.22855 7.50281 3.39054 6.60946 3.98005 6.01995Z" stroke="currentColor" stroke-width="1.5"></path><path d="M8 9C8.82843 9 9.5 8.32843 9.5 7.5C9.5 6.67157 8.82843 6 8 6C7.17157 6 6.5 6.67157 6.5 7.5C6.5 8.32843 7.17157 9 8 9ZM8 9V15" stroke="currentColor" stroke-width="1.5"></path><path d="M3 2.25C3 1.55964 3.55964 1 4.25 1H11.75C12.4404 1 13 1.55964 13 2.25V2.25C13 2.94036 12.4404 3.5 11.75 3.5H4.25C3.55964 3.5 3 2.94036 3 2.25V2.25Z" stroke="currentColor" stroke-width="1.5"></path></svg></div><div><h3 class="text-xl">Backend and API Development</h3><div class="w-richtext"><p>I work comfortably with application structure, data flow, and API thinking. I aim for backend decisions that keep products maintainable instead of unnecessarily complex.</p></div></div></div><div class="skill-block"><div class="icon-box u-text-darkgray"><svg xmlns="http://www.w3.org/2000/svg" width="100%" viewBox="0 0 16 16" fill="none" class="sm-icon"><path fill-rule="evenodd" clip-rule="evenodd" d="M14.5 4L10.6663 12H7.07275L8.6709 8.68148H8.597C7.28522 10.5185 5.30831 11.7235 2.5 12V8.73086C2.5 8.73086 4.30139 8.62222 5.3545 7.42716H2.5V4H5.70554V6.82469H5.77945L7.09122 4H9.52079V6.80494H9.59469L10.9434 4H14.5Z" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round"></path></svg></div><div><h3 class="text-xl">Stack and Delivery</h3><div class="w-richtext"><p>My working stack includes Node.js, JavaScript, TypeScript, HTML, CSS, Vite, React, Next.js, Git, GitHub, responsive UI implementation, and modern web tooling for product delivery.</p></div></div></div></div><div><div class="capabilities-container"><h2 class="text-xl">All Capabilities</h2><div class="w-dyn-list"><div role="list" class="capabilities-list w-dyn-items"><div role="listitem" class="w-dyn-item"><div class="label-tag">Node.js</div></div><div role="listitem" class="w-dyn-item"><div class="label-tag">JavaScript</div></div><div role="listitem" class="w-dyn-item"><div class="label-tag">TypeScript</div></div><div role="listitem" class="w-dyn-item"><div class="label-tag">HTML</div></div><div role="listitem" class="w-dyn-item"><div class="label-tag">CSS</div></div><div role="listitem" class="w-dyn-item"><div class="label-tag">Vite</div></div><div role="listitem" class="w-dyn-item"><div class="label-tag">React</div></div><div role="listitem" class="w-dyn-item"><div class="label-tag">Next.js</div></div><div role="listitem" class="w-dyn-item"><div class="label-tag">REST APIs</div></div><div role="listitem" class="w-dyn-item"><div class="label-tag">Responsive Design</div></div><div role="listitem" class="w-dyn-item"><div class="label-tag">Frontend Development</div></div><div role="listitem" class="w-dyn-item"><div class="label-tag">Backend Development</div></div><div role="listitem" class="w-dyn-item"><div class="label-tag">Full Stack Product Development</div></div><div role="listitem" class="w-dyn-item"><div class="label-tag">Git</div></div><div role="listitem" class="w-dyn-item"><div class="label-tag">GitHub</div></div></div></div></div></div></div></div></div></div></section>'
        '<section id="work-history"><div class="container"><div class="row row-justify-center"><div class="col col-lg-8 col-md-10 col-sm-12"><div class="v-stack"><h2 class="text-5xl u-mb-0">Work history</h2><ul role="list" class="history-list"><li class="history-list-item"><div class="work-history-inner cc-top"><div class="history-flex"><h2 class="text-xl u-mb-0">Independent Web Projects</h2></div><div class="u-d-tablet-none"></div><div class="history-flex"><div class="label-tag">Current</div><div class="input-label">2025 - Present</div></div></div><div class="work-history-inner"><div class="history-flex cc-vertical"><div class="text-sm u-mb-0">Full Stack Developer</div></div><div class="u-d-tablet-none"></div><div class="history-flex"><div class="rich-text u-text-balance w-richtext"><p>I build portfolio projects, product experiments, and front-end implementations that help me sharpen both technical execution and product thinking across the stack.</p></div></div></div></li><li class="history-list-item"><div class="work-history-inner cc-top"><div class="history-flex"><h2 class="text-xl u-mb-0">Başakşehir Living Lab</h2></div><div class="u-d-tablet-none"></div><div class="history-flex"><div class="input-label">University period</div></div></div><div class="work-history-inner"><div class="history-flex cc-vertical"><div class="text-sm u-mb-0">Intern</div></div><div class="u-d-tablet-none"></div><div class="history-flex"><div class="rich-text u-text-balance w-richtext"><p>I completed internship work that strengthened my understanding of applied software development, practical problem-solving, and collaboration in technology-oriented environments.</p></div></div></div></li><li class="history-list-item"><div class="work-history-inner cc-top"><div class="history-flex"><h2 class="text-xl u-mb-0">TÜRKSAT</h2></div><div class="u-d-tablet-none"></div><div class="history-flex"><div class="input-label">University period</div></div></div><div class="work-history-inner"><div class="history-flex cc-vertical"><div class="text-sm u-mb-0">Intern</div></div><div class="u-d-tablet-none"></div><div class="history-flex"><div class="rich-text u-text-balance w-richtext"><p>My internship experience at TÜRKSAT gave me exposure to professional software environments and helped deepen my perspective on engineering discipline and real-world implementation.</p></div></div></div></li><li class="history-list-item"><div class="work-history-inner cc-top"><div class="history-flex"><h2 class="text-xl u-mb-0">Namik Kemal University</h2></div><div class="u-d-tablet-none"></div><div class="history-flex"><div class="input-label">Graduated 2022</div></div></div><div class="work-history-inner"><div class="history-flex cc-vertical"><div class="text-sm u-mb-0">B.S. in Computer Engineering</div><div class="text-sm u-mb-0">Honors Student</div></div><div class="u-d-tablet-none"></div><div class="history-flex"><div class="rich-text u-text-balance w-richtext"><p>I completed my degree with honors, building a strong foundation in engineering thinking while developing a long-term commitment to product building and modern web technologies.</p></div></div></div></li></ul></div></div></div></div></section>'
        '<section id="recognition"><div class="container"><div class="row row-justify-center"><div class="col col-lg-8 col-md-10 col-sm-12"><div class="v-stack"><h2 class="text-5xl u-mb-0">On the web</h2><ul role="list" class="recongition-list"><li class="recognition-list-li cc-header"><div><div class="input-label u-text-black">Date</div></div><div><div class="input-label u-text-black">Venue</div></div><div><div class="input-label u-text-black">Occasion</div></div><div><div class="input-label u-text-black">Subject</div></div></li><li class="recognition-list-li"><div><div class="input-label">Mar 2026</div></div><div><a href="https://aylin1080p.github.io/greenharvest/" target="_blank" class="input-label cc-link">GitHub Pages</a></div><div><div class="input-label">Live project</div></div><div><div class="input-label">GreenHarvest</div></div></li><li class="recognition-list-li"><div><div class="input-label">Mar 2026</div></div><div><a href="https://github.com/aylin1080p/notebook-app" target="_blank" class="input-label cc-link">GitHub</a></div><div><div class="input-label">Repository</div></div><div><div class="input-label">Notebook App</div></div></li><li class="recognition-list-li"><div><div class="input-label">Mar 2026</div></div><div><a href="https://github.com/aylin1080p/brand" target="_blank" class="input-label cc-link">GitHub</a></div><div><div class="input-label">Repository</div></div><div><div class="input-label">Brand Site</div></div></li><li class="recognition-list-li"><div><div class="input-label">Feb 2026</div></div><div><a href="https://aylin1080p.github.io/Goit-markup-hw-06/" target="_blank" class="input-label cc-link">GitHub Pages</a></div><div><div class="input-label">Live project</div></div><div><div class="input-label">WebStudio</div></div></li><li class="recognition-list-li"><div><div class="input-label">Feb 2026</div></div><div><a href="https://aylin1080p.github.io/goit-js-hw-09/" target="_blank" class="input-label cc-link">GitHub Pages</a></div><div><div class="input-label">Live project</div></div><div><div class="input-label">JS Interaction Lab</div></div></li></ul></div></div></div></div></section></main>'
    )


def make_blog_index() -> str:
    cards = "".join(blog_card(article) for article in ARTICLES)
    drafts = "".join(
        f'<li class="icon-link-item"><div class="icon-link cc-static"><svg xmlns="http://www.w3.org/2000/svg" width="100%" viewBox="0 0 16 16" fill="none" class="sm-icon"><path d="M4.4 11.6L6.50896 3.16417C6.68 2.47998 7.29475 2 8 2V2C8.70525 2 9.32 2.47998 9.49104 3.16417L11.6 11.6M4.4 11.6H2V14H14V11.6H11.6M4.4 11.6H11.6" stroke="currentColor" stroke-width="1.5"></path><line x1="6" y1="7.25" x2="10" y2="7.25" stroke="currentColor" stroke-width="1.5"></line></svg><div>{html.escape(item)}</div></div></li>'
        for item in [
            "How I scope products before implementation",
            "Patterns I reuse across frontend builds",
            "What I want from a developer portfolio",
        ]
    )
    return (
        '<main class="page-main"><section id="blog" class="u-pt-0"><div class="container"><div class="row row-justify-center"><div class="col col-lg-8 col-md-10 col-sm-12"><div class="v-stack"><div><h2 class="text-5xl u-mb-0">Browse all articles</h2></div><div class="w-dyn-list"><div role="list" class="blog-list w-dyn-items">'
        f'{cards}</div></div></div></div></div></div></section><section><div class="container"><div class="row row-justify-center"><div class="col col-lg-3 col-md-10"><div shadow="lg" class="about-img cc-blog"><img src="{PROFILE_IMG}" loading="lazy" alt="Profile placeholder for Aylin G." class="u-img-cover"/></div></div><div class="col col-lg-1 col-md-12"></div><div class="col col-lg-4 col-md-10 col-sm-12"><div class="side-by-side-content-max"><div class="v-stack cc-sm"><div><h2 class="text-5xl u-mb-0">About Aylin</h2></div><div><div class="text-lg w-richtext"><p>{SHORT_BIO}</p><p>I write about product building, full stack development, and the engineering choices that shape better digital experiences.</p><p>My goal is to keep these notes practical, honest, and useful for people who care about building things well.</p></div></div><div><p class="eyebrow u-text-darkgray u-mb-2xs">Contact me</p><p class="text-sm u-mb-0">{EMAIL}</p></div></div></div></div><div class="col col-lg-1 col-md-12"></div><div class="col col-lg-4 col-md-10 col-sm-12"><div class="v-stack cc-sm"><div><div class="input-label u-mb-xs">In my drafts</div><ul role="list" class="icon-link-list cc-bordered">{drafts}</ul></div></div></div></div></div></section></main>'
    )


def article_page(article: dict[str, str]) -> str:
    bullet_items = "".join(f"<li>{html.escape(item)}</li>" for item in article["bullets"])
    tags = "".join(f'<div role="listitem" class="w-dyn-item"><div class="label-tag">{html.escape(tag)}</div></div>' for tag in article["tags"])
    pullquotes = "".join(
        f'<div class="sidebar-inner"><div class="sidebar-sticky"><div data-copy="container" class="pullquote-wrap"><div><p class="input-label u-text-neutral-04">Note</p><p data-copy="quote" class="text-2xl u-text-neutral-02 u-mb-0">“{html.escape(q)}”</p></div><div><p class="text-sm u-text-neutral-04">A thought from my current working philosophy.</p><button rel="noreferrer" data-copy="trigger" class="btn cc-outline u-w-100"><div class="btn-text">Copy</div></button></div></div></div></div>'
        for q in article["pullquotes"]
    )
    drafts = "".join(
        f'<li class="icon-link-item"><div class="icon-link cc-static"><svg xmlns="http://www.w3.org/2000/svg" width="100%" viewBox="0 0 16 16" fill="none" class="sm-icon"><path d="M4.4 11.6L6.50896 3.16417C6.68 2.47998 7.29475 2 8 2V2C8.70525 2 9.32 2.47998 9.49104 3.16417L11.6 11.6M4.4 11.6H2V14H14V11.6H11.6M4.4 11.6H11.6" stroke="currentColor" stroke-width="1.5"></path><line x1="6" y1="7.25" x2="10" y2="7.25" stroke="currentColor" stroke-width="1.5"></line></svg><div>{html.escape(item)}</div></div></li>'
        for item in article["drafts"]
    )
    return (
        '<div class="header-inner u-pb-0"><div class="container"><div class="row"><div class="col col-lg-1 u-d-mobile-none"></div><div class="col col-lg-8 col-md-10 col-sm-12"><div class="blog-meta"><div class="icon-box"><svg xmlns="http://www.w3.org/2000/svg" width="100%" viewBox="0 0 17 16" fill="none" class="sm-icon"><path d="M13.8891 6.85354L15.1317 5.6109C15.9128 4.82985 15.9128 3.56352 15.1317 2.78247L13.7175 1.36825C12.9364 0.587206 11.6701 0.587205 10.8891 1.36825L9.64643 2.6109" stroke="currentColor" stroke-width="1.5"></path><path d="M14.0104 6.7322L9.76776 2.48956L2.40033 9.85699C2.32383 9.93349 2.27421 10.0327 2.25891 10.1398L1.66965 14.2646C1.62251 14.5946 1.90536 14.8775 2.23534 14.8303L6.36013 14.2411C6.46723 14.2258 6.56647 14.1761 6.64297 14.0996L14.0104 6.7322Z" stroke="currentColor" stroke-width="1.5"></path></svg></div><div class="input-label">Blog</div><div class="input-label">•</div><div class="input-label">'
        f'{article["date"]}</div></div><h1 class="text-6xl u-mb-0">{html.escape(article["title"])}</h1></div></div></div></div></header>'
        '<main class="page-main"><section id="fun-facts" class="section-sm"><div class="container"><div class="row row-justify-center"><div class="col col-lg-1 u-d-tablet-none"></div><div class="col col-lg-5 col-md-10 col-sm-12"><div class="v-stack"><div class="takeaways"><p class="eyebrow u-mb-0">Article Summary</p><div class="article-rich-text w-richtext"><ul role="list">'
        f'{bullet_items}</ul></div></div><div class="article-rich-text w-richtext">{article["body"]}</div></div></div><div class="col col-lg-2 u-d-tablet-none"></div><div class="col col-lg-3 col-md-10 col-sm-12"><div class="article-sidebar"><div class="sidebar-inner"><div class="sidebar-sticky"><div class="v-stack cc-xs"><h2 class="text-lg u-mb-0">Words by</h2><div><div class="profile-row cc-blog"><div shadow="sm" class="pfp-img-wrap"><img src="{PROFILE_IMG}" loading="lazy" alt="Aylin G." class="u-img-cover"/></div><div class="profile-row-meta"><div class="text-sm u-mb-0">Aylin G.</div><div class="input-label">Computer Engineer</div></div></div></div><div class="w-dyn-list"><div role="list" class="meta-tags w-dyn-items">{tags}</div></div></div></div>'
        f'{pullquotes}<div class="sidebar-inner"><div class="sidebar-sticky"><div><div class="input-label u-mb-xs">In my drafts</div><ul role="list" class="icon-link-list cc-bordered">{drafts}</ul></div></div></div></div></div></div></div></section></main>'
    )


def article_schema(article: dict[str, str]) -> str:
    return (
        '<script type="application/ld+json">{'
        '"@context":"https://schema.org",'
        '"@type":"Article",'
        f'"headline":"{article["title"]}",'
        f'"description":"{article["summary"]}",'
        '"author":[{"@type":"Person","name":"Aylin G."}],'
        f'"datePublished":"{article["date"]}",'
        f'"dateModified":"{article["date"]}",'
        f'"url":"https://example.com/blog/{article["slug"]}/"'
        '}</script>'
    )


def work_page(project: dict[str, str], assets: dict[str, dict[str, str]]) -> str:
    tags = "".join(f'<div role="listitem" class="w-dyn-item"><div class="label-tag">{html.escape(tag)}</div></div>' for tag in project["tags"])
    return (
        '<div class="header-inner cc-work-header"><div class="container"><div class="row row-justify-center"><div class="col col-lg-8 col-md-10 col-sm-12"><div class="v-stack cc-center"><div><div class="blog-meta cc-center"><div class="icon-box"><svg xmlns="http://www.w3.org/2000/svg" width="100%" viewBox="0 0 17 16" fill="none" class="sm-icon"><path d="M13.8891 6.85354L15.1317 5.6109C15.9128 4.82985 15.9128 3.56352 15.1317 2.78247L13.7175 1.36825C12.9364 0.587206 11.6701 0.587205 10.8891 1.36825L9.64643 2.6109" stroke="currentColor" stroke-width="1.5"></path><path d="M14.0104 6.7322L9.76776 2.48956L2.40033 9.85699C2.32383 9.93349 2.27421 10.0327 2.25891 10.1398L1.66965 14.2646C1.62251 14.5946 1.90536 14.8775 2.23534 14.8303L6.36013 14.2411C6.46723 14.2258 6.56647 14.1761 6.64297 14.0996L14.0104 6.7322Z" stroke="currentColor" stroke-width="1.5"></path></svg></div><div class="input-label">Work</div><div class="input-label">•</div><div class="input-label">'
        f'{project["date"]}</div></div><h1 class="u-text-center u-mb-0">{html.escape(project["title"])}</h1></div><div class="side-by-side-content-max"><p class="text-lg u-mb-0 u-text-balance">{html.escape(project["summary"])}</p></div></div></div></div></div></div></header>'
        f'<main class="page-main"><div><figure class="container"><div class="w-embed"><img class="transition-img border-radius-xl" loading="eager" src="{assets[project["slug"]]["hero"]}" style="view-transition-name: {project["slug"]};"></div></figure></div>'
        '<section id="fun-facts" class="u-pt-0"><div class="section-lg"></div><div class="container"><div class="row row-justify-center"><div class="col col-lg-10 col-sm-12"><div class="section-header"><h2 class="text-5xl u-mb-0">Project overview</h2></div></div></div><div class="row row-justify-center"><div class="col col-lg-1 u-d-tablet-none"></div><div class="col col-lg-5 col-md-10 col-sm-12"><div class="v-stack"><div class="article-rich-text w-richtext"><h2>About the project</h2>'
        f'<p>{html.escape(project["about"])}</p><h2>What I built</h2><p>{html.escape(project["what"])}</p></div></div></div><div class="col col-lg-2 u-d-tablet-none"></div><div class="col col-lg-3 col-md-10 col-sm-12"><div class="article-sidebar"><div class="v-stack cc-xs"><div><p class="input-label u-mb-2xs">My role</p><p class="text-sm u-mb-0">{html.escape(project["role"])}</p></div><div><p class="input-label u-mb-2xs">Built in</p><p class="text-sm u-mb-0">{html.escape(project["with"])}</p></div><div class="w-dyn-list"><div role="list" class="meta-tags w-dyn-items">{tags}</div></div></div><div class="button-group"><a href="{project["cta"]}" class="btn animated-btn w-inline-block"><div class="btn-bg"></div><div class="btn-text">{html.escape(project["cta_label"])}</div><div class="arrow-wrap"><div class="btn-arrow w-embed"><svg width="16" height="16" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M0 8H14M14 8L9 3M14 8L9 13" stroke="currentColor" stroke-width="1.5"/></svg></div></div></a></div></div></div><div class="col col-lg-1 u-d-tablet-none"></div></div></div></section>'
    )


def project_body_footer(assets: dict[str, dict[str, str]], slug: str) -> str:
    return work_section(PROJECTS, assets) + "</main>"


def main() -> None:
    write_asset(
        ROOT / "assets/profile-placeholder.svg",
        """<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="1200" viewBox="0 0 1200 1200" fill="none">
<rect width="1200" height="1200" rx="80" fill="#0F172A"/>
<rect x="60" y="60" width="1080" height="1080" rx="56" fill="url(#g)"/>
<path d="M240 860C320 650 470 520 650 520C810 520 930 626 980 760" stroke="#F8FAFC" stroke-width="28" stroke-linecap="round"/>
<circle cx="600" cy="380" r="150" stroke="#F8FAFC" stroke-width="28"/>
<text x="94" y="1110" fill="#F8FAFC" font-family="Georgia, serif" font-size="96">Aylin G.</text>
<defs><linearGradient id="g" x1="90" y1="60" x2="1060" y2="1130" gradientUnits="userSpaceOnUse"><stop stop-color="#1D4ED8"/><stop offset="0.55" stop-color="#0F766E"/><stop offset="1" stop-color="#0F172A"/></linearGradient></defs>
</svg>""",
    )
    write_asset(
        ROOT / "assets/og-aylin.svg",
        """<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="630" viewBox="0 0 1200 630" fill="none">
<rect width="1200" height="630" rx="40" fill="#08111F"/>
<rect x="24" y="24" width="1152" height="582" rx="28" fill="url(#g)"/>
<text x="72" y="220" fill="#E2E8F0" font-family="Georgia, serif" font-size="96">Aylin G.</text>
<text x="72" y="314" fill="#F8FAFC" font-family="Arial, sans-serif" font-size="44">Technological Solutions, Built End to End.</text>
<text x="72" y="380" fill="#CBD5E1" font-family="Arial, sans-serif" font-size="28">Computer engineer focused on full stack web development and product building.</text>
<defs><linearGradient id="g" x1="72" y1="44" x2="1072" y2="592" gradientUnits="userSpaceOnUse"><stop stop-color="#1E3A8A"/><stop offset="0.55" stop-color="#0F766E"/><stop offset="1" stop-color="#111827"/></linearGradient></defs>
</svg>""",
    )
    write_asset(
        ROOT / "assets/favicon.svg",
        """<svg xmlns="http://www.w3.org/2000/svg" width="64" height="64" viewBox="0 0 64 64" fill="none">
<rect width="64" height="64" rx="14" fill="#0F172A"/>
<path d="M18 46L30 18H34L46 46H40L37.4 39H26.6L24 46H18ZM28.3 33H35.7L32 22.7L28.3 33Z" fill="#F8FAFC"/>
</svg>""",
    )
    write_asset(
        ROOT / "assets/selected-work.css",
        """
.selected-work-shell {
  padding-top: 2rem;
}

.selected-work-grid {
  display: grid;
  grid-template-columns: minmax(16rem, 19rem) minmax(0, 1fr);
  gap: 2rem;
  align-items: start;
  width: 100%;
}

.selected-work-nav {
  display: flex;
  flex-direction: column;
  gap: 0.75rem;
  position: sticky;
  top: 7rem;
}

.selected-work-item {
  appearance: none;
  border: 0;
  width: 100%;
  text-align: left;
  display: grid;
  grid-template-columns: 2.5rem 1fr;
  gap: 0.75rem;
  padding: 1rem 1.1rem;
  border-radius: 1.25rem;
  background: rgba(15, 23, 42, 0.04);
  color: var(--colors--neutral-06);
  cursor: pointer;
  transition: transform 220ms ease, background-color 220ms ease, color 220ms ease;
}

.selected-work-item:hover,
.selected-work-item:focus-visible {
  transform: translateX(0.3rem);
  background: rgba(15, 23, 42, 0.08);
  outline: none;
}

.selected-work-item.is-active {
  background: var(--colors--neutral-06);
  color: var(--colors--neutral-01);
  transform: translateX(0.45rem);
  box-shadow: 0 24px 50px rgba(15, 23, 42, 0.16);
}

.selected-work-kicker {
  font-size: 0.8rem;
  letter-spacing: 0.18em;
  text-transform: uppercase;
  opacity: 0.6;
  padding-top: 0.2rem;
}

.selected-work-copy {
  display: flex;
  flex-direction: column;
  gap: 0.12rem;
}

.selected-work-title {
  font-size: 1.15rem;
  line-height: 1.1;
}

.selected-work-meta,
.selected-work-hint {
  font-size: 0.88rem;
  line-height: 1.3;
}

.selected-work-meta {
  opacity: 0.72;
}

.selected-work-hint {
  color: var(--colors--primary);
  opacity: 0;
  transform: translateY(0.35rem);
  transition: opacity 220ms ease, transform 220ms ease;
}

.selected-work-item.is-active .selected-work-hint {
  opacity: 1;
  transform: translateY(0);
}

.selected-work-stage {
  position: sticky;
  top: 5.2rem;
}

.selected-work-monitor {
  position: relative;
  display: flex;
  flex-direction: column;
  align-items: center;
}

.selected-work-frame {
  width: 100%;
  padding: 1rem;
  border-radius: 2rem;
  background: linear-gradient(160deg, rgba(13, 18, 27, 0.98), rgba(41, 46, 60, 0.94));
  box-shadow: 0 40px 80px rgba(15, 23, 42, 0.22);
}

.selected-work-track {
  display: flex;
  overflow-x: auto;
  scroll-snap-type: x mandatory;
  scrollbar-width: none;
  border-radius: 1.35rem;
  background: #0b1220;
}

.selected-work-track::-webkit-scrollbar {
  display: none;
}

.selected-work-slide {
  min-width: 100%;
  scroll-snap-align: center;
  position: relative;
}

.selected-work-browser {
  height: 2.7rem;
  display: flex;
  align-items: center;
  gap: 0.9rem;
  padding: 0 1rem;
  background: linear-gradient(180deg, rgba(22, 27, 38, 0.92), rgba(12, 16, 24, 0.96));
  border-bottom: 1px solid rgba(255, 255, 255, 0.08);
}

.selected-work-dots {
  display: flex;
  gap: 0.38rem;
}

.selected-work-dots span {
  width: 0.58rem;
  height: 0.58rem;
  border-radius: 999px;
  background: rgba(248, 250, 252, 0.28);
}

.selected-work-url {
  color: rgba(248, 250, 252, 0.75);
  font-size: 0.84rem;
  letter-spacing: 0.03em;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}

.selected-work-visual {
  position: relative;
  display: block;
  aspect-ratio: 16 / 10;
  overflow: hidden;
}

.selected-work-image {
  width: 100%;
  height: 100%;
  object-fit: cover;
  display: block;
}

.selected-work-overlay {
  position: absolute;
  inset: 0;
  background: linear-gradient(180deg, rgba(15, 23, 42, 0.04), rgba(15, 23, 42, 0.18) 45%, rgba(15, 23, 42, 0.82));
}

.selected-work-caption {
  position: absolute;
  inset-inline: 0;
  bottom: 0;
  padding: 1.35rem;
}

.selected-work-caption-inner {
  max-width: 24rem;
}

.selected-work-caption-title {
  color: #fff;
  font-size: 1.22rem;
  line-height: 1.1;
  margin-bottom: 0.35rem;
}

.selected-work-caption-text {
  color: rgba(255, 255, 255, 0.82);
  font-size: 0.95rem;
  line-height: 1.45;
  margin-bottom: 0.8rem;
}

.selected-work-caption-link {
  display: inline-flex;
  align-items: center;
  gap: 0.4rem;
  color: #fff;
  background: rgba(255, 255, 255, 0.12);
  border: 1px solid rgba(255, 255, 255, 0.18);
  padding: 0.62rem 0.86rem;
  border-radius: 999px;
  backdrop-filter: blur(8px);
}

.selected-work-caption-link::after {
  content: "↗";
}

.selected-work-stand {
  width: 16%;
  height: 4rem;
  margin-top: -0.1rem;
  background: linear-gradient(180deg, rgba(24, 29, 39, 0.94), rgba(13, 18, 27, 0.98));
  clip-path: polygon(28% 0, 72% 0, 100% 100%, 0 100%);
}

.selected-work-base {
  width: 46%;
  height: 1rem;
  margin-top: -0.1rem;
  border-radius: 999px;
  background: linear-gradient(180deg, rgba(43, 48, 61, 0.98), rgba(16, 21, 31, 1));
  box-shadow: 0 20px 35px rgba(15, 23, 42, 0.24);
}

@media (max-width: 991px) {
  .selected-work-grid {
    grid-template-columns: 1fr;
  }

  .selected-work-nav,
  .selected-work-stage {
    position: static;
  }

  .selected-work-nav {
    order: 2;
  }

  .selected-work-stage {
    order: 1;
  }
}

@media (max-width: 767px) {
  .selected-work-item {
    grid-template-columns: 2rem 1fr;
    padding: 0.9rem 0.95rem;
  }

  .selected-work-title {
    font-size: 1rem;
  }

  .selected-work-meta,
  .selected-work-hint {
    font-size: 0.8rem;
  }

  .selected-work-browser {
    height: 2.35rem;
  }

  .selected-work-caption {
    padding: 1rem;
  }

  .selected-work-caption-title {
    font-size: 1rem;
  }

  .selected-work-caption-text {
    font-size: 0.82rem;
  }
}
""".strip()
    )
    write_asset(
        ROOT / "assets/selected-work.js",
        """
document.addEventListener('DOMContentLoaded', () => {
  document.querySelectorAll('[data-selected-work-root]').forEach((root) => {
    const track = root.querySelector('[data-selected-work-track]');
    const buttons = [...root.querySelectorAll('[data-selected-work-trigger]')];
    const slides = [...root.querySelectorAll('[data-selected-work-slide]')];
    if (!track || !buttons.length || !slides.length) return;

    let activeIndex = 0;
    let ticking = false;

    const setActive = (index) => {
      activeIndex = index;
      buttons.forEach((button, buttonIndex) => {
        const active = buttonIndex === index;
        button.classList.toggle('is-active', active);
        button.setAttribute('aria-pressed', active ? 'true' : 'false');
      });
    };

    const scrollToIndex = (index) => {
      const slide = slides[index];
      if (!slide) return;
      track.scrollTo({ left: slide.offsetLeft, behavior: 'smooth' });
      setActive(index);
    };

    buttons.forEach((button, index) => {
      button.addEventListener('click', () => scrollToIndex(index));
    });

    track.addEventListener(
      'scroll',
      () => {
        if (ticking) return;
        ticking = true;
        requestAnimationFrame(() => {
          const center = track.scrollLeft + track.clientWidth / 2;
          let closestIndex = 0;
          let closestDistance = Infinity;
          slides.forEach((slide, index) => {
            const slideCenter = slide.offsetLeft + slide.clientWidth / 2;
            const distance = Math.abs(center - slideCenter);
            if (distance < closestDistance) {
              closestDistance = distance;
              closestIndex = index;
            }
          });
          if (closestIndex !== activeIndex) setActive(closestIndex);
          ticking = false;
        });
      },
      { passive: true }
    );

    track.addEventListener(
      'wheel',
      (event) => {
        if (Math.abs(event.deltaY) <= Math.abs(event.deltaX)) return;
        event.preventDefault();
        track.scrollLeft += event.deltaY;
      },
      { passive: false }
    );

    setActive(0);
  });
});
""".strip()
    )

    assets = {project["slug"]: project_assets(project["source"]) for project in PROJECTS}
    for data in assets.values():
        data["thumb"] = data["hero"]

    for path in ROOT.rglob("*.html"):
        text = path.read_text(encoding="utf-8", errors="ignore")
        text = global_replacements(text)
        path.write_text(text, encoding="utf-8")

    index_path = ROOT / "index.html"
    index_text = index_path.read_text(encoding="utf-8", errors="ignore")
    index_text = make_homepage(index_text, assets)
    if '/assets/selected-work.css' not in index_text:
        index_text = index_text.replace("</head>", '<link href="/assets/selected-work.css" rel="stylesheet" type="text/css"/></head>')
    if '/assets/selected-work.js' not in index_text:
        index_text = index_text.replace("</body>", '<script src="/assets/selected-work.js" defer></script></body>')
    index_path.write_text(index_text, encoding="utf-8")

    about_path = ROOT / "about/index.html"
    about_text = about_path.read_text(encoding="utf-8", errors="ignore")
    about_text = set_meta(
        about_text,
        "About Aylin G.",
        "Learn about Aylin G., including background, skills, internships, and selected work.",
    )
    about_text = replace_between(
        about_text,
        '<div class="header-inner cc-lg u-pb-0">',
        '</header><main class="page-main">',
        (
            '<div class="header-inner cc-lg u-pb-0"><div class="container"><div class="row row-justify-center">'
            '<div class="col col-lg-5 col-md-10 col-sm-12"><div class="v-stack cc-sm"><h1 class="text-xl u-mb-0">About</h1>'
            '<div class="rich-text text-3xl u-mb-0 w-richtext"><p>I build full stack digital products with a product mindset, clear systems, and a strong respect for execution.</p></div>'
            '</div></div><div class="col col-lg-1 col-md-12"></div><div class="col col-lg-2 col-md-10 col-sm-12"><div class="about-sidebar"><div class="v-stack cc-sm">'
            '<p class="text-xl u-mb-0">Quick profile</p><ul role="list" class="icon-link-list"><li class="icon-link-item"><a href="#fun-facts" class="icon-link w-inline-block"><div class="icon-box"><svg xmlns="http://www.w3.org/2000/svg" width="100%" viewBox="0 0 16 16" fill="none" class="sm-icon"><circle cx="8" cy="4" r="3" stroke="currentColor" stroke-width="1.5"></circle><path d="M2 15C2 13.4087 2.63214 11.8826 3.75736 10.7574C4.88258 9.63214 6.4087 9 8 9C9.59129 9 11.1174 9.63214 12.2426 10.7574C13.3679 11.8826 14 13.4087 14 15" stroke="currentColor" stroke-width="1.5"></path></svg></div><div>Core Facts</div></a></li>'
            '<li class="icon-link-item"><a href="#skills" class="icon-link w-inline-block"><div class="icon-box"><svg xmlns="http://www.w3.org/2000/svg" width="100%" viewBox="0 0 16 16" fill="none" class="sm-icon"><path d="M9 6.00003C9.55229 5.44775 10.4477 5.44775 11 6.00003V6.00003C11.5523 6.55232 11.5523 7.44775 11 8.00003L10 9.00003L8 7.00003L9 6.00003Z" stroke="currentColor" stroke-width="1.5"></path><path d="M8.00002 7.00002L9.99998 9.00005L3.99958 14.5719C3.44299 15.0887 2.57623 15.0689 2.0438 14.5272V14.5272C1.49047 13.9643 1.51009 13.0559 2.0872 12.5174L8.00002 7.00002Z" stroke="currentColor" stroke-width="1.5"></path><line x1="14.3148" y1="2.34054" x2="12.1934" y2="4.46186" stroke="currentColor" stroke-width="1.5"></line><line x1="15.6089" y1="9.17015" x2="12.7111" y2="8.3937" stroke="currentColor" stroke-width="1.5"></line><line x1="7.48519" y1="1.04646" x2="8.26164" y2="3.94423" stroke="currentColor" stroke-width="1.5"></line></svg></div><div>Skills</div></a></li>'
            '<li class="icon-link-item"><a href="#work-history" class="icon-link w-inline-block"><div class="icon-box"><svg xmlns="http://www.w3.org/2000/svg" width="100%" viewBox="0 0 16 16" fill="none" class="sm-icon"><rect x="2" y="1" width="12" height="14" rx="2" stroke="currentColor" stroke-width="1.5"></rect><line x1="4" y1="4.75" x2="9" y2="4.75" stroke="currentColor" stroke-width="1.5"></line><line x1="4" y1="7.75" x2="12" y2="7.75" stroke="currentColor" stroke-width="1.5"></line><line x1="4" y1="10.75" x2="12" y2="10.75" stroke="currentColor" stroke-width="1.5"></line></svg></div><div>Experience</div></a></li></ul></div><div class="about-img"><img src="/assets/profile-placeholder.svg" loading="lazy" alt="Profile placeholder for Aylin G." class="u-img-cover"/></div></div></div></div></div></header><main class="page-main">'
        ),
    )
    about_text = replace_between(about_text, '<main class="page-main">', '<footer class="footer">', make_about())
    about_path.write_text(about_text, encoding="utf-8")

    blog_index_path = ROOT / "blog/index.html"
    blog_index_text = blog_index_path.read_text(encoding="utf-8", errors="ignore")
    blog_index_text = set_meta(
        blog_index_text,
        "Writing | Aylin G.",
        "Notes on full stack web development, engineering systems, and end-to-end product building.",
    )
    blog_index_text = replace_between(
        blog_index_text,
        '<div class="header-inner">',
        '</header><main class="page-main">',
        (
            '<div class="header-inner"><div class="container"><div class="row row-justify-center"><div class="col col-lg-3 col-md-10 col-sm-12"><div class="blog-title-block"><div><div class="superscript-wrap cc-blog"><h2 class="u-mb-0">Writing</h2><div class="icon-box"><svg xmlns="http://www.w3.org/2000/svg" width="100%" viewBox="0 0 17 16" fill="none" class="sm-icon"><path d="M13.8891 6.85354L15.1317 5.6109C15.9128 4.82985 15.9128 3.56352 15.1317 2.78247L13.7175 1.36825C12.9364 0.587206 11.6701 0.587205 10.8891 1.36825L9.64643 2.6109" stroke="currentColor" stroke-width="1.5"></path><path d="M14.0104 6.7322L9.76776 2.48956L2.40033 9.85699C2.32383 9.93349 2.27421 10.0327 2.25891 10.1398L1.66965 14.2646C1.62251 14.5946 1.90536 14.8775 2.23534 14.8303L6.36013 14.2411C6.46723 14.2258 6.56647 14.1761 6.64297 14.0996L14.0104 6.7322Z" stroke="currentColor" stroke-width="1.5"></path></svg></div></div></div><div class="u-d-tablet-none"><div><div class="input-label u-mb-xs">Writing themes</div><ul role="list" class="icon-link-list cc-bordered"><li class="icon-link-item"><div class="icon-link cc-static"><svg xmlns="http://www.w3.org/2000/svg" width="100%" viewBox="0 0 16 16" fill="none" class="sm-icon"><path d="M4.4 11.6L6.50896 3.16417C6.68 2.47998 7.29475 2 8 2V2C8.70525 2 9.32 2.47998 9.49104 3.16417L11.6 11.6M4.4 11.6H2V14H14V11.6H11.6M4.4 11.6H11.6" stroke="currentColor" stroke-width="1.5"></path><line x1="6" y1="7.25" x2="10" y2="7.25" stroke="currentColor" stroke-width="1.5"></line></svg><div>Product engineering</div></div></li><li class="icon-link-item"><div class="icon-link cc-static"><svg xmlns="http://www.w3.org/2000/svg" width="100%" viewBox="0 0 16 16" fill="none" class="sm-icon"><path d="M4.4 11.6L6.50896 3.16417C6.68 2.47998 7.29475 2 8 2V2C8.70525 2 9.32 2.47998 9.49104 3.16417L11.6 11.6M4.4 11.6H2V14H14V11.6H11.6M4.4 11.6H11.6" stroke="currentColor" stroke-width="1.5"></path><line x1="6" y1="7.25" x2="10" y2="7.25" stroke="currentColor" stroke-width="1.5"></line></svg><div>Full stack systems</div></div></li><li class="icon-link-item"><div class="icon-link cc-static"><svg xmlns="http://www.w3.org/2000/svg" width="100%" viewBox="0 0 16 16" fill="none" class="sm-icon"><path d="M4.4 11.6L6.50896 3.16417C6.68 2.47998 7.29475 2 8 2V2C8.70525 2 9.32 2.47998 9.49104 3.16417L11.6 11.6M4.4 11.6H2V14H14V11.6H11.6M4.4 11.6H11.6" stroke="currentColor" stroke-width="1.5"></path><line x1="6" y1="7.25" x2="10" y2="7.25" stroke="currentColor" stroke-width="1.5"></line></svg><div>Shipping with clarity</div></div></li></ul></div></div></div><div class="col col-lg-1 col-md-12"></div><div class="col col-lg-4 col-md-10 col-sm-12"><div class="side-by-side-content-max"><div class="v-stack cc-sm"><div><h2 class="text-5xl u-mb-0">Why I write</h2></div><div><div class="text-lg w-richtext"><p>I like documenting the thinking behind the things I build. Writing helps me make engineering decisions more deliberate and more useful to others.</p><p>These notes focus on product building, full stack development, and the systems that make digital work easier to scale.</p><p>Thank you for reading.</p></div></div><div><p class="eyebrow u-text-darkgray u-mb-2xs">Contact me</p><p class="text-sm u-mb-0">4ylingunes@gmail.com</p></div></div></div></div></div></div></div></header><main class="page-main">'
        ),
    )
    blog_index_text = replace_between(blog_index_text, '<main class="page-main">', '<footer class="footer">', make_blog_index())
    blog_index_path.write_text(blog_index_text, encoding="utf-8")

    for article in ARTICLES:
        target_dir = ROOT / "blog" / article["slug"]
        target_dir.mkdir(parents=True, exist_ok=True)
        target_path = target_dir / "index.html"
        shutil.copy(article["source"], target_path)
        article_text = target_path.read_text(encoding="utf-8", errors="ignore")
        article_text = global_replacements(article_text)
        article_text = set_meta(article_text, f"Aylin G. | {article['title']}", article["summary"], article["title"])
        article_text = re.sub(
            r'<script type="application/ld\+json">.*?</script>',
            article_schema(article),
            article_text,
            count=1,
            flags=re.S,
        )
        article_text = replace_between(article_text, '<div class="header-inner u-pb-0">', '<footer class="footer">', article_page(article))
        target_path.write_text(article_text, encoding="utf-8")

    for project in PROJECTS:
        target_dir = ROOT / "work" / project["slug"]
        target_dir.mkdir(parents=True, exist_ok=True)
        target_path = target_dir / "index.html"
        shutil.copy(project["source"], target_path)
        project_text = target_path.read_text(encoding="utf-8", errors="ignore")
        project_text = global_replacements(project_text)
        project_text = set_meta(
            project_text,
            f"{project['title']} | Case Study by Aylin G.",
            project["summary"],
            f"{project['title']} | Case Study by Aylin G.",
        )
        project_text = replace_between(project_text, '<div class="header-inner cc-work-header">', '<section id="fun-facts">', work_page(project, assets))
        project_text = replace_between(project_text, '<section id="work" class="cards-section">', '</section></main>', project_body_footer(assets, project["slug"]))
        target_path.write_text(project_text, encoding="utf-8")


if __name__ == "__main__":
    main()
