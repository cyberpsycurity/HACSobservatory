# HACS Observatory: method and data format

This file explains how incidents are chosen, how each one is coded, and the format of
`data/incidents.json`. Anyone adding or correcting a row should follow it.

## Scope

Australian cyber incidents only, starting with the wave reported from 4 December 2026.
Every row carries `"wave": "au-dec-2026"`; the page shows only rows with that value and
without `"status": "withdrawn"`. An earlier set of 16 global incidents was built first and
then dropped when the project narrowed to Australia (see `build/seed.py` and the build chat).

## The four figures

In the incidents list a confirmed entry shows its `label`, a 2 to 4 word description of the method
(for example "Confirmed: IT staff impersonation"); leaning entries show just "Leaning".
On the page, **leaning** means mentioned but not yet confirmed (mentioned minus confirmed).
The data and this document keep the terms confirmed and mentioned.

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
- Phishing of customers that follows a breach, when nothing says it was how the attackers got in.
  These rows keep a human-factor status of none but carry a `followon_phishing` note, and the page
  shows them in amber ("phished after the breach") in the list, the day-by-day chart and the
  incident card. They are not counted in the four figures.

AI being tricked by attackers counts as AI involvement, not as a human-factor risk.

AI in impersonation attacks: impersonation attacks such as fake IT staff calls may use AI, for example
synthetic voices. We only count AI for an attack when reporting raises it, so these can be undercounted on
the AI side. The AI status of these rows is not changed on that possibility alone.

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
  "wave": "au-dec-2026",
  "location_city": "Melbourne", "location_state": "VIC", "location_basis": "HQ"   // see Location below
}
```

The comments above are for explanation only; the real file is plain JSON.

## Location (for the map)

Every incident carries a location so the map at the bottom of the page can place it.
Requested 12 Dec 2026: place local incidents where they hit, and national organisations at their head office.

```json
  "location_city": "Melbourne",          // required; a city or town name
  "location_state": "VIC",               // required; NSW | VIC | QLD | WA | SA | TAS | NT | ACT
  "location_basis": "HQ",                // required; "incident" or "HQ"
  "location_place": "Australia Post head office, Burnley",   // short description of the spot
  "location_source": {"label": "...", "url": "https://..."}, // where the HQ city was checked; omit for "incident" when obvious
  "location_note": "Optional caveat, e.g. several head offices listed.",
  "location_lat": -37.81, "location_lon": 144.96             // only for a city the page does not already know (see below)
```

- **incident**: the incident hit a specific place: a state or local government body, a hospital,
  a university campus, a regional council. Use that city.
- **HQ**: a national or multi-state organisation. Use the city of its head office. For an overseas
  company, use its Australian head office. For a federal department, use Canberra unless coverage
  puts the incident somewhere else.
- **Check the HQ city, don't guess.** Good sources: the company's own about or contact page, its
  annual report or ASX profile, or the ABN Lookup record (abr.business.gov.au). Put the one used in
  `location_source`. If sources disagree or list several head offices, pick the main one and say so in
  `location_note`.
- The page already knows these places: Sydney, Melbourne, Brisbane, Perth, Adelaide, Hobart, Darwin,
  Canberra, Gold Coast, Newcastle, Wollongong, Geelong, Sunshine Coast, Townsville, Cairns, Toowoomba,
  Ballarat, Bendigo, Launceston, Albury, Wodonga, Armidale, Port Macquarie, Lismore, Coffs Harbour,
  Wagga Wagga, Orange, Dubbo, Tamworth, Mackay, Rockhampton, Bundaberg, Alice Springs, Bunbury,
  Mildura, Mount Gambier, Whyalla, Devonport, Burnie. For any other place add `location_lat` and
  `location_lon` (decimal degrees of the town centre). Without them, the page puts the incident at
  the state capital and says so.

## Picks: "Who wins? AI vs HACS"

Friends back the side they think will win. This section is hidden on the public site for now; to
show it, remove `hidden` from the `picks` section in `index.html`. It shows only how many back each
side: no names and no stakes. The counts are updated by hand when the site owner gets them.

The file is `data/picks.json`.

It holds two counts:

```json
{"AI": 1, "HACS": 0}
```

The page works out the result itself from the incidents: the side with more confirmed incidents at
11:59 PM on 31 December 2026 (Adelaide time) wins, ties broken by mentions. Before then it shows who
is ahead. After the deadline it counts only incidents reported up to 31 December.

## Six-month baseline ("Before the wave")

A fixed comparison set of Australian attacks first reported from 4 June to 3 December 2026, the six
months before the wave. It was coded on 14 December 2026 and rechecked on 24 December 2026, under the same rules as the live data,
and kept in its own file, `data/baseline-6mo.json`, with `"wave": "au-baseline-jun-dec-2026"`. The
scan does not change it. The page draws it as a second bar under the live one, on the same scale
(twice its own number of attacks).

- **Included:** the organisation or an official confirmed the attack, and it was first reported in
  the window.
- **Left out:** claims with no confirmation, attacks first reported earlier, regulator penalties for
  old attacks, misdelivery or procedural errors, overseas firms with no confirmed Australian impact,
  and attacks already in the live data.
- **Judgement calls:** UWA (credential misuse confirmed: credentials exposed online by UWA's own
  error), Northern Sydney LHD (insider confirmed), RMS Cloud and Bookeasy (phishing mentioned: neither
  company says the scam messages came from its breach), OPAN (phishing confirmed: the incident was a
  scam appeal sent through its mailing system), Commonwealth Bank (insider confirmed: an EY graduate on
  secondment, charged by the AFP), Downies Collectables (AI mentioned: the criminals' data summary
  appeared AI-generated), Tixel (AI confirmed on
  the word of its breached analytics provider) and Kinatico (AI confirmed: its ASX notice of 27 November 2026 cites "limited external AI agent driven
  activity"). Coles was marked AI confirmed on 18 December
  2026, at the editor's call, after the ABC reported unnamed sources saying AI appeared to play a
  crucial role in its November hack; Coles declined to comment.
- **Likely gaps:** several news sites block automated reading, and small organisations that never
  confirmed an attack are left out by design, so the true count is higher. Coverage before the wave
  was thinner and less focused on AI, so "mentioned" figures are not fully like for like.

The 24 December recheck rebuilt the set from Cyber Daily's dated archive, ASX announcements,
organisations' own notices and government reports. It added the Productivity Commission, R.I.C
Publications, the Commonwealth Bank insider case and Downies Collectables, and removed Peninsula
Energy (the attack hit its US plant). `build/baseline/README.md` lists every change.

`build/baseline/rows.py` holds the rows and `build/baseline/build_baseline.py` rebuilds the file.

## How the data is updated

A scheduled scan runs every hour at 7 minutes past, from 8:07 AM to 9:07 PM Adelaide time, and is
paused overnight. It looks for newly reported
Australian incidents and new statements about ones already listed, checks primary sources,
codes them under the rules above and commits the changes to `data/incidents.json`. To hide a
row without losing it, set `"status": "withdrawn"` on it. The row stays in the file and the
page skips it.

`build/au.py` rebuilds the 20 rows of 12 December 2026 and `build/seed.py` holds the earlier
global set that was dropped. Both are records of the build, not something the scan runs.
