# Reflection

My first prompt did not ask for a website at all. I asked how to use the superpowers skills
for this assignment, because I wanted to try a disciplined AI workflow rather than just
asking for "a portfolio page". That choice shaped everything that followed. Before any code was
written, the assistant asked about my goals and gave me three ways to build the site (static
pages with JSON translations, PHP, or a static site generator). I chose the static option
because InfinityFree serves static files reliably and I wanted to test with Python and
Playwright, which I also use in my QA internship.

The biggest change between the first prompt and launch was in the requirements. I started from
photos of the slides and only received the full brief halfway through the day. The full brief
added user stories with Given/When/Then criteria, IDs in the FR-01 format, a privacy statement
on the site, manual testing with another person and a full report. Because everything was
already linked by IDs and tests, adding these was a matter of new rows and new tests, not a
rewrite. Content also changed: I first thought I had nothing to put under achievements, and inventing
them is forbidden, so the section became "Highlights" with two real projects I can show and
explain.

I verified the work at several levels. Each feature was written test-first: the test had to fail
before the code existed and pass afterwards. Some of those first runs exposed weak tests, for
example a smoke test that passed against Python's directory listing. The suite now has 47 local
tests plus 6 live-site tests, covering navigation, all three languages, layouts from 320 to
1920 pixels, links, the form, accessibility with axe-core in light and dark mode, error
handling, security headers and page weight. An independent AI agent reviewed the code against
requirements, security, accessibility and maintainability. I did not accept its suggestions
blindly: I reproduced each one first. Five were accepted, three were changed to fit my
situation and one was rejected. The most useful finding was that InfinityFree answers
non-browser tools with a JavaScript check, which would have made my planned live tests check
the wrong page. Finally, I opened the live site myself in all three languages, checked the
404 page and the headers, and a classmate tested it on his own phone.

Several limitations remain. Text translation needs JavaScript; without it the page shows English
(but stays usable). The contact form opens the visitor's own mail app instead of sending mail
from the server, because free hosting restricts mail. Free hosting has no uptime guarantee and
adds its own security cookie. Two small issues from the review are deferred: the mobile menu
stays open if the window is resized to desktop and back, and a few tests use fixed waits. The
QazaqLearn project has no public code yet.

What I learned is that the value of AI here was not typing speed but structure: a written
design, a plan with tests, and a second opinion. I still had to supply the facts, check the
translations, make the judgement calls and run the checks that the assistant's environment could
not reach. I can explain every file because each one is tied to a requirement and a test.

My next improvement is to publish the QazaqLearn repository and link it, add a short
case-study page for one project, and replace the fixed waits in the tests with event-based
waits so the live-site tests are more reliable.
