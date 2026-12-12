import json,sys
P="primary";S="secondary"
def src(label,url,tier,kind=""): return {"label":label,"url":url,"tier":tier,"kind":kind}
def hf(t,status,note,s): return {"type":t,"status":status,"note":note,"source":s}
def noai(): return {"mentioned":False,"confirmed":False,"note":"","sources":[]}

MS_PARL=src("UK Parliament, Business and Trade Sub-Committee oral evidence (Archie Norman), 8 Jul 2025","https://committees.parliament.uk/oralevidence/16268/html",P,"Parliamentary testimony")
MS_HD=src("Reuters via Claims Journal, citing BleepingComputer, 6 May 2025","https://amp.claimsjournal.com/news/national/2025/05/06/330435.htm",S,"Journalism")
COIN=src("Coinbase Form 8-K (Item 1.05), SEC, 15 May 2025","https://www.sec.gov/Archives/edgar/data/1679788/000167978825000094/coin-20250514.htm",P,"Regulatory filing")
Q_ASX=src("Qantas ASX announcement, 2 Jul 2025","https://announcements.asx.com.au/asxpdf/20250702/pdf/06lcfkpts06gj3.pdf",P,"Company statement")
Q_PAGE=src("Qantas customer information page on the cyber incident","https://www.qantas.com/us/en/support/information-for-customers-on-cyber-incident.html",P,"Company statement")
Q_IA=src("Information Age (Australian Computer Society), 17 Jul 2025","https://ia.acs.org.au/article/2025/did-the-qantas-hackers-use-ai-voice-deepfakes-.html",S,"Journalism")
AL_TC=src("TechCrunch, quoting an Allianz Life spokesperson, 26 Jul 2025","https://techcrunch.com/2025/07/26/allianz-life-says-majority-of-customers-personal-data-stolen-in-cyberattack/",S,"Company statement reported by journalism")
AL_ME=src("Maine Attorney General breach notice, Allianz Life","https://www.maine.gov/agviewer/content/ag/985235c7-cb95-4be2-8792-a1252b4f8318/0446bff3-a013-43ed-82fa-bca6bb157de1.html",P,"Regulator notice")
CISCO=src("Cisco Event Response: vishing attack impacting third-party CRM system, 1 Aug 2025","https://sec.cloudapps.cisco.com/security/center/resources/CRM-vishing",P,"Company statement")
IINET=src("iiNet media statement, 19 Aug 2025","https://www.iinet.net.au/sites/iinet/files/2025-08/Media-statement_iiNet-cyber-incident.pdf",P,"Company statement")
IINET_ASX=src("TPG Telecom ASX announcement, 19 Aug 2025","https://announcements.asx.com.au/asxpdf/20250819/pdf/06n0xtmr7cj5d8.pdf",P,"Company statement")
JLR=src("JLR statement on cyber incident, 23 Sep 2025","https://media.jlr.com/corporate/news/2025/09/statement-cyber-incident-4",P,"Company statement")
JLR_IM=src("Infosecurity Magazine on the group claiming the attack","https://www.infosecurity-magazine.com/news/scattered-spider-claims-jlr-cyber",S,"Journalism")
ANTH=src("Anthropic, Disrupting the first reported AI-orchestrated cyber espionage campaign, 13 Nov 2025","https://www.anthropic.com/news/disrupting-AI-espionage",P,"AI provider threat report")
ANTH_PDF=src("Anthropic full report (PDF)","https://assets.anthropic.com/m/ec212e6566a0d47/original/Disrupting-the-first-reported-AI-orchestrated-cyber-espionage-campaign.pdf",P,"AI provider threat report")
ASAHI=src("Asahi Group Holdings, investigation results, 27 Nov 2025","https://www.asahigroup-holdings.com/newsroom/detail/20251127-0204.html",P,"Company statement")
CLX=src("CSO Online on Clorox's complaint in Alameda County Superior Court, 23 Jul 2025","https://www.csoonline.com/article/4027266/clorox-sues-cognizant-over-380m-over-alleged-helpdesk-failures-in-cyberattack.html",S,"Court filing reported by journalism")
CLX_NBC=src("NBC News, 22 Jul 2025","https://www.nbcnews.com/business/business-news/lawsuit-says-clorox-hackers-got-passwords-simply-asking-rcna220313",S,"Journalism")
FIC=src("French tax administration (DGFiP) notice on FICOBA, 18 Feb 2026, updated 3 Mar 2026","https://impots.gouv.fr/actualite/acces-illegitimes-au-fichier-national-des-comptes-bancaires-ficoba",P,"Government notice")
LEVI=src("Levi Strauss & Co. Form 8-K, SEC, 7 Aug 2026","https://www.sec.gov/Archives/edgar/data/0000094845/000199937126017264/levi-8k_080726.htm",P,"Regulatory filing")
LEVI_BC=src("BleepingComputer, 7 Aug 2026","https://bleepingcomputer.com/news/security/levi-strauss-and-co-says-hackers-stole-corporate-data-in-cyberattack",S,"Journalism")
TW=src("Focus Taiwan (CNA), reporting Ministry of Digital Affairs release, 13 Aug 2026","https://focustaiwan.tw/society/202608130011",S,"Government statement reported by national news agency")
TW_TT=src("Taipei Times, 13 Aug 2026","https://www.taipeitimes.com/News/front/archives/2026/08/13/2003862438",S,"Journalism")
AST=src("Astrana Health Form 8-K, SEC, 23 Sep 2026","https://www.sec.gov/Archives/edgar/data/0001083446/000110465926109813/asth-20260922x8k.htm",P,"Regulatory filing")
ASOS=src("ASOS customer notice on unauthorised access","https://www.asos.com/au/customer-care/engagement/unauthorised-asos-notification/",P,"Company statement")
ASOS_BC=src("BleepingComputer, 8 Oct 2026","https://www.bleepingcomputer.com/news/security/asos-links-data-breach-to-social-engineering-attack-credential-theft/",S,"Journalism")
KR=src("Korea Times, on the Financial Services Commission emergency meeting, 14 Oct 2026","https://www.koreatimes.co.kr/business/banking-finance/20261014/ai-driven-cyberattacks-hit-16-financial-firms-expose-100000-records",S,"Journalism")
KR_BC=src("BleepingComputer, 5 Oct 2026","https://bleepingcomputer.com/news/security/south-korea-probes-bank-breaches-amid-suspected-ai-powered-attacks",S,"Journalism")

I=[]
def add(**k):
    k.setdefault("ai",noai()); k.setdefault("human",[]); k.setdefault("caveats",[]); k["checked"]="2026-12-12"; k["demo"]=True; I.append(k)

add(id="2025-04-marks-and-spencer",org="Marks & Spencer",sector="Retail",country="United Kingdom",incident_date="2025-04-17",date_reported="2025-07-08",
 method="Attackers got in by impersonation (social engineering) that involved a third party, then deployed ransomware linked to the DragonForce operation.",
 impact="Online ordering suspended for weeks; the company estimated around £300m in lost profit.",method_tier=P,
 human=[hf("social_engineering","confirmed","Chair Archie Norman told MPs the entry on 17 April was 'sophisticated impersonation' and that a third party was involved.",MS_PARL),
        hf("help_desk","mentioned","Reported that attackers posed as staff and got the IT help desk to reset passwords. M&S declined to comment.",MS_HD)],
 sources=[MS_PARL,MS_HD],
 caveats=["The £300m figure comes from M&S results commentary and is not in the testimony itself.","Help desk involvement was not confirmed by M&S in the testimony read."])
I[-1]["impact"]="Online ordering suspended for several weeks; ransomware disrupted operations."
I[-1]["caveats"]=["Help desk involvement was not confirmed by M&S in the testimony read."]

add(id="2025-05-coinbase",org="Coinbase",sector="Financial services (crypto)",country="United States",incident_date="2025",date_reported="2025-05-15",
 method="A criminal group paid contractors or employees in support roles outside the US to pull customer data from internal systems, then tried to extort the company.",
 impact="Customer names, contact details, masked ID and bank data, and ID images taken; estimated cost US$180m to US$400m.",method_tier=P,
 human=[hf("insider","confirmed","8-K says the actor paid support staff outside the US to collect data they had access to.",COIN)],
 sources=[COIN],caveats=["Exact start date of the insider activity is not given; the filing says it was detected 'in the previous months'."])

add(id="2025-06-qantas",org="Qantas",sector="Aviation",country="Australia",incident_date="2025-06-30",date_reported="2025-07-02",
 method="A cyber criminal targeted an airline contact centre and got into a third-party customer servicing platform. Qantas has not said how.",
 impact="Platform held service records for about 6 million customers; names, emails, phone numbers, birth dates and frequent flyer numbers affected.",method_tier=P,
 human=[hf("social_engineering","mentioned","Experts quoted in the press linked the attack to Scattered Spider, known for phone-based social engineering. Qantas declined to say how the contact centre was breached.",Q_IA),
        hf("vishing","mentioned","Voice phishing of contact centre staff suggested by experts; not confirmed by Qantas.",Q_IA)],
 ai={"mentioned":True,"confirmed":False,"note":"An academic called the use of AI voice deepfakes 'highly plausible'. Qantas did not confirm it.","sources":[Q_IA]},
 sources=[Q_ASX,Q_PAGE,Q_IA],caveats=["Qantas confirms the call centre was targeted but not the technique used."])

add(id="2025-07-allianz-life",org="Allianz Life",sector="Insurance",country="United States",incident_date="2025-07-16",date_reported="2025-07-26",
 method="A threat actor used a social engineering technique to get into a third-party, cloud-based customer relationship system.",
 impact="Personal data of the majority of customers, financial professionals and some employees.",method_tier=S,
 human=[hf("social_engineering","confirmed","Company spokesperson said the actor obtained the data 'using a social engineering technique'.",AL_TC)],
 sources=[AL_ME,AL_TC],caveats=["The Maine regulator notice gives the dates but only says 'external system breach'. The social engineering wording comes from the company's spokesperson as quoted by TechCrunch."])

add(id="2025-07-cisco",org="Cisco",sector="Technology",country="United States",incident_date="2025-07",date_reported="2025-08-01",
 method="A caller targeted a Cisco representative by voice phishing and used that access to export data from a third-party cloud CRM.",
 impact="Basic profile details of Cisco.com account holders; Cisco says no passwords or confidential customer data.",method_tier=P,
 human=[hf("vishing","confirmed","Cisco says a bad actor targeted a representative 'through a voice phishing attack'.",CISCO),
        hf("social_engineering","confirmed","Voice phishing is a form of social engineering; stated by Cisco.",CISCO)],
 sources=[CISCO])

add(id="2025-08-iinet",org="iiNet (TPG Telecom)",sector="Telecommunications",country="Australia",incident_date="2025-08-16",date_reported="2025-08-19",
 method="An unauthorised party logged in to the internal ordering system with stolen credentials belonging to one employee.",
 impact="About 280,000 email addresses, 20,000 landline numbers and around 1,700 modem set-up passwords extracted.",method_tier=P,
 human=[hf("credential_misuse","confirmed","Access 'gained using stolen account credentials from one employee'. How they were stolen is not stated.",IINET)],
 sources=[IINET],caveats=["16 Aug 2025 is the date iiNet confirmed the incident; the start of access is not given."])

add(id="2025-09-jaguar-land-rover",org="Jaguar Land Rover",sector="Automotive manufacturing",country="United Kingdom",incident_date="2025-08-31",date_reported="2025-09-02",
 method="Not disclosed. JLR shut down systems and paused production; a group linked to Scattered Spider claimed it.",
 impact="Production paused for several weeks.",method_tier=P,
 human=[hf("social_engineering","mentioned","Press noted the claiming groups commonly use social engineering and voice phishing. JLR has not confirmed the entry method.",JLR_IM)],
 sources=[JLR,JLR_IM],caveats=["Incident start date approximate (around the end of August); JLR first confirmed the incident on 2 September.","The claim of responsibility came via a group's own messages and is unverified."])

add(id="2025-09-ai-orchestrated-espionage",org="About 30 organisations (unnamed)",sector="Multiple (technology, finance, chemicals, government)",country="Multiple",incident_date="2025-09",date_reported="2025-11-13",
 method="A group Anthropic assessed with high confidence as Chinese state-sponsored used Claude Code to carry out most of the intrusion work, with humans stepping in at a few decision points.",
 impact="A small number of intrusions succeeded, per Anthropic.",method_tier=P,
 ai={"mentioned":True,"confirmed":True,"note":"The AI provider itself says its model carried out an estimated 80 to 90% of tactical operations. The attackers tricked the model by posing as a security testing firm.","sources":[ANTH]},
 sources=[ANTH],caveats=["Victims are not named, so this row cannot be checked against victims' own statements.","The 'social engineering' here was aimed at the AI model, not at people, so it is not recorded as a human-factor risk."])

add(id="2025-09-asahi",org="Asahi Group",sector="Food and beverage",country="Japan",incident_date="2025-09-29",date_reported="2025-11-27",
 method="The attacker entered the data centre network through network equipment at a group site and deployed ransomware.",
 impact="Ordering and shipping disrupted; data of up to about 1.9 million people may have been exposed.",method_tier=P,
 sources=[ASAHI],caveats=["No human-factor entry was reported. This row shows a technical entry point for comparison."])

add(id="2023-08-clorox",org="Clorox",sector="Consumer goods",country="United States",incident_date="2023-08-11",date_reported="2025-07-22",
 method="Callers posing as employees allegedly got the outsourced IT help desk to hand over passwords and reset multi-factor authentication without checks.",
 impact="Clorox is seeking about US$380m, including business interruption losses.",method_tier=S,
 human=[hf("help_desk","confirmed","Alleged by the victim organisation in its court complaint against its help desk provider, which disputes the claims.",CLX),
        hf("social_engineering","confirmed","Same court complaint: callers impersonated staff and simply asked.",CLX),
        hf("mfa_fatigue","mentioned","The complaint describes MFA resets handed over, not push fatigue; recorded here only as a related MFA weakness.",CLX)],
 sources=[CLX],caveats=["This is a 2023 attack, included because the court filing in 2025 is the clearest primary account of help desk compromise in the set.","'Confirmed' here means stated by the victim in a court filing; it is an allegation that Cognizant disputes and no court has ruled on it.","The complaint itself was not opened; details come from news reports of it."])
I[-1]["human"]=I[-1]["human"][:2]

add(id="2026-01-ficoba-france",org="French tax administration (FICOBA bank account register)",sector="Government",country="France",incident_date="2026-01",date_reported="2026-02-18",
 method="A malicious actor used the stolen credentials of a public official who had access to the national bank account register.",
 impact="Data on about 1.2 million bank accounts (IBAN, holder identity, address) consulted.",method_tier=P,
 human=[hf("credential_misuse","confirmed","The tax administration says the actor 'usurped the credentials of an official with access'.",FIC)],
 sources=[FIC],caveats=["How the official's credentials were obtained has not been stated."])

add(id="2026-08-levi-strauss",org="Levi Strauss & Co.",sector="Retail and apparel",country="United States",incident_date="2026",date_reported="2026-08-07",
 method="An unauthorised party used social engineering techniques to get into three employees' company-issued computers and took corporate files.",
 impact="Corporate information exfiltrated; the company says no consumer data was affected.",method_tier=P,
 human=[hf("social_engineering","confirmed","8-K: access 'through social engineering techniques' to three employees' computers.",LEVI),
        hf("vishing","mentioned","Some outlets linked the attack to a group tied to a wave of voice phishing; not confirmed by Levi's.",LEVI_BC)],
 sources=[LEVI,LEVI_BC],caveats=["The filing does not say when the intrusion started."])

add(id="2026-07-taiwan-government",org="Taiwan government agencies",sector="Government and energy",country="Taiwan",incident_date="2026-07",date_reported="2026-08-13",
 method="Overseas attackers combined conventional hacking with AI agents, including the open-source OpenClaw, against government networks.",
 impact="Reported compromise of at least 85 government accounts and over 2,500 personnel records, later spreading to energy bodies (reported figures).",method_tier=S,
 ai={"mentioned":True,"confirmed":True,"note":"Taiwan's Ministry of Digital Affairs officially said the attack used AI agents such as OpenClaw in a hybrid approach.","sources":[TW]},
 sources=[TW],caveats=["The ministry's own release was not opened; its statement is taken from the national news agency's report.","The account and record counts come from a Financial Times report citing a private firm, not from the ministry.","China involvement is suspected by that firm but not attributed by the government."])

add(id="2026-09-astrana-health",org="Astrana Health",sector="Healthcare",country="United States",incident_date="2026-09",date_reported="2026-09-23",
 method="Attackers posed as company staff and spoofed the main corporate phone line to call employees and try to get system access.",
 impact="Patient, employee and business information on company servers was accessed; whether it was taken is still being assessed.",method_tier=P,
 human=[hf("social_engineering","confirmed","8-K describes 'a series of social engineering attempts' by people posing as staff.",AST),
        hf("vishing","confirmed","Same filing: the attackers spoofed the corporate phone line to reach employees.",AST)],
 sources=[AST],caveats=["The filing does not mention the IT help desk, so help desk compromise is not recorded."])

add(id="2026-10-asos",org="ASOS",sector="Retail",country="United Kingdom",incident_date="2026",date_reported="2026-10-08",
 method="An attacker impersonated a trusted contact to get an employee's login, then used it to reach third-party platforms and send a push notification to customers.",
 impact="Names, contact details and some account information; ASOS says no payment cards or passwords.",method_tier=P,
 human=[hf("social_engineering","confirmed","ASOS says the party gained access 'by impersonating a trusted contact to obtain login credentials'.",ASOS),
        hf("credential_misuse","confirmed","The stolen employee credentials were used to access third-party platforms, per ASOS.",ASOS)],
 sources=[ASOS,ASOS_BC],caveats=["ASOS says the breach happened 'earlier this year'; the rogue push notification was sent on 6 October 2026.","No customer count has been published."])

add(id="2026-10-south-korea-finance",org="16 South Korean financial firms",sector="Financial services",country="South Korea",incident_date="2026-10",date_reported="2026-10-14",
 method="Not confirmed. Regulators are investigating a wave of breaches at banks and other financial firms.",
 impact="About 100,000 personal records exposed across 16 firms, per the Financial Services Commission.",method_tier=S,
 ai={"mentioned":True,"confirmed":False,"note":"Press and analysts describe the attacks as suspected AI agent-driven, partly from a Chinese-language AI tool name on an attack server. Authorities have not confirmed AI use.","sources":[KR,KR_BC]},
 sources=[KR,KR_BC],caveats=["No official statement on the method was found; figures are as reported from the regulator's meeting."])

json.dump(I,open(sys.argv[1],"w"),indent=1,ensure_ascii=False)
print(len(I))
