# CS Degree Planner

A single-page planner for the SMU Bachelor of Science (Computer Science) degree. Drag modules into terms, compare tracks, plan summer and winter breaks, and check the plan against graduation requirements.

## Features

- Year-by-year board with Term 1, Term 2 and break columns, plus Done and "Now" markers for each term
- Track icons for Core, AI, Cybersecurity, University Core and other modules
- Difficulty, workload, exam and project-heavy markers (a blue **P** marks modules with a project load of 4 or 5 out of 5)
- Filters, including a Project-heavy filter
- Progress, Requirements and Checks panels
- Summer and winter options: short-term study programmes, summer exchange, internships, SMU-X Overseas and summer classes, with source links
- Optional links from each module to an Obsidian vault and its GitHub repo

## Running it

Open `index.html` in any modern browser. Nothing needs to be installed, and your choices are saved in that browser's `localStorage`.

Two features only work when the page runs as a Claude artifact:

- **Refresh** pulls the latest class and bid data from BOSS through the afterclass connector.
- **Install app** adds a desktop shortcut through Claude's desktop app.

Elsewhere those buttons do nothing, and the bundled data is used.

## Data notes

- The bundled plan, exemptions and locked-in modules reflect one student's path. Use **Empty** to start from scratch.
- Difficulty and workload ratings are summarised from public student reviews, and bid figures are past Round 1 and 1A medians. Treat them as guides, not official SMU information.
- Check graduation requirements against SMU's official degree pages before relying on the plan.
