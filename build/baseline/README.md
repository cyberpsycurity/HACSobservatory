# Six-month baseline (before the wave)

What: the same four figures as the live election bar, for Australian cyber attacks first reported 4 Jun to 3 Dec 2026 (the six months before the current wave starting 4 Dec). The window is the coordinator's reading of "6 months prior".

## Files
- `baseline-6mo.json`: 71 incidents in the live row format, wave `au-baseline-jun-dec-2026`. Kept separate from `incidents.json`.
- `baseline-summary.json`: totals and a per-month breakdown.
- `baseline-bar.html`: proposed markup, CSS and `baselineBar()` for the repo thread to merge under the live bar.
- `rows.py` + `build_baseline.py`: source of the rows and the build script (`python3 build_baseline.py`).

## Figures (coded 14 Dec 2026, revised 24 Dec 2026 after an independent recount)
71 incidents. AI mentioned 8, confirmed 5. Human factor mentioned 7, confirmed 5.
Before the 24 Dec revision: 68 incidents; AI 7/5; human factor 5/4.
Live wave at the same date: 41 incidents. AI 17/2, human factor 13/2.

## Rules used
- Same four measures and rules as METHOD.md. Mentioned includes confirmed. A spokesperson counts as confirmation; a criminal group's claim does not.
- Included: the victim or an official confirmed an incident, and it was first reported in the window.
- Left out: claims with no confirmation; incidents first reported earlier (e.g. Generation Life, Australian Clinical Labs, BSP, EBR, Mosman Council, posted 26 May); regulator penalties for old incidents; misdelivery or procedural errors; overseas firms with no confirmed Australian impact; incidents already in the live data (Cabrini, Dan Murphy's, Crown Resorts, Village Roadshow, OFX December, Origin 1Bill, JCU).
- An account used by an outsider with no stated cause is not a human factor (as with Cabrini). Advice to watch for scams afterwards is not counted.

## Judgement calls (change any of these and rebuild)
- UWA: credential misuse confirmed (credentials exposed online by UWA's own error).
- Northern Sydney LHD: insider confirmed.
- RMS Cloud: phishing mentioned (was confirmed until 24 Dec 2026). RMS says it is investigating phishing messages that reference genuine booking details but does not say they came from its breach, the same evidence as Bookeasy.
- Bookeasy: phishing mentioned only; the QPWS notice reports scam messages about bookings but stops short of linking them to the stolen data.
- OPAN: phishing confirmed (added 24 Dec 2026). The incident itself was a scam donation appeal sent through OPAN's mailing system; OPAN does not say how the system was misused.
- Commonwealth Bank (EY graduate on secondment): insider confirmed on the AFP's charges, coded like Northern Sydney LHD. First reported 30 Jun 2026.
- Downies Collectables: AI mentioned because Cyber Daily says the criminals' summary of the data appeared AI-generated, the same basis as Virtual Ideas.
- R.I.C Publications: included on a weak confirmation (the company confirmed an unauthorised email sent through its website; the posted data was still under investigation).
- Tixel: AI confirmed on the word of Metabase, the breached provider ("required significant LLM capabilities").
- Kinatico: AI confirmed. The ASX notice of 27 Nov 2026 says "limited external AI agent driven activity" (read 24 Dec 2026).
- Coles (added 18 Dec 2026, editor's call): AI confirmed from the ABC's 18 Dec report citing two unnamed sources that AI appeared to play a crucial role; Coles declined to comment. HACS unchanged.

## How I searched
Candidate lists: Webber Insurance's breach list, a Reuters factbox (4 Dec), Wikipedia's 2026 Australian cyberattacks page, other public trackers. Each candidate was then checked against the organisation's statement or journalism quoting it (mostly Cyber Daily, ABC, iTnews, The Nightly). Aggregator and AI-written news sites were not used.

## Likely gaps
- Several news sites blocked automated reading (SMH, AFR, News Corp papers, 7News, Nine), so items covered only there may be missing.
- Not included because no readable confirmation was found: Cabcharge (November notice, source page could not be re-found), Albury Wodonga Health, Snowys, Airtasker, Townsville Christian College, Semantia, BetMakers, Sparky Direct, Crown Hotels, Chadwick Switchboards.
- Small organisations hit by ransomware that never confirmed are excluded by design, so the true count is higher.
- Coverage before the wave was thinner and less focused on AI, so "mentioned" is not fully like for like. Confirmed figures are the fairer comparison.
- Head office locations were not checked one by one; they are approximate and not needed for the bar.

## Independent recount (24 Dec 2026)
At the editor's request the baseline was rebuilt without the trackers above: Cyber Daily's dated archive pages read from 1 Jun to 18 Dec, ASX announcements, organisations' own notices and government reports. Changes applied:
- Added: Productivity Commission (10 Jun), R.I.C Publications (11 Jun), Commonwealth Bank EY graduate insider case (30 Jun), Downies Collectables (23 Jul).
- Removed: Peninsula Energy (the incident hit its US Lance plant; the company says its Australian systems were unaffected).
- Recoded: RMS Cloud to human factor mentioned; OPAN to human factor confirmed.
- Corrected: OFX reported date to the ASX release of 2 Oct (was 6 Oct); Kinatico now cites its ASX notice.
- Coles stays AI confirmed at the editor's call. Under the written rule (spokesperson, named or not) the ABC's two unnamed sources would make it mentioned.
The pre-revision files are kept in ../baseline-recheck/backup-before-apply/.
