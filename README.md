# HACS Observatory

**A demo.** HACS Observatory tracks cyber attacks reported in Australia since 4 December 2026
and records, for each one, whether **AI** and whether a **human factor** played a part, and
how firmly that is known.

**HACS stands for Human Aspects of Cyber Security.** It covers people-related risks such as
phishing, social engineering, a compromised IT help desk, and insider actions.

The page is a single static file (`index.html`) that reads `data/incidents.json`. It needs no
account or sign-in to view.

## The four figures

The top of the page shows four numbers:

| | Mentioned | Confirmed |
|---|---|---|
| **AI** | AI mentioned | AI confirmed |
| **Human factor** | HACS mentioned | HACS confirmed |

- **Confirmed:** the organisation or an official says so about this attack. A spokesperson
  quoted in the media counts, even an unnamed one. A criminal group's own claim does not.
- **Mentioned:** coverage of the attack raises AI or a human factor, but makes no firm link to
  this exact incident. Every confirmed incident also counts as mentioned.
- **Human factor** covers phishing, social engineering, voice phishing, IT help desk
  compromise, insiders, MFA fatigue and credential misuse.

Advice to watch for scams after a breach, ads, and stories about other attacks don't count.
The full rules are in [METHOD.md](METHOD.md).

## How to read the page

- **The bar at the top:** AI fills in red from the left and the human factor in blue from the
  right. Dark shades are confirmed, light shades are mentioned only. The bar spans twice the
  number of incidents, so each side reaches the middle line when every incident counts, and the
  bar grows as incidents are added.
- **What officials have said:** general comments by government bodies about the wave. These are
  why many incidents show AI or a human factor as mentioned.
- **Incidents:** search, filter and sort the list. Select a row to see what happened, the
  sources (each marked as an official or company source, or a news report) and anything that
  couldn't be verified.

## How the data is collected

Incidents come from news coverage and are then checked against primary sources where they
exist: company statements, stock exchange notices, regulator notices and government alerts.
Each row records the best available account of the attack method and links every source used.
A scheduled scan checks for new Australian incidents and new statements every hour, from
8:07 AM to 9:07 PM Adelaide time (paused overnight), and
updates `data/incidents.json`.

Organisations' own accounts can be incomplete, and many of these attacks are still under
investigation, so codes can change as new statements come out.

## What's in this repository

| Path | What it is |
|---|---|
| `index.html` | The page |
| `data/incidents.json` | One record per incident |
| `METHOD.md` | Coding rules, sources policy and record format |
| `build/` | Scripts that produced the first data set (records of the build) |
| `docs/build-chat.md` | The conversation in which the observatory was designed and built |

## To view it locally

Open a terminal in this folder, run `python3 -m http.server`, then visit
`http://localhost:8000`. (Opening `index.html` straight from disk won't load the data, because
browsers block that.)

## Status

This is a demonstration built in December 2026. The coding was done with an AI assistant and
checked against the linked sources on the dates shown; it hasn't been independently reviewed.
