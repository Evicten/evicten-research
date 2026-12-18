# evicten-research

A personal research site: research directions with reading lists, lecture notes and textbooks, new arXiv papers by people I follow, and a small catalog of lectures (Seminars). It is a static site (GitHub Pages works), built from the code of [AriTube](https://github.com/Evicten/aritube).

## Run locally

```bash
python3 -m http.server 8766
```

Then open http://localhost:8766. The site loads its data with `fetch`, so opening `index.html` straight from disk doesn't work.

## Tabs

- **Desk** (`#/`): a quiet home page. It shows what you are reading now, your projects, how many new arXiv papers there are, and a video to continue.
- **Projects** (`#/projects`): one page per research direction, each with a reading list. Add papers by arXiv link or ID, DOI, YouTube link or any web address (titles and authors come from OpenAlex). Click an item's status to move it from *To read* to *Reading* to *Done*. Hover over an item to add a note, reorder it, move it to another project or remove it.
- **Lecture notes** (`#/notes`, `#/notes/books`): lecture notes and textbooks by topic, from `data/library.json`. You can add your own entries on the site.
- **arXiv** (`#/arxiv`): new papers by the authors in `data/authors.json`, newest first, grouped by day. Papers that arrived since your last visit have a green edge. On the Authors page you can hide someone's papers (only for you).
- **Seminars** (`#/seminars`): a fixed catalog of lectures and talks from `data/vitube.json`, with lecture series that play in order and progress that is remembered. The catalog is refreshed by hand, once in a while.

Every paper, note, book and video has a **+ List** button that adds it to one or more reading lists.

## Files

- `index.html`, `styles.css` (from AriTube), `desk.css` (this site's additions), `app.js`: the site
- `sync-core.js`, `cloud.js`, `firebase-backend.js`, `firebase-config.js`, `firestore.rules`: optional sync with Firebase (from AriTube)
- `data/projects.json`: the research directions that a new browser starts with
- `data/library.json`: lecture notes and textbooks
- `data/vitube.json`: the Seminars catalog
- `data/authors.json`: the authors followed on arXiv
- `data/arxiv.json`: recent papers by those authors, written by `tools/arxiv_fetch.py`
- `.github/workflows/nightly.yml`: runs `tools/arxiv_fetch.py` every night and commits `data/arxiv.json`

## arXiv

arXiv's API doesn't allow requests from web pages on other sites, so the papers are fetched by a script instead:

```bash
python3 tools/arxiv_fetch.py            # every author
python3 tools/arxiv_fetch.py krzakala   # only some authors, by id
```

The script searches arXiv for each author's name and keeps only papers where an author's name really matches (same last name, and the same first name or initial). It keeps papers from the last 240 days. On GitHub, the nightly workflow does this every night. GitHub turns off scheduled workflows after 60 days without activity in the repository, and sends an email first; one click on the Actions tab turns it back on.

To follow someone new, add a line to `data/authors.json`. Use `match` when the person publishes under several spellings.

## Where personal data is kept

Reading lists, notes on items, video progress and arXiv settings are saved in the browser (localStorage). The account menu has **Back up / restore**.

To sync across devices, turn on Firebase:

1. Use AriTube's Firebase project, or create a new one at https://console.firebase.google.com. In **Authentication → Sign-in method**, enable Google, and add the site's domain under **Authorized domains**.
2. In **Firestore Database → Rules**, add the `desk` block from `firestore.rules`. If you reuse AriTube's project, add the block to AriTube's rules and keep the rest.
3. Copy the web app's `firebaseConfig` into `firebase-config.js`.

Personal state is stored in the Firestore document `desk/{uid}`, which only you can read or write.
