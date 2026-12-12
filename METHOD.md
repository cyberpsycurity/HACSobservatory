# HACS Observatory: method and data format

This file explains how incidents are chosen, how each one is coded, and the format of
`data/incidents.json`. Anyone adding or correcting a row should follow it.

## Scope

Australian cyber incidents only, starting with the wave reported from 4 December 2026.
Every row carries `"wave": "au-dec-2026"`; the page shows only rows with that value and
without `"status": "withdrawn"`. An earlier set of 16 global incidents was built first and
then dropped when the project narrowed to Australia (see `build/seed.py` and the build chat).

## The four figures

The page leads with four counts: **AI mentioned**, **AI confirmed**, **human factor (HACS)
mentioned** and **HACS confirmed**. For each incident, AI is confirmed, mentioned or none,
and the same goes for the human factor.

Confirmed is a subset of mentioned, so the "mentioned" figures count every incident that is
mentioned **or** confirmed. In the data, `ai.mentioned` stays true whenever `ai.confirmed` is true.

HACS means any human-factor risk: phishing, social engineering, voice phishing, IT help desk
compromise, insider, MFA fatigue or credential misuse. The specific type is kept in
`human[].type` as detail.

### Confirmed

The organisation or an official says so about this attack. A spokesperson quoted in the media
counts, even an unnamed one. A criminal group's own claim does not.

### Mentioned

An article covering this attack raises AI or a human factor (for this attack, or for the wave
of attacks it belongs to), but makes no firm link to this exact incident. General official
comments about the wave, such as the Prime Minister or the Australian Signals Directorate saying
AI is speeding up attacks, count as mentioned when they appear in an article that covers the
incident.

The Australian Cyber Security Centre alert about criminals posing as IT support on Microsoft
Teams counts as a human-factor mention for any incident whose coverage carries it. It is never
treated as confirmation.

### Not counted

- Ads and sidebars.
- The cause of a different named incident mentioned in a round-up.
- Advice to watch for scams or phishing after a breach.

AI being tricked by attackers counts as AI involvement, not as a human-factor risk.

## Sources

- The best source for the method sets `method_tier`: `primary` when the organisation or an
  official describes the method, otherwise `secondary`.
- Primary sources come first: company statements, stock exchange notices, regulator notices,
  court filings, government alerts.
- The Christian Science Monitor is not cited. Aggregators and AI-generated news sites are never
  used; if they are the only source for a claim, the row says so in `caveats`.
- Every URL must be a page actually read, and must start with `https://`. Notes are written in
  our own words.

## Record format

`data/incidents.json` is a JSON array, one object per incident:

```json
{
  "id": "2026-12-monash-ivf",            // YYYY-MM-<org-slug>, letters, digits and hyphens only
  "org": "Monash IVF",
  "sector": "Healthcare",
  "country": "Australia",
  "incident_date": "2026-12",            // YYYY-MM-DD, YYYY-MM, YYYY, or "" if no source states it
  "date_reported": "2026-12-08",         // first public report by the victim or an official body
  "method": "Plain-words account of how the attack happened, from the most reliable source.",
  "impact": "One sentence on what was affected.",
  "method_tier": "primary",              // primary | secondary | tertiary
  "human": [                              // one entry per risk type; omit types with nothing reported
    {"type": "social_engineering",       // phishing | social_engineering | vishing | help_desk | insider | mfa_fatigue | credential_misuse | other
     "status": "confirmed",              // confirmed | mentioned
     "note": "What the source says, in plain words.",
     "source": {"label": "...", "url": "https://...", "tier": "primary", "kind": "Company statement"}}
  ],
  "ai": {"mentioned": false, "confirmed": false, "note": "", "sources": []},
  "sources": [ {"label": "...", "url": "https://...", "tier": "primary", "kind": "..."} ],
  "caveats": ["Anything that could not be verified, and why."],
  "checked": "2026-12-12",               // date the sources were last read
  "demo": true,
  "wave": "au-dec-2026"
}
```

The comments above are for explanation only; the real file is plain JSON.

## How the data is updated

A scheduled scan runs every hour at 7 minutes past, from 8:07 AM to 9:07 PM Adelaide time, and is
paused overnight. It looks for newly reported
Australian incidents and new statements about ones already listed, checks primary sources,
codes them under the rules above and commits the changes to `data/incidents.json`. To hide a
row without losing it, remove it from the file; the commit history keeps the old version.

`build/au.py` rebuilds the 20 rows of 12 December 2026 and `build/seed.py` holds the earlier
global set that was dropped. Both are records of the build, not something the scan runs.
