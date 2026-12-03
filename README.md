# CS Degree Planner

Live at https://csplanner.ghernie.com

A single-page planner for the SMU Bachelor of Science (Computer Science) degree. Drag modules into terms, compare tracks, plan summer and winter breaks, and check the plan against graduation requirements.

## Features

- **All years** view (the default) with one boxed column per year and terms lined up across years
- **By year** view with Term 1, Term 2 and break columns, plus Done and "Now" markers for each term
- Exempted courses can be added or removed under **Progress**
- Winter and summer breaks have their own snow and sea backgrounds
- A **Key** in the header that explains every badge and icon
- Every card has the same two badge slots (difficulty and exam), with the Project tag beside the course code
- Cards have a fixed size and cut long titles short; hover over one (or tap it) to read the rest
- Phone layout with Terms, Modules and Progress sections and swipeable terms
- Track icons for Core, AI, Cybersecurity, University Core and other modules
- Difficulty, workload, exam and project markers (a navy **Project** tag marks modules with a project load of 4 or 5 out of 5, and dotted outlines mark uncertain or missing data)
- Filters, including a Project-heavy filter
- Progress, Requirements and Checks panels
- **Download plan** and **Upload plan** buttons in the header
- A change counter that lists what moved since your last download or upload
- **Start over** offers a suggested plan, an OASIS-checked plan, or clears your future terms
- **Undo** (Ctrl+Z)
- Dates on every year, term and break
- A **Links** menu with OASIS, BOSS, eLearn, afterclass and SMU degree and overseas pages
- Optional Google Drive save and load, shown once `GOOGLE_CLIENT_ID` in `index.html` is set (needs an OAuth web client ID and an https host)
- Summer and winter options: short-term study programmes, summer exchange, internships, SMU-X Overseas and summer classes, with source links
- Optional links from each module to an Obsidian vault and its GitHub repo

## Running it

Open `index.html` in any modern browser. Nothing needs to be installed, and your choices are saved in that browser's `localStorage`.

Two features only work when the page runs as a Claude artifact:

- **Refresh** pulls the latest class and bid data from BOSS through the afterclass connector.
- **Install app** adds a desktop shortcut through Claude's desktop app.

Elsewhere those buttons are hidden, and the bundled data is used.

## Testing and deploying

`python3 tests/run.py` runs the self-test in headless Chrome (set `CHROME` if it isn't on your PATH). GitHub Actions runs the same test on every push and pull request. A push to `main` that passes is published to GitHub Pages.

## Data notes

- The bundled plan, exemptions and locked-in modules reflect one student's path. Use **Start over**, then **Clear my future terms**, to plan your own.
- Difficulty and workload ratings are summarised from public student reviews, and bid figures are past Round 1 and 1A medians. Treat them as guides, not official SMU information.
- Check graduation requirements against SMU's official degree pages before relying on the plan.
