# Sitemap

The site is one page with anchor navigation, plus a 404 page.

```
/ (index.html)            ?lang=kk | ru | en
├── #main  (skip-link target)
│   ├── #about           Name, role, photo, short intro
│   ├── #education       KBTU, major, year, high school
│   ├── #projects        Football Manager · PersonalTaskTracker · QazaqLearn
│   ├── #skills          Languages, frameworks, tools
│   ├── #experience      QA internship, Bit Lab course, mentoring, grant team
│   ├── #achievements    Highlights and completed subjects
│   ├── #plans           Future plans
│   └── #contact         GitHub, Telegram, contact form
└── footer

/404.html                 Trilingual "page not found" + link to /
```

```mermaid
flowchart TD
    Home["/ index.html"] --> About[#about]
    Home --> Edu[#education]
    Home --> Proj[#projects]
    Home --> Skills[#skills]
    Home --> Exp[#experience]
    Home --> Ach[#achievements]
    Home --> Plans[#plans]
    Home --> Contact[#contact]
    Proj -.external.-> GH[GitHub repositories]
    Contact -.external.-> TG[Telegram]
    Missing["any unknown URL"] --> NF["/404.html"] --> Home
```
