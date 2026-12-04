# Privacy and ethical risk assessment

| Risk | What could go wrong | Likelihood | Impact | Controls in this project |
|---|---|---|---|---|
| Oversharing | Personal data (phone, address, student ID, grades) published and scraped | Medium | High | Content inventory classifies every detail; phone, address, ID, grades and documents omitted; subdomain does not contain the student ID; automated test blocks phone-number and student-ID patterns in the repo |
| Photo misuse | Portrait copied or its metadata reveals location/device | Low | Medium | Only one photo, resized; EXIF removed during WebP conversion; no photos of other people |
| Copyright | Using someone else's images, icons, text or template | Low | Medium | No third-party images or icons on the site; own CSS, no template; reused tooling (axe-core, MPL-2.0) is test-only and listed with its licence |
| False claims | AI-generated text adds achievements, metrics or certificates I do not have | Medium | High | Every factual line comes from me; the "Highlights" section lists only real projects; team work is described as team work; I review every sentence in all three languages |
| Bias in generated text | AI translation or wording adds stereotypes, exaggeration or an inappropriate register (e.g. overly formal Kazakh) | Medium | Medium | Neutral, factual wording; I review the Russian and Kazakh versions myself; untranslated or misleading text is treated as a defect |
| Other people's data | Publishing teammates' or the internship company's information without consent | Low | Medium | Teammates and the company are not named |
| Account security | Hosting, GitHub or email account taken over and the site defaced | Low | High | Unique passwords and two-factor authentication on GitHub and the email account; FTP/hosting credentials never stored in the repository (`.gitignore` excludes `ftp*.txt`, `.env`); no login on the site, so no visitor credentials are collected |
| Contact form abuse | Spam or harvested address | Medium | Low | Form only opens the visitor's own mail client (`mailto:`); no server-side storage; the address used is a dedicated public one |
| Third-party tracking | Visitors tracked without consent | Low | Medium | No analytics, cookies, external fonts or CDNs; CSP `default-src 'self'` blocks third-party requests |

Clear contact method without unnecessary personal data: GitHub and Telegram links plus a
`mailto:` form. No phone number or address is published.
