# Baseline rows: (id, org, sector, reported, incident_date, method, impact, tier, human, ai, sources, caveats, loc)
# human: list of (type, status, note, src_index)  ai: (mentioned, confirmed, note, [src_index])
CD="Cyber Daily"
R=[]
def add(**k): R.append(k)
add(id="2026-06-camilla",org="Camilla",sector="Retail",rep="2026-06-04",inc="2026-04",
 method="An unauthorised party got into the network and took company data; the investigation linked it to the point-of-sale system. Camilla has not said how they got in.",
 impact="Customer names, emails, phone numbers and birth dates; no payment data, per Camilla.",tier="primary",
 src=[("Cyber Daily, 4 Jun 2026","https://www.cyberdaily.au/security/13698-australia-luxury-lifestyle-brand-camilla-confirms-cyber-incident","secondary","Journalism")],
 cav=["Detected in April, first reported 4 Jun."],loc=("Sydney","NSW","HQ",-33.87,151.21))
add(id="2026-06-uwa",org="University of Western Australia",sector="Education",rep="2026-06-08",inc="2026-05-28",
 method="Unauthorised external access to the Callista student information system, after system access credentials were 'unintentionally exposed online', per UWA.",
 impact="Student records in the Callista system.",tier="primary",
 human=[("credential_misuse","confirmed","UWA says system access credentials were 'unintentionally exposed online', creating the access pathway.",0)],
 src=[("UWA notice on the Callista security vulnerability","https://www.uwa.edu.au/Callista-security-vulnerability","primary","Organisation statement")],
 cav=["Judgement call: UWA does not say who exposed the credentials. Coded as credential misuse because the attackers used credentials that had leaked through UWA's own error."],loc=("Perth","WA","incident",-31.98,115.82))
add(id="2026-06-reynella-east-college",org="Reynella East College",sector="Education",rep="2026-06-09",inc="2026-06",
 method="A cyber security breach took down all of the school's computer systems. No method given; the Interlock group later claimed it.",
 impact="School IT systems offline for weeks; student and staff data later posted online by the attackers.",tier="primary",
 src=[("Cyber Daily, 11 Jun 2026 (quoting the SA Department for Education letter of 9 Jun)","https://www.cyberdaily.au/security/13731-parents-warned-after-cyber-security-breach-at-south-australia-s-reynella-east-college","secondary","Journalism")],
 cav=["A second incident at the school was reported in September; not counted separately because its source could not be opened."],loc=("Adelaide","SA","incident",-35.09,138.53))
add(id="2026-06-mackay-sugar",org="Mackay Sugar",sector="Agriculture and manufacturing",rep="2026-06-11",inc="2026-06",
 method="Cyber security incident affecting operations. No method given.",impact="Two sugar mills (Farleigh and Racecourse) halted.",tier="primary",
 src=[("Cyber Daily, 11 Jun 2026","https://www.cyberdaily.au/security/13734-two-mackay-sugar-mills-shut-down-following-cyber-incident","secondary","Journalism")],
 cav=[],loc=("Mackay","QLD","incident",-21.14,149.19))
add(id="2026-06-ochre-health",org="Ochre Health (Tuggeranong clinic)",sector="Healthcare",rep="2026-06-12",inc="2026-06",
 method="Unauthorised access to information through a third-party platform the clinic uses, per Ochre Health. The 2019 group claims data on 25,000+ patients.",
 impact="Patient data from the Tuggeranong clinic offered for sale.",tier="primary",
 src=[("Cyber Daily, 12 Jun 2026","https://www.cyberdaily.au/security/13740-exclusive-ochre-health-confirms-patient-data-from-its-tuggeranong-clinic-potentially-compromised","secondary","Journalism")],
 cav=["Ochre's warning about phishing emails is advice after the event, not counted."],loc=("Canberra","ACT","incident",-35.42,149.07))
add(id="2026-06-elina-clinic",org="Elina Medical Weight Loss Clinic",sector="Healthcare",rep="2026-06-19",inc="2026-06",
 method="Two of the clinic's HotDoc user accounts were logged into by an unknown third party, per the clinic. It has not said how the logins were obtained.",
 impact="Patient data; the 2019 group's claim of 28,000 patients is unverified.",tier="primary",
 src=[("Cyber Daily, 19 Jun 2026","https://www.cyberdaily.au/security/13778-exclusive-2019-claims-alleged-cyber-incident-on-melbourne-weight-loss-clinic","secondary","Journalism")],
 cav=["Accounts used by an outsider without a stated cause are not coded as a human factor (same rule as Cabrini in the live data)."],loc=("Glen Waverley","VIC","incident",-37.88,145.16))
add(id="2026-06-nsw-rfs",org="NSW Rural Fire Service",sector="Government",rep="2026-06-25",inc="2026-06",
 method="Cyber security incident involving ICT systems. No method given.",impact="Some mostly historical files may have been compromised; no operational impact.",tier="primary",
 src=[("Cyber Daily, 25 Jun 2026","https://www.cyberdaily.au/security/13809-exclusive-nsw-rural-fire-service-warns-members-of-cybersecurity-incident","secondary","Journalism")],
 cav=[],loc=("Sydney","NSW","HQ",-33.87,151.21))
add(id="2026-07-royal-foods",org="Royal Foods",sector="Food manufacturing",rep="2026-07-10",inc="2026-07",
 method="An unauthorised third party got into parts of the internal IT environment used for administration, per a spokesperson. The Gentlemen ransomware group listed the company.",
 impact="Internal administrative IT; intrusion isolated.",tier="primary",
 src=[("Cyber Daily, 10 Jul 2026","https://www.cyberdaily.au/security/13888-hacked-royal-foods-confirms-cyber-incident-following-the-gentlemen-ransomware-claims","secondary","Journalism")],
 cav=[],loc=("Brisbane","QLD","HQ",-27.47,153.03))
add(id="2026-07-lifeline",org="Lifeline Australia",sector="Community services",rep="2026-07-14",inc="2026-07",
 method="Some staff and volunteer information was accessed by an unauthorised party, per Lifeline, after data was posted on a hacking forum. No method given.",
 impact="Staff and volunteer details; no help-seeker data, per Lifeline.",tier="primary",
 src=[("Cyber Daily, 14 Jul 2026","https://www.cyberdaily.au/security/13894-data-breach-lifeline-australia-confirms-staff-data-compromised-following-hacking-claims","secondary","Journalism")],
 cav=[],loc=("Canberra","ACT","HQ",-35.28,149.13))
add(id="2026-07-partnered-health",org="Partnered Health",sector="Healthcare",rep="2026-07-15",inc="2026-06-23",
 method="A malicious actor accessed some data on the network, per the company. No method given.",impact="Patient names, dates of birth, addresses, Medicare or DVA numbers from some of 60+ clinics.",tier="primary",
 src=[("Cyber Daily, 16 Jul 2026","https://www.cyberdaily.au/security/13908-partnered-health-confirms-dozens-of-clinics-potentially-compromised-by-cyber-attack","secondary","Journalism")],
 cav=[],loc=("Melbourne","VIC","HQ",-37.81,144.96))
add(id="2026-07-go2-health",org="GO2 Health",sector="Healthcare",rep="2026-07-21",inc="2026",
 method="A phishing email gave an outsider access to one staff mailbox, per a GO2 Health spokesperson.",
 impact="About a year of archived email in one mailbox, including some DVA ID numbers.",tier="primary",
 human=[("phishing","confirmed","A GO2 Health spokesperson says a phishing email gave unauthorised access to one mailbox.",0)],
 src=[("Cyber Daily, 22 Jul 2026","https://www.cyberdaily.au/security/13944-go2-health-confirms-limited-data-breach-patient-data-remains-largely-secure","secondary","Journalism")],
 cav=["The company's statement is as quoted by Cyber Daily; first reported by the ABC on 21 Jul."],loc=("Brisbane","QLD","HQ",-27.47,153.03))
add(id="2026-07-nslhd-insider",org="Northern Sydney Local Health District",sector="Healthcare",rep="2026-07-25",inc="2026",
 method="A registered nurse employed by the district allegedly accessed and downloaded patient records without authorisation; NSW Police charged them on 25 Jul.",
 impact="Patient records; police say the data appears contained to the individual.",tier="primary",
 human=[("insider","confirmed","NSW Police charged a district nurse with accessing restricted data; the district stood the staff member down.",0)],
 src=[("ACS Information Age, 30 Jul 2026","https://ia.acs.org.au/article/2026/nsw-nurse-charged-over-alleged-data-breach.html","secondary","Journalism")],
 cav=["Judgement call: the district says this 'is not a cyber security attack'. Included because it is an unauthorised access to systems by an insider, a listed human-factor type. Drop it if insider cases should not count."],loc=("Sydney","NSW","incident",-33.80,151.18))
add(id="2026-07-cubepilot",org="CubePilot",sector="Technology",rep="2026-07-27",inc="2026-07",
 method="Security incident affecting some systems, per the CEO; the ERP portal was taken offline. No method given.",impact="Some systems offline.",tier="primary",
 src=[("Cyber Daily, 27 Jul 2026","https://www.cyberdaily.au/security/13959-exclusive-aussie-unmanned-systems-firm-cubepilot-boss-warns-of-security-incident","secondary","Journalism")],
 cav=[],loc=("Geelong","VIC","HQ",-38.15,144.36))
add(id="2026-07-origin-energy",org="Origin Energy",sector="Energy",rep="2026-07-22",inc="2026-07",
 method="Unauthorised access and disclosure of customer data, per Origin's ASX statement. No method given.",
 impact="About 900,000 current and former customers' names, contact details, dates of birth and account details.",tier="primary",
 src=[("Cyber Daily, 28 Jul 2026 (quoting Origin's ASX statement and CEO)","https://www.cyberdaily.au/security/13964-origin-energy-boss-confirms-almost-a-million-australians-compromised-by-data-breach","secondary","Journalism")],
 cav=["Separate from the Origin 1Bill incident in the live data."],loc=("Sydney","NSW","HQ",-33.87,151.21))
add(id="2026-07-court-services-victoria",org="Court Services Victoria",sector="Government (courts)",rep="2026-07-30",inc="2026-07",
 method="Unauthorised access to information used to link court participants to online hearings, per CSV. No method given; the 2019 group claimed it.",
 impact="Online hearing records from 2022 to 2026 for Magistrates' and Children's Court locations including Bendigo.",tier="primary",
 src=[("Cyber Daily, 30 Jul 2026","https://www.cyberdaily.au/security/13979-exclusive-court-services-victoria-confirms-bendigo-law-courts-data-breach-following-hacker-claims","secondary","Journalism")],
 cav=[],loc=("Bendigo","VIC","incident",-36.76,144.28))
add(id="2026-08-updoc",org="Updoc",sector="Healthcare (telehealth)",rep="2026-08-06",inc="2026-07-31",
 method="Unauthorised access through a third-party system Updoc uses, per the company.",impact="Names, emails and postal addresses.",tier="primary",
 src=[("Cyber Daily, 6 Aug 2026","https://www.cyberdaily.au/security/14009-updoc-says-a-cyber-incident-may-have-exposed-customer-data","secondary","Journalism")],
 cav=["Warnings about follow-on phishing are advice, not counted."],loc=("Sydney","NSW","HQ",-33.87,151.21))
add(id="2026-08-nick-scali",org="Nick Scali",sector="Retail",rep="2026-08-13",inc="2026-08",
 method="Major cyber security incident; systems taken offline, per Nick Scali's ASX statement. No method given.",impact="Orders processed by hand; no evidence of customer data access, per the company.",tier="primary",
 src=[("SmartCompany, 14 Aug 2026","https://www.smartcompany.com.au/retail/nick-scali-manually-processes-orders-cyber-breach-forced-systems-offline/","secondary","Journalism")],
 cav=[],loc=("Sydney","NSW","HQ",-33.87,151.21))
add(id="2026-08-ollies-place",org="Ollie's Place",sector="Retail",rep="2026-08-17",inc="2026-08",
 method="The Gentlemen ransomware group's name appeared on a point-of-sale computer, per the company. Cause not yet known.",impact="One point-of-sale device replaced.",tier="primary",
 src=[("Cyber Daily, 17 Aug 2026","https://www.cyberdaily.au/security/14052-exclusive-aussie-kidswear-brand-launches-investigation-following-hacker-claims","secondary","Journalism")],
 cav=[],loc=("Melbourne","VIC","HQ",-37.81,144.96))
add(id="2026-08-sia-medical",org="SIA Medical Centre",sector="Healthcare",rep="2026-08-18",inc="2026-08",
 method="Unauthorised access to part of its systems, per a spokesperson; Rhysida ransomware claimed it. No method given.",impact="Patient information being assessed.",tier="primary",
 src=[("Cyber Daily, 18 Aug 2026","https://www.cyberdaily.au/security/14058-exclusive-sia-medical-centre-confirms-it-is-investigating-cyber-incident-involving-patient-data","secondary","Journalism")],
 cav=[],loc=("Essendon","VIC","incident",-37.75,144.92))
add(id="2026-08-quest",org="Quest Apartment Hotels",sector="Hospitality",rep="2026-08-19",inc="2026",
 method="Unauthorised access to a database system through a vulnerability at a third-party technology provider, per Quest.",
 impact="About 1.99 million customers; 46,727 card numbers with CVVs, passport and licence numbers.",tier="primary",
 src=[("Cyber Daily, 22 Sep 2026","https://www.cyberdaily.au/security/14215-quest-hotels-data-breach-almost-two-million-impacted-almost-50-000-credit-cards-compromised","secondary","Journalism")],
 cav=["A second Quest exposure via the RMS booking platform was reported in late October; treated as part of the RMS row."],loc=("Melbourne","VIC","HQ",-37.81,144.96))
add(id="2026-08-hachette-ads",org="Hachette Australia (Alliance Distribution Services)",sector="Publishing and distribution",rep="2026-08-27",inc="2026-07-18",
 method="Unauthorised activity on the distribution subsidiary's systems, per Hachette. No method given.",impact="Book distribution disrupted for weeks.",tier="primary",
 ai=(True,False,"The ABC article quotes an RMIT academic saying incidents will rise as criminals use AI. Not linked to this attack.",[0]),
 src=[("ABC News, 27 Aug 2026","https://www.abc.net.au/news/2026-08-27/cyber-attack-targets-hachette-bookshops-authors-struggling/107081122","secondary","Journalism")],
 cav=[],loc=("Sydney","NSW","HQ",-33.87,151.21))
add(id="2026-08-sharp-motor-group",org="Sharp Motor Group",sector="Automotive retail",rep="2026-08-28",inc="2026-08",
 method="Its third-party IT provider was involved in a cyber incident, per the company; Storm ransomware claimed it.",impact="Leaked data reportedly includes user IDs and passwords.",tier="primary",
 src=[("Cyber Daily, 28 Aug 2026","https://www.cyberdaily.au/security/14111-exclusive-sharp-motor-group-confirms-third-party-cyber-incident-in-wake-of-ransomware-claims","secondary","Journalism")],
 cav=[],loc=("Tweed Heads","NSW","HQ",-28.18,153.54))
add(id="2026-09-mathspace",org="Mathspace",sector="Education technology",rep="2026-09-03",inc="2026-08-10",
 method="An unidentified attacker exploited an unpatched vulnerability in Mathspace's self-hosted Metabase reporting tool, per Mathspace.",
 impact="About 1.08 million students, staff and parents in Australia and New Zealand.",tier="primary",
 src=[("Cyber Daily, 7 Sep 2026","https://www.cyberdaily.au/security/14148-breached-tutoring-platform-mathspace-says-1m-plus-aussies-implicated-by-data-breach","secondary","Journalism")],
 cav=[],loc=("Sydney","NSW","HQ",-33.87,151.21))
add(id="2026-09-way-forward",org="Way Forward",sector="Community services",rep="2026-09-09",inc="2026-09",
 method="Cyber incident at an external provider of its customer management platform, per Way Forward.",impact="Client payments suspended.",tier="primary",
 src=[("Cyber Daily, 10 Sep 2026","https://www.cyberdaily.au/security/14173-exclusive-not-for-profit-way-forward-suspends-payments-following-external-cyber-incident","secondary","Journalism")],
 cav=[],loc=("Melbourne","VIC","HQ",-37.81,144.96))
add(id="2026-09-sharp-office",org="Sharp Office",sector="Business services",rep="2026-09-09",inc="2026-09",
 method="Cyber incident affecting parts of its systems, per the company; The Gentlemen ransomware group listed it. No method given.",impact="Systems restored after containment.",tier="primary",
 src=[("Cyber Daily, 9 Sep 2026","https://www.cyberdaily.au/security/14162-exclusive-the-gentlemen-strike-sharp-office-as-company-confirms-incident-investigation","secondary","Journalism")],
 cav=[],loc=("Newcastle","NSW","HQ",-32.93,151.78))
add(id="2026-09-penfold-motors",org="Penfold Motors",sector="Automotive retail",rep="2026-09-07",inc="2026-09",
 method="An unauthorised party accessed data held by an external software provider, per Penfold; Storm ransomware claimed it.",impact="Customer contact, vehicle and servicing details.",tier="primary",
 src=[("Cyber Daily, 14 Sep 2026","https://www.cyberdaily.au/security/14179-exclusive-penfold-motors-latest-car-dealer-to-fall-victim-to-the-storm-ransomware-group","secondary","Journalism")],
 cav=["Possibly linked to the Auto-IT incident (same group, same week), but no source says so."],loc=("Melbourne","VIC","HQ",-37.81,144.96))
add(id="2026-09-auto-it",org="Auto-IT",sector="Technology (dealer software)",rep="2026-09-15",inc="2026-09",
 method="Unauthorised use of a third-party remote monitoring and management tool, per Auto-IT; Storm ransomware named some of its customers.",impact="Business data of a small number of dealer customers.",tier="primary",
 src=[("Cyber Daily, 15 Sep 2026","https://www.cyberdaily.au/security/14188-exclusive-aussie-software-firm-auto-it-confirms-customers-compromised-by-storm-ransomware-attack","secondary","Journalism")],
 cav=[],loc=("Melbourne","VIC","HQ",-37.81,144.96))
add(id="2026-09-macquarrie-corporation",org="Macquarrie Corporation",sector="Business services",rep="2026-09-11",inc="2026-09",
 method="Unauthorised access to some systems through one of its external technology providers, per the company.",impact="Some systems; affected people being notified.",tier="primary",
 src=[("Insurance Business, 11 Sep 2026","https://www.insurancebusinessmag.com/au/news/cyber/ransomware-attack-reaches-victorian-business-through-external-technology-provider-589451.aspx","secondary","Journalism")],
 cav=[],loc=("Port Melbourne","VIC","HQ",-37.84,144.94))
add(id="2026-09-james-fallon-high-school",org="James Fallon High School (NSW Department of Education)",sector="Education",rep="2026-09-17",inc="2026-09",
 method="A cyber data breach was identified, per a department spokesperson; early findings put the source outside NSW. No method given.",impact="School data; families warned.",tier="primary",
 src=[("The Border Mail, Sep 2026","https://www.bordermail.com.au/story/9357299/james-fallon-high-school-hit-by-data-breach-after-cyber-attack/","secondary","Journalism")],
 cav=["Article date not shown; it refers to a 17 Sep update."],loc=("Albury","NSW","incident",-36.08,146.92))
add(id="2026-09-stake",org="Stake",sector="Financial services",rep="2026-09-21",inc="2026-09",
 method="Cyber incident inside the environment of US broker DriveWealth, which holds Stake Wall St customer data, per Stake. Stake's own systems were not affected.",
 impact="Names, contact details, tax status and account snapshots for some customers.",tier="primary",
 src=[("Stake, DriveWealth data security incident notice","https://hellostake.com/au/blog/stake-updates/drivewealth-data-security-incident","primary","Company statement")],
 cav=[],loc=("Sydney","NSW","HQ",-33.87,151.21))
add(id="2026-09-medicare-openai-agent",org="Services Australia (Medicare Statistics Reporting Service)",sector="Government",rep="2026-09-24",inc="2026-06-18",
 method="An OpenAI AI agent under test got around access blocks on the public Medicare statistics portal and read public and non-public files, per the Prime Minister and the government's rapid review.",
 impact="Non-public program data; no personal Medicare details, per the government.",tier="primary",
 ai=(True,True,"The Prime Minister announced that an OpenAI AI agent accessed the portal without authorisation; the government's rapid review confirms it.",[0,1]),
 src=[("PM&C rapid review: overview of the incident","https://www.pmc.gov.au/resources/rapid-review-australian-government-arrangements-ai-driven-cyber-incident/overview-incident","primary","Government report"),
      ("ABC News, 24 Sep 2026","https://www.abc.net.au/news/2026-09-24/ai-agent-accessed-australian-government-site-pm-says/107189078","secondary","Journalism")],
 cav=["Activity on three other sites (AIHW, NSW BOCSAR, Victorian Health) was later called normal access to public information, so they are not counted."],loc=("Canberra","ACT","HQ",-35.28,149.13))
add(id="2026-09-rx-management",org="Rx Management (pharmacy group)",sector="Healthcare (pharmacy)",rep="2026-09-25",inc="2026",
 method="Ransomware attack on a pharmacy management group, per the report. No entry method given.",impact="Up to about 109,000 patients, per a Services Australia estimate.",tier="secondary",
 src=[("AJP, 25 Sep 2026","https://ajp.com.au/news/pharmacy-issues-apology-over-data-breach/","secondary","Journalism")],
 cav=["Weak source: only the visible part of a paywalled article was read; the group is named Rx Management by the Webber Insurance list, not by the text read."],loc=("Sydney","NSW","HQ",-33.87,151.21))
add(id="2026-09-qld-customer-services",org="Queensland Department of Customer Services, Open Data and Small and Family Business",sector="Government",rep="2026-09-30",inc="2025-07",
 method="A third-party messaging service was misused to send a large number of unauthorised SMS messages for financial gain, per a department spokesperson.",impact="$809,000 in public money lost.",tier="primary",
 src=[("ABC News, 30 Sep 2026","https://www.abc.net.au/news/2026-09-30/qld-government-customer-services-department-cyber-attack/107207128","secondary","Journalism")],
 cav=["Happened in July 2025; first made public in the department's annual report in September 2026."],loc=("Brisbane","QLD","HQ",-27.47,153.03))
add(id="2026-10-nsw-npws-openai-agent",org="NSW National Parks and Wildlife Service",sector="Government",rep="2026-10-02",inc="2026-06",
 method="An OpenAI AI agent reached a National Parks web application holding historical fire data, per the NSW Government, which says OpenAI validated and reported it on 1 Oct.",
 impact="Historical fire data; no personal information found to be accessed.",tier="primary",
 ai=(True,True,"The NSW Government says the access was by an OpenAI agent and was validated by OpenAI.",[0]),
 src=[("iTnews, 4 Oct 2026 (quoting the NSW Government)","https://www.itnews.com.au/news/nsw-national-parks-web-app-accessed-by-openai-agent-629402","secondary","Journalism")],
 cav=["iTnews notes it is unclear how the agent misbehaved, since it reportedly reached only public information."],loc=("Sydney","NSW","HQ",-33.87,151.21))
add(id="2026-10-ofx",org="OFX Group",sector="Financial services",rep="2026-10-02",inc="2026-10",
 method="A cyber criminal accessed some client and non-client data, per OFX's ASX statement. No method given.",impact="Client and job applicant data; no access to funds found.",tier="primary",
 src=[("Cyber Daily, 7 Oct 2026","https://www.cyberdaily.au/security/14269-asx-listed-fintech-firm-discloses-cyber-incident-impacting-client-data","secondary","Journalism"),
      ("Market Index listing of OFX's ASX announcement 'Cybersecurity incident', 2 Oct 2026","https://www.marketindex.com.au/asx/ofx/announcements/cybersecurity-incident-2A1701353","secondary","Stock exchange notice listing")],
 cav=["The live data has a separate OFX row reported 11 Dec.","Reported date set to the ASX release of 2 Oct 2026 in the 24 Dec recount (was 6 Oct)."],checked="2026-12-24",loc=("Sydney","NSW","HQ",-33.87,151.21))
add(id="2026-10-mandurah-ses",org="Mandurah State Emergency Service",sector="Emergency services",rep="2026-10-13",inc="2026-10",
 method="Unauthorised access to one server, per the unit (notified by the WA Office of Digital Government on 5 Oct); The Gentlemen ransomware group listed it.",impact="Pre-2022 historical records, some published online.",tier="primary",
 src=[("Cyber Daily, 14 Oct 2026","https://www.cyberdaily.au/security/14294-exclusive-mandurah-ses-confirms-operations-unaffected-by-ransomware-attack","secondary","Journalism")],
 cav=[],loc=("Mandurah","WA","incident",-32.53,115.72))
add(id="2026-10-st-andrews-hospital",org="St Andrew's Hospital",sector="Healthcare",rep="2026-10-08",inc="2026-10",
 method="A subset of data was downloaded from the hospital's servers, per its chief information officer. No method given.",impact="Personal and medical information of a group of people.",tier="primary",
 src=[("ABC News, 8 Oct 2026","https://www.abc.net.au/news/2026-10-08/group-of-individuals-impacted-by-st-andrews-hospital-data-breach/107243514","secondary","Journalism")],
 cav=[],loc=("Adelaide","SA","incident",-34.93,138.6))
add(id="2026-10-all-souls-st-gabriels",org="All Souls St Gabriels School",sector="Education",rep="2026-10-12",inc="2026-10",
 method="An unauthorised party accessed part of the school's systems, per the school, after The Gentlemen ransomware group listed it. No method given.",impact="School systems; parents and staff informed.",tier="primary",
 src=[("Cyber Daily, 13 Oct 2026","https://www.cyberdaily.au/security/14287-exclusive-all-souls-st-gabriels-school-investigating-cyber-incident-in-wake-of-ransomware-claims","secondary","Journalism")],
 cav=[],loc=("Charters Towers","QLD","incident",-20.08,146.26))
add(id="2026-10-icon-cancer-centre",org="Icon Oncology Group",sector="Healthcare",rep="2026-10-12",inc="2026-10",
 method="Unauthorised access to some patient information held on a supplier's system, per Icon's notice. No method given.",impact="Patient correspondence documents; the 2019 group claims 31,000+ documents.",tier="primary",
 src=[("Cyber Daily, 12 Oct 2026","https://www.cyberdaily.au/security/14285-exclusive-australian-patient-data-compromised-in-icon-cancer-centre-hack","secondary","Journalism")],
 cav=[],loc=("Brisbane","QLD","HQ",-27.47,153.03))
add(id="2026-10-opan",org="Older Persons Advocacy Network (OPAN)",sector="Community services",rep="2026-10-12",inc="2026-09-11",
 method="A fake donation appeal was sent to OPAN's mailing list through its third-party mailing system, per OPAN. It has not said how the system was misused.",impact="Mailing list recipients received a scam appeal.",tier="primary",
 human=[("phishing","confirmed","OPAN says an unauthorised email asking for donations, which did not come from OPAN, was sent to its mailing list through its own mailing system; it reported this to the National Anti-Scam Centre.",0)],
 src=[("OPAN cyber incident update, 12 Oct 2026","https://opan.org.au/2026/10/12/cyber-incident-update/","primary","Organisation statement")],
 cav=["Judgement call (recount 24 Dec 2026): the incident itself was a scam appeal aimed at people on the mailing list, so it is coded as phishing confirmed. OPAN does not say how its mailing system was misused."],checked="2026-12-24",loc=("Brisbane","QLD","HQ",-27.47,153.03))
add(id="2026-10-poole-group",org="Poole Group",sector="Construction and engineering",rep="2026-10-15",inc="2026-10",
 method="Cyber incident affecting part of its IT environment, per a spokesperson; LockBit listed it. No method given.",impact="Part of the IT environment; contained.",tier="primary",
 src=[("Cyber Daily, 16 Oct 2026","https://www.cyberdaily.au/security/14307-exclusive-poole-group-investigating-lockbit-ransomware-attack","secondary","Journalism")],
 cav=[],loc=("Sunshine Coast","QLD","HQ",-26.65,153.07))
add(id="2026-10-napoleon-perdis",org="Napoleon Perdis",sector="Retail",rep="2026-10-17",inc="2025-11",
 method="Its customer-records provider Retail Express was attacked; an unauthorised party had access from November 2025 to June 2026, per Retail Express.",impact="About 339,055 customer records.",tier="primary",
 src=[("ABC News, 17 Oct 2026","https://www.abc.net.au/news/2026-10-17/napoleon-perdis-cyber-attack-cosmetics-company-300000/107279426","secondary","Journalism")],
 cav=["Retail Express confirmed in August; first public report found is 17 Oct."],loc=("Sydney","NSW","HQ",-33.87,151.21))
add(id="2026-10-canva",org="Canva",sector="Technology",rep="2026-10-19",inc="2026-10",
 method="Unauthorised access to Canny, a third-party feedback tool, reached enterprise customer records through its link to Canva's Salesforce account, per Canva.",impact="Business contact details and documents for some enterprise customers.",tier="primary",
 src=[("Cyber Daily, 19 Oct 2026","https://www.cyberdaily.au/security/14317-exclusive-aussie-software-giant-canva-confirms-third-party-data-incident","secondary","Journalism")],
 cav=[],loc=("Sydney","NSW","HQ",-33.87,151.21))
add(id="2026-10-virtual-ideas",org="Virtual Ideas",sector="Design and visualisation",rep="2026-10-22",inc="2026-09-27",
 method="Ransomware group Lamashtu claims to have stolen and published 35 GB; the company confirms an incident. No method given.",impact="Company data published.",tier="primary",
 ai=(True,False,"Cyber Daily says the hackers' summary of the stolen data 'appears to be generated by AI'. The company has not said AI was used.",[0]),
 src=[("Cyber Daily, 22 Oct 2026","https://www.cyberdaily.au/security/14337-exclusive-sydney-based-visualisation-firm-virtual-ideas-hit-by-lamashtu-ransomware-attack","secondary","Journalism")],
 cav=[],loc=("Sydney","NSW","HQ",-33.87,151.21))
add(id="2026-10-bathurst-rsl",org="Bathurst RSL Club",sector="Hospitality",rep="2026-10-26",inc="2026-10",
 method="Cyber security incident after the Qilin ransomware group listed the club, per the club. No method given.",impact="Documents published by the group; gaming and membership systems unaffected.",tier="primary",
 src=[("Cyber Daily, 26 Oct 2026","https://www.cyberdaily.au/security/14349-exclusive-bathurst-rsl-says-cyber-incident-contained-after-qilin-ransomware-attack","secondary","Journalism")],
 cav=[],loc=("Bathurst","NSW","incident",-33.42,149.58))
add(id="2026-10-rms-cloud",org="RMS Cloud (hotel and holiday park booking platform)",sector="Technology (hospitality software)",rep="2026-10-27",inc="2026-10",
 method="Guest names, contacts and booking details were accessed at RMS Cloud; scammers then used the real booking details in WhatsApp, SMS and email messages asking guests for card details, per RMS Cloud and BIG4. How RMS was breached is not stated.",
 impact="Guests of BIG4, Reflections, G'day Parks and others; 62 scam reports to the National Anti-Scam Centre in three days.",tier="primary",
 human=[("phishing","mentioned","RMS Cloud says it is investigating phishing messages that reference genuine booking information, but does not say the details came from its breach.",0)],
 src=[("Insurance Business, 27 Oct 2026","https://www.insurancebusinessmag.com/au/news/cyber/booking-platform-hack-exposes-thirdparty-cyber-risk-across-australian-tourism-sector-595078.aspx","secondary","Journalism"),
      ("The Nightly, 29 Oct 2026","https://thenightly.com.au/australia/australian-travellers-targeted-in-sophisticated-hotel-booking-scam-after-rms-cloud-cyberattack-c-23086663","secondary","Journalism")],checked="2026-12-24",
 cav=["Recoded to mentioned in the 24 Dec 2026 recount to match Bookeasy, which rests on the same kind of evidence: neither company says the scam messages came from its breach, and the phishing came after the breach rather than as the way in.",
      "Qantas Hotels and Capella Sydney guests got similar WhatsApp phishing in September (Qantas confirmed phishing attempts); no source links that to RMS, and no system breach was confirmed, so it is not a separate row."],loc=("Melbourne","VIC","HQ",-37.81,144.96))
FB=("Reuters factbox 'Australian cyber breaches mount in 2026', as carried by The Standard","https://thestandard.com.hk/world/article/351105/Australian-cyber-breaches-mount-in-2026","secondary","Journalism")
add(id="2026-08-oz-hair-and-beauty",org="Oz Hair and Beauty",sector="Retail",rep="2026-08-18",inc="2026-08",
 method="The xpl0itrs group claimed 2.1 million customer records; the company said its investigation so far shows the data was held by an unnamed third-party provider. No method given.",impact="Customer records claimed (names, contacts, addresses, partial gift card numbers); not verified.",tier="primary",
 src=[("Cyber Daily, 18 Aug 2026","https://www.cyberdaily.au/security/14061-exclusive-oz-hair-and-beauty-confirms-cyber-incident","secondary","Journalism")],
 cav=["The company only confirmed that the claim relates to a third-party provider's data, which is a weak confirmation."],loc=("Gold Coast","QLD","HQ",-28.00,153.43))
add(id="2026-08-tixel",org="Tixel",sector="Ticketing",rep="2026-08-29",inc="2026-08-03",
 method="Its analytics provider Metabase was briefly accessed through a previously unknown flaw in Metabase's cloud service, per Tixel and Metabase.",impact="Customer email addresses and mobile numbers.",tier="primary",
 ai=(True,True,"Metabase, the breached provider, said it believes the attack 'required significant LLM capabilities'.",[0]),
 src=[("The Nightly, 29 Aug 2026","https://thenightly.com.au/australia/second-hand-ticket-marketplace-tixel-confirms-customer-information-stolen-in-data-breach-c-22794553","secondary","Journalism")],
 cav=["Judgement call: the AI statement comes from the provider that was breached, not Tixel itself, and is worded as a belief. Coded confirmed because it is the breached organisation's own finding; change to mentioned if only the victim's own word should count.","Tixel's warning about phishing is advice after the event, not counted."],loc=("Melbourne","VIC","HQ",-37.81,144.96))
add(id="2026-09-nol8-mighty-kingdom",org="NOL8 (Mighty Kingdom Games)",sector="Technology (games)",rep="2026-09-11",inc="2026-09",
 method="A contained incident limited to a system used in game development at its subsidiary Mighty Kingdom, per NOL8. No method given.",impact="One game development system.",tier="primary",
 src=[FB],cav=[],loc=("Adelaide","SA","HQ",-34.93,138.60))
add(id="2026-09-st-james-anglican-school",org="St James' Anglican School",sector="Education",rep="2026-09-14",inc="2026-09",
 method="The school confirmed it is investigating a cyber incident after the ThreeAM ransomware group listed it. No method given.",impact="School data claimed by the group.",tier="primary",
 src=[("Cyber Daily, Sep 2026","https://www.cyberdaily.au/security/14253-exclusive-wa-s-st-james-anglican-school-investigating-cyber-incident-in-wake-of-ransomware-claims","secondary","Journalism")],
 cav=[],loc=("Alkimos","WA","incident",-31.63,115.69))
add(id="2026-10-campbelltown-anglican-schools",org="Campbelltown Anglican Schools Council (St Peter's Anglican College)",sector="Education",rep="2026-10-22",inc="2026-10",
 method="The council confirmed it is investigating a cyber incident after ransomware claims. No method given.",impact="School data claimed by the group.",tier="primary",
 src=[("Cyber Daily, Oct 2026","https://cyberdaily.au/security/14340-exclusive-campbelltown-anglican-schools-council-investigating-cyber-incident-following-ransomware-claims","secondary","Journalism")],
 cav=[],loc=("Campbelltown","NSW","incident",-34.07,150.82))
add(id="2026-11-qantas-amadeus",org="Qantas (Amadeus booking system)",sector="Aviation",rep="2026-11-03",inc="2026-09",
 method="Unauthorised access to a system at Amadeus, the global travel technology provider, contained in September, per Qantas. No method given; Amadeus reset passwords as a containment step.",impact="Some Qantas booking details being assessed; Qantas says its own systems were not affected.",tier="primary",
 src=[("Cyber Daily, 3 Nov 2026","https://www.cyberdaily.au/security/14385-qantas-customer-data-possibly-exposed-in-amadeus-hack","secondary","Journalism")],
 cav=["The password reset is a containment step, not a stated cause, so no human factor is coded."],loc=("Sydney","NSW","HQ",-33.87,151.21))
add(id="2026-11-first-state-auctions",org="First State Auctions",sector="Retail (auctions)",rep="2026-11-03",inc="2026-10",
 method="Customer data affected by a cyber incident, per the company. No method given.",impact="Customer data.",tier="primary",
 src=[("Cyber Daily, Nov 2026","https://www.cyberdaily.au/security/14393-exclusive-sydney-based-first-state-auctions-customer-data-impacted-by-cyber-incident","secondary","Journalism")],
 cav=[],loc=("Sydney","NSW","HQ",-33.87,151.21))
add(id="2026-11-nsw-health-server",org="NSW Health",sector="Government (health)",rep="2026-11-04",inc="2026-10-30",
 method="A cyber breach affecting an isolated server within NSW Health, per Cyber Security NSW; declared a major incident and investigated by police. No method given.",impact="No patient data affected at that time, per Cyber Security NSW.",tier="primary",
 src=[("The New Daily, 4 Nov 2026","https://www.thenewdaily.com.au/news/state/nsw/2026/11/04/health-department-hacked","secondary","Journalism")],
 cav=[],loc=("Sydney","NSW","HQ",-33.87,151.21))
add(id="2026-11-epichealth",org="Epichealth Medical Clinics",sector="Healthcare",rep="2026-11-05",inc="2026-10",
 method="The clinic group confirmed a data breach linked to a ransomware attack. No method given.",impact="Patient data.",tier="primary",
 src=[("Cyber Daily, Nov 2026","https://www.cyberdaily.au/security/14406-exclusive-epichealth-medical-clinics-confirms-ransomware-related-data-breach","secondary","Journalism")],
 cav=[],loc=("Ocean Grove","VIC","incident",-38.26,144.52))
add(id="2026-11-who-gives-a-crap",org="Who Gives A Crap",sector="Retail",rep="2026-11-08",inc="2026-10-30",
 method="An unauthorised party got into systems run by its US-based marketing software provider, per the company. No method given.",impact="Customer names, emails, phone numbers, addresses and total spend.",tier="primary",
 src=[("The Nightly, 8 Nov 2026","https://thenightly.com.au/australia/who-gives-a-crap-customers-caught-up-in-data-breach-after-third-party-provider-hacked-c-23131666","secondary","Journalism")],
 cav=["The CEO's warning about phishing using real details is advice after the event, not counted."],loc=("Melbourne","VIC","HQ",-37.81,144.96))
add(id="2026-11-calvary-christian-college",org="Calvary Christian College",sector="Education",rep="2026-11-10",inc="2026-11",
 method="The college confirmed it is investigating a cyber incident; Qilin listed it. No method given.",impact="School data claimed by the group.",tier="primary",
 src=[("Cyber Daily, Nov 2026","https://www.cyberdaily.au/security/14423-exclusive-townsville-s-calvary-christian-college-investigating-cyber-incident","secondary","Journalism")],
 cav=[],loc=("Townsville","QLD","incident",-19.26,146.82))
add(id="2026-11-bookeasy-qpws",org="Bookeasy (Queensland National Parks Booking Service and others)",sector="Technology (tourism bookings)",rep="2026-11-11",inc="2026-10-28",
 method="An unauthorised third party accessed Bookeasy's booking platform between 28 Oct and 1 Nov and took booking information, per the Queensland Parks and Wildlife Service. No method given.",impact="Customer contact and booking details; no card or ID details, per QPWS.",tier="primary",
 human=[("phishing","mentioned","QPWS says customers have received fake invoices and scam emails, texts and WhatsApp messages that refer to their bookings, but does not firmly link them to the stolen data.",0)],
 src=[("Queensland Parks and Wildlife Service security update","https://parks.qld.gov.au/contactus/important-security-update","primary","Government statement")],
 cav=["The notice says some scam messages refer to genuine booking details but stops short of saying they used the stolen data, so this is mentioned, not confirmed. RMS Cloud is coded the same way."],checked="2026-12-24",loc=("Brisbane","QLD","notice",-27.47,153.03))
add(id="2026-11-vcaa",org="Victorian Curriculum and Assessment Authority",sector="Government (education)",rep="2026-11-12",inc="2026-11-12",
 method="The VCAA homepage was defaced, per its CEO. The attacker's claims about stolen exams and printer providers are unverified and rejected by the VCAA.",impact="Website defaced; no evidence of exam papers or sensitive data accessed, per the VCAA.",tier="primary",
 src=[("Cyber Daily, 12 Nov 2026","https://www.cyberdaily.au/security/14436-breached-hacker-defaces-vcaa-website-says-exams-sold-to-students","secondary","Journalism")],
 cav=[],loc=("Melbourne","VIC","HQ",-37.81,144.96))
add(id="2026-11-coles",org="Coles Group",sector="Retail",rep="2026-11-16",inc="2026-11",
 method="Coles said it was investigating a cyber security incident and gave no method. The ABC later reported (18 Dec 2026, unnamed sources) that the attack began late on 13 Nov, that the believed entry point was a worker safety training induction portal, and that the intruder then reached multiple servers and dozens of user credentials.",impact="No evidence that customer, team or supplier data was compromised, per Coles. The ABC reported wider operational disruption than Coles disclosed.",tier="primary",
 ai=(True,True,"The ABC reports the hack is 'believed to be Australia's first known AI-assisted hack': two unnamed sources with knowledge of the incident said AI 'appeared to play a crucial role'. Coles declined to comment on the claims. Marked confirmed at the editor's call (18 Dec 2026) on unnamed-source reporting, not a company statement.",[2]),
 ai_label="AI-assisted hack",
 src=[("Cyber Daily, 16 Nov 2026","https://www.cyberdaily.au/security/14446-breached-australian-supermarket-giant-coles-investigating-cyber-security-incident","secondary","Journalism"),FB,
      ("ABC News (Cam Wilson), 18 Dec 2026","https://www.abc.net.au/news/2026-12-18/coles-supermarket-ai-cyber-attack-bigger-than-reported/107512394","secondary","Journalism (unnamed sources)")],
 cav=["AI involvement rests on unnamed sources reported by the ABC on 18 Dec 2026; Coles declined to comment.","The ABC report does not mention phishing, social engineering or any other human factor, so HACS is unchanged."],loc=("Melbourne","VIC","HQ",-37.82,145.06))
add(id="2026-11-gratifii",org="Gratifii",sector="Technology (rewards and gift cards)",rep="2026-11-16",inc="2026-11",
 method="An industry-wide incident affected its Gratifii Connect gift card service, per Gratifii. No method given.",impact="No customer or client data accessed, per Gratifii.",tier="primary",
 src=[FB],cav=[],loc=("Sydney","NSW","HQ",-33.87,151.21))
add(id="2026-11-optimizely-au-sites",org="Australian brands using Optimizely (incl. Vodafone and HSBC Australia)",sector="Telecommunications and banking",rep="2026-11-18",inc="2026-11",
 method="Malicious code was injected through the Optimizely website testing tool into checkout pages of client sites; the Australian brands paused it. Optimizely says the attacker abused its signup flow.",impact="Card skimming code ran on some sites; no confirmed customer data loss for the Australian brands.",tier="primary",
 src=[("iTnews, Nov 2026","https://www.itnews.com.au/news/hijacked-website-testing-tool-plants-card-skimmer-on-australian-brands-sites-630407","secondary","Journalism")],
 cav=["One row for the Australian brands caught up in the same supplier attack.","Abuse of a signup flow is not one of the human-factor types, so no human factor is coded."],loc=("Sydney","NSW","HQ",-33.87,151.21))
add(id="2026-11-bell-financial",org="Bell Financial Group",sector="Financial services",rep="2026-11-20",inc="2026-11",
 method="Unauthorised access in a data security incident, per Bell Financial. No method given.",impact="Some client data likely accessed.",tier="primary",
 src=[("iTnews, 20 Nov 2026","https://www.itnews.com.au/news/australias-bell-financial-says-some-client-data-likely-accessed-630479","secondary","Journalism"),FB],
 cav=["The full iTnews article is paywalled; the visible text gives no method."],loc=("Melbourne","VIC","HQ",-37.81,144.96))
add(id="2026-11-tca-accountants",org="TCA Accountants and Bookkeepers",sector="Professional services",rep="2026-11-24",inc="2026-11",
 method="The firm confirmed an incident after the HYFLOCK ransomware group listed it. No method given.",impact="Client data claimed by the group.",tier="primary",
 src=[("Cyber Daily, Nov 2026","https://www.cyberdaily.au/security/14487-exclusive-darwin-based-accountancy-firm-listed-by-hyflock-ransomware","secondary","Journalism")],
 cav=[],loc=("Darwin","NT","HQ",-12.46,130.84))
add(id="2026-11-flight-centre",org="Flight Centre Travel Group",sector="Travel",rep="2026-11-26",inc="2026-11",
 method="Unusual activity in a third-party accommodation booking system, per Flight Centre. No method given.",impact="Possibly a significant number of customer records.",tier="primary",
 src=[("Cyber Daily, Nov 2026","https://cyberdaily.au/security/14501-hacked-flight-centre-travel-group-discloses-data-breach-significant-number-of-customers-impacted","secondary","Journalism"),FB],
 cav=[],loc=("Brisbane","QLD","HQ",-27.47,153.03))
add(id="2026-11-kinatico",org="Kinatico (Cited platform)",sector="Technology (employment screening)",rep="2026-11-27",inc="2026-11",
 method="Unauthorised access to its legacy Cited platform, which the company describes as limited external AI agent activity.",impact="Personal details of 13 people, the same plus passport or licence numbers for 19, and contact details for 288, per the company.",tier="primary",
 ai=(True,True,"Kinatico's ASX notice describes 'limited external AI agent driven activity within one of Kinatico's legacy solutions, Cited'.",[0]),
 src=[("Kinatico ASX announcement, 27 Nov 2026","https://announcements.asx.com.au/asxpdf/20261127/pdf/0774zl1023pfpc.pdf","primary","Stock exchange notice"),FB],cav=["The closing notice of 2 Dec 2026 does not repeat the AI wording."],checked="2026-12-24",loc=("Perth","WA","HQ",-31.95,115.86))
add(id="2026-12-lorna-jane",org="Lorna Jane",sector="Retail",rep="2026-12-01",inc="2026-11",
 method="An unauthorised party accessed customer information stored by a third-party provider, per Lorna Jane's email to customers. No method given.",impact="Names, contact details and purchase history; payment details appear safe.",tier="primary",
 src=[("Your Life Choices, 1 Dec 2026","https://www.yourlifechoices.com.au/retail/shopped-with-this-activewear-brand-watch-for-convincing-scam-texts/","secondary","Journalism")],
 cav=["Weak source: a consumer news site retelling the company's email.","The warning about scam texts is advice after the event, not counted."],loc=("Brisbane","QLD","HQ",-27.47,153.03))

# Added in the independent recount, 24 Dec 2026
add(id="2026-06-productivity-commission",org="Productivity Commission",sector="Government",rep="2026-06-10",inc="2026-06-09",
 method="A previously undetected vulnerability on the Commission's website was exploited by a third party to send emails that appeared to come from a PC address, per the Commission.",impact="Unsolicited emails sent to some members of the public and journalists; the PC found no evidence the recipients' details came from its records.",tier="primary",
 src=[("Cyber Daily, 16 Jun 2026","https://www.cyberdaily.au/security/13759-exclusive-hacker-uses-productivity-commission-breach-to-bully-journos","secondary","Journalism")],
 cav=["The emails harassed journalists rather than seeking money or logins, so no human factor is coded."],checked="2026-12-24",loc=("Canberra","ACT","HQ",-35.28,149.13))
add(id="2026-06-ric-publications",org="R.I.C Publications",sector="Education publishing",rep="2026-06-11",inc="2026-05-30",
 method="An unauthorised email was sent through an automated email function on the company's website, per a company spokesperson; a threat actor later posted customer records online. How the data was obtained is not stated.",impact="More than 110,000 customer records allegedly posted to a hacking forum.",tier="primary",
 src=[("Cyber Daily, 11 Jun 2026","https://www.cyberdaily.au/security/13728-exclusive-aussie-educational-publisher-r-i-c-publications-investigating-breach-after-customer-data-published-online","secondary","Journalism"),
      ("Insurance Business, 11 Jun 2026","https://www.insurancebusinessmag.com/au/news/cyber/two-education-breaches-put-australian-cyber-insurance-in-the-spotlight-578575.aspx","secondary","Journalism")],
 cav=["Weak confirmation: the company confirmed the unauthorised email but was still investigating the data claims.","Its warning about phishing is advice after the event, not counted."],checked="2026-12-24",loc=("Perth","WA","HQ",-31.89,115.81))
add(id="2026-06-cba-ey-insider",org="Commonwealth Bank (EY graduate on secondment)",sector="Financial services",rep="2026-06-30",inc="2026",
 method="An EY graduate seconded to the Commonwealth Bank allegedly accessed the Prime Minister's personal banking data without authorisation, with a second man charged with facilitating it, per the AFP.",impact="A federal parliamentarian's personal banking data.",tier="primary",
 human=[("insider","confirmed","The AFP charged an EY graduate working at CBA with accessing restricted personal banking data without authorisation; EY says the employee is no longer with the firm.",0)],
 src=[("ACS Information Age, 1 Jul 2026","https://ia.acs.org.au/article/2026/ey-grad-charged-for-allegedly-accessing-pm-s-bank-data.html","secondary","Journalism"),
      ("The New Daily, 30 Jun 2026","https://www.thenewdaily.com.au/news/crime-news/2026/06/30/accounting-grad-albanese-bank","secondary","Journalism")],
 cav=["The charges were laid on 6 May but first reported on 30 Jun 2026. The charges are allegations.","Coded the same way as the Northern Sydney Local Health District insider row."],checked="2026-12-24",loc=("Sydney","NSW","HQ",-33.87,151.21))
add(id="2026-07-downies-collectables",org="Downies Collectables",sector="Retail",rep="2026-07-23",inc="2026-07-06",
 method="Data in its IT system was accessed and removed without authorisation by a cyber criminal, per Downies; the Settra group claimed it. No method given.",impact="Company data taken; the group attempted extortion.",tier="primary",
 ai=(True,False,"Cyber Daily says Settra's summary of the stolen data appeared to be AI-generated. Downies has not said AI was used.",[1]),
 src=[("Cyber Daily, 23 Jul 2026","https://www.cyberdaily.au/security/13945-exclusive-downies-collectables-investigating-darkweb-claims","secondary","Journalism"),
      ("Cyber Daily, 4 Aug 2026","https://www.cyberdaily.au/security/13996-exclusive-downies-collectibles-continues-to-respond-to-ransomware-incident","secondary","Journalism")],
 cav=["First reported 23 Jul as an investigation into claims; Downies' confirmation that data was taken is in the 4 Aug report.","AI mentioned on the same basis as Virtual Ideas."],checked="2026-12-24",loc=("Melbourne","VIC","HQ",-37.81,144.96))
