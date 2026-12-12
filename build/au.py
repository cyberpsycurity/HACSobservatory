import json,sys,os
P="primary";S="secondary";T="tertiary"
WAVE="au-dec-2026"
def src(label,url,tier,kind=""): return {"label":label,"url":url,"tier":tier,"kind":kind}
def hf(t,status,note,s): return {"type":t,"status":status,"note":note,"source":s}
def noai(): return {"mentioned":False,"confirmed":False,"note":"","sources":[]}

ABC=src("ABC News live coverage of the cyber attacks, 11 Dec 2026","https://www.abc.net.au/news/2026-12-11/cyber-attacks-woolworths-bunnings-latest/107487496",S,"Journalism")
SC=src("SmartCompany list of businesses hit in one week, 11 Dec 2026","https://www.smartcompany.com.au/information-technology/one-week-18-businesses-customer-records-list-of-australia-cyber-breach-attack/",S,"Journalism")
AJ=src("Al Jazeera, 9 Dec 2026","https://www.aljazeera.com/news/2026/12/9/cyberattacks-hit-australias-top-grocer-as-ai-enabled-hacks-mount",S,"Journalism")
WOW=src("Woolworths Group cyber incident updates page","https://woolworthsgroup.com.au/au/en/cyber-incident.html",P,"Company statement")
WOW_MR=src("Woolworths Group media release, 4 Dec 2026","https://woolworthsgroup.com.au/au/en/our-newsroom/media-releases/latest-news/2026/woolworths-group-cyber-incident.html",P,"Company statement")
WOW_BC=src("BleepingComputer on the second Woolworths incident, 8 Dec 2026","https://bleepingcomputer.com/news/security/woolworths-shuts-down-website-online-shopping-after-new-breach",S,"Journalism")
AP=src("Australia Post cyber security incident page","https://auspost.com.au/cybersecurityincident",P,"Company statement")
AP_CD=src("Cyber Daily, 9 Dec 2026","https://www.cyberdaily.au/security/14551-australia-post-discloses-cyber-attack-employee-customer-data-compromised",S,"Journalism")
MVF=src("Monash IVF ASX update, 8 Dec 2026","https://announcements.asx.com.au/asxpdf/20261208/pdf/077m4zj195vw8f.pdf",P,"Company statement")
MVF_IT=src("iTnews, Dec 2026","https://www.itnews.com.au/news/monash-ivf-says-social-engineering-helped-hackers-copy-patient-data-630868",S,"Journalism")
DD=src("DoorDash help centre notice on the November 2026 security incident","https://help.doordash.com/en-au/consumers/article/november-2026-security-incident",P,"Company statement")
DD_FOX=src("FOX 5 DC, quoting DoorDash, 7 Dec 2026","https://www.fox5dc.com/news/doordash-ai-attack-exposed-customers-addresses-names-email-addresses",S,"Company statement reported by journalism")
BUN=src("Bunnings notice regarding data breach, 10 Dec 2026","https://www.bunnings.com.au/media-centre/media-releases/2026/notice-regarding-bunnings-data-breach",P,"Company statement")
NAB=src("The Nightly, quoting NAB, 10 Dec 2026","https://thenightly.com.au/politics/australia/nab-online-services-restored-after-cyber-attack-disrupted-website-app-for-hours-c-23277965",S,"Company statement reported by journalism")
MP1=src("BleepingComputer, reporting Megaport's ASX notice, 9 Dec 2026","https://bleepingcomputer.com/news/security/bare-metal-host-latitudesh-breach-led-to-customer-server-hacks",S,"Company statement reported by journalism")
DAN=src("InDaily, quoting an Endeavour Group spokesperson, 4 Dec 2026","https://www.indailysa.com.au/news/just-in/2026/12/04/dan-murphys-loyalty-members-targeted-in-data-breach",S,"Company statement reported by journalism")
DJ=src("iTnews, 11 Dec 2026","https://www.itnews.com.au/news/david-jones-customer-information-system-breached-631063",S,"Company statement reported by journalism")
CROWN=src("AsGam, 11 Dec 2026","https://asgam.com/2026/12/11/crown-resorts-among-growing-list-of-australian-companies-breached-by-wave-of-cyber-attacks/",S,"Company statement reported by journalism")

I=[]
def add(**k):
    k.setdefault("ai",noai()); k.setdefault("human",[]); k.setdefault("caveats",[])
    k["checked"]="2026-12-12"; k["demo"]=True; k["wave"]=WAVE; I.append(k)

AI_WAVE_NOTE="Coverage of this attack raises AI as a driver of the wave (the ASD head and the Prime Minister say AI is speeding up attacks). Nobody links AI firmly to this attack."
def wave_ai(*s): return {"mentioned":True,"confirmed":False,"note":AI_WAVE_NOTE,"sources":list(s)}

add(id="2026-12-woolworths",org="Woolworths Group",sector="Retail",country="Australia",incident_date="2026-12-04",date_reported="2026-12-04",
 method="Criminal access to a customer database, followed days later by a further attack across additional systems. How the attackers got in has not been disclosed.",
 impact="A database of about 14 million customer records (names, contact details, dates of birth, rewards numbers) was accessed. Online shopping for Woolworths, BIG W and Milkrun was switched off after the second attack.",
 method_tier=P,
 ai={"mentioned":True,"confirmed":False,"note":"Al Jazeera calls it the latest in a series of AI-led hacks, and the ABC reports officials saying AI is speeding up the wave. Woolworths has not said AI was involved.","sources":[AJ,ABC]},
 sources=[WOW,WOW_MR,WOW_BC,AJ,ABC],
 caveats=["Woolworths' own pages give no method. The 14 million figure is the size of the database as reported from its ASX notice; how many records were actually taken is still being assessed.","A forum seller calling itself KrimCo claimed the attack and offered the data for sale. That claim is unverified.","Commentary about outsourced IT or a Microsoft flaw being the way in is speculation; no source connects either to this incident."])

add(id="2026-12-australia-post",org="Australia Post",sector="Postal and logistics",country="Australia",incident_date="2026-12-04",date_reported="2026-12-08",
 method="Not disclosed. Australia Post says the incident is contained and is still investigating.",
 impact="Customer names, addresses and emails, and staff personal and employment details (in some cases salary and super fund). Reported as more than 5 million customers and about 335,000 current and former staff.",
 method_tier=P,ai=wave_ai(ABC),sources=[AP,AP_CD,ABC],
 caveats=["The customer and staff numbers come from press reports, not from Australia Post's own page.","An 11 Dec update says later reports were 'not a new incident'.","Australia Post's warning to watch for phishing afterwards is advice, not part of how the attack happened, so it is not counted."])

add(id="2026-12-monash-ivf",org="Monash IVF",sector="Healthcare",country="Australia",incident_date="2026-12-01",date_reported="2026-12-04",
 method="A successful social engineering attempt gave access to clinical auditing files. A separate route through information submitted via website enquiries was also used.",
 impact="Health and treatment information, government ID numbers for some patients, and bank details for 53 patients. No evidence of publication so far.",
 method_tier=P,
 human=[hf("social_engineering","confirmed","Monash IVF's ASX update says access arose 'from a successful social engineering attempt'.",MVF)],
 sources=[MVF,MVF_IT],
 caveats=["The ASX update does not say who was deceived or how (phone, email or other), so phishing, vishing and help desk compromise are not recorded.","iTnews calls the second route a website vulnerability; the company's own words are 'a separate website pathway'."])

add(id="2026-12-doordash",org="DoorDash",sector="Food delivery",country="Australia (also US, Canada, NZ)",incident_date="2026-11",date_reported="2026-12-07",
 method="Unauthorised actors used automated AI tools to get access through a vulnerability, which DoorDash says it has closed.",
 impact="Mostly customer contact details such as names, email addresses and delivery addresses.",
 method_tier=P,
 ai={"mentioned":True,"confirmed":True,"note":"DoorDash's own notice says the attackers 'used automated AI tools to gain access'. This is a company statement, not an independent finding.","sources":[DD,DD_FOX]},
 sources=[DD,DD_FOX,SC],
 caveats=["Advice to customers to watch for phishing afterwards is not counted as a human factor in the attack.","DoorDash's notice does not list countries. Australian customers being affected comes from Australian press.","DoorDash is not an Australian company; it is included because Australian customers were affected during this week's wave."])

add(id="2026-12-bunnings",org="Bunnings",sector="Retail",country="Australia",incident_date="2026-12-09",date_reported="2026-12-10",
 method="A cyber criminal exploited a system vulnerability.",
 impact="About 70,000 customers and suppliers; names, email addresses and phone numbers.",
 method_tier=P,ai=wave_ai(ABC),sources=[BUN,ABC],caveats=["Bunnings does not say which system or vulnerability."])

add(id="2026-12-nab",org="National Australia Bank",sector="Banking",country="Australia",incident_date="2026-12-10",date_reported="2026-12-10",
 method="Distributed denial of service (DDoS) attack that knocked online banking and the app offline for hours.",
 impact="Service outage only. NAB says there is no evidence customer data was compromised.",
 method_tier=S,ai=wave_ai(ABC),sources=[NAB,ABC],
 caveats=["NAB's statement was read as quoted by The Nightly, not on NAB's own site.","ABC reports two other big four banks fended off DDoS attacks; they are not listed separately."])

add(id="2026-12-megaport",org="Megaport (via supplier Latitude.sh)",sector="Technology",country="Australia",incident_date="",date_reported="2026-12-09",
 method="A breach at bare-metal hosting supplier Latitude.sh exposed a back-office database and led to access to customer servers. The entry method was not stated.",
 impact="20 physical servers accessed, 5 of them compromised, per the reported ASX notice.",
 method_tier=S,sources=[MP1],
 caveats=["Megaport's ASX notice itself was not opened; details are as reported by BleepingComputer."])

add(id="2026-12-dan-murphys",org="Dan Murphy's (Endeavour Group)",sector="Retail",country="Australia",incident_date="2026-12-02",date_reported="2026-12-04",
 method="A third party gained unauthorised access to some My Dan's loyalty customer data. No method given.",
 impact="Personal information of under 0.5% of My Dan's members; Endeavour says no payment details or passwords.",
 method_tier=S,sources=[DAN],
 caveats=["Statement read as quoted in the press. An Endeavour ASX notice on 10 Dec is mentioned in other coverage but was not opened."])

add(id="2026-12-david-jones",org="David Jones",sector="Retail",country="Australia",incident_date="",date_reported="2026-12-11",
 method="A customer information system was breached. No method given.",
 impact="Names, contact and postal details, dates of birth, purchase history and loyalty data. Customers asked to reset passwords; in-store voucher redemption paused.",
 method_tier=S,ai=wave_ai(ABC),sources=[DJ,ABC],caveats=["Number of customers affected not published."])

add(id="2026-12-crown-resorts",org="Crown Resorts",sector="Hospitality and gaming",country="Australia",incident_date="2026-12-03",date_reported="2026-12-11",
 method="Unauthorised access to Crown Rewards customer information held by a third-party provider.",
 impact="Registration details of some Crown Rewards members; SmartCompany reports about 10,000 records.",
 method_tier=S,sources=[CROWN,SC],
 caveats=["The provider is not named. The incident date and record count come from SmartCompany, not Crown."])

add(id="2026-12-tfe-hotels",org="TFE Hotels (Adina and others)",sector="Hospitality",country="Australia",incident_date="2026-12-07",date_reported="2026-12-11",
 method="An external party gained unauthorised access to a subset of guest reservation details, reportedly through a third-party guest app platform.",
 impact="Some guest reservation details.",
 method_tier=S,ai=wave_ai(ABC),sources=[ABC,SC],caveats=["The third-party platform detail is from SmartCompany only."])

add(id="2026-12-attorney-generals-dept",org="Attorney-General's Department (Family Dispute Resolution register)",sector="Government",country="Australia",incident_date="",date_reported="2026-12-11",
 method="A vulnerability in the practitioner register, which the department says it identified and fixed.",
 impact="Details of about 2,500 family dispute resolution practitioners.",
 method_tier=S,ai=wave_ai(ABC),sources=[ABC],caveats=["Department statement read as quoted by the ABC."])

add(id="2026-12-qld-justice",org="Queensland Department of Justice",sector="Government",country="Australia",incident_date="",date_reported="2026-12-11",
 method="A 'malicious actor' targeted the department and some information may have been obtained. No method given.",
 impact="Not yet known.",
 method_tier=S,ai=wave_ai(ABC),
 sources=[ABC],caveats=["An earlier version of this entry recorded phishing as mentioned. The ABC coverage does not say phishing, so it was removed."])

add(id="2026-12-boost-juice",org="Boost Juice",sector="Food retail",country="Australia",incident_date="",date_reported="2026-12-11",
 method="Breach at a third-party provider running the Vibe loyalty program.",
 impact="About 15,000 loyalty records, as reported.",
 method_tier=S,sources=[SC],caveats=["Only press reporting found; no company statement opened."])

add(id="2026-12-4wd-supacentre",org="4WD Supacentre",sector="Retail",country="Australia",incident_date="2026-11-30",date_reported="2026-12-11",
 method="Card skimming code on the website checkout, possibly active from 30 Nov to 9 Dec.",
 impact="Payment details entered at online checkout during that window may be exposed.",
 method_tier=S,sources=[SC],caveats=["Only press reporting found; no company statement opened."])

add(id="2026-12-village-roadshow",org="Village Roadshow Theme Parks",sector="Leisure",country="Australia",incident_date="",date_reported="2026-12-11",
 method="Breach at third-party ticketing provider Accesso.",
 impact="Some ticketing customer data, as reported.",
 method_tier=S,sources=[SC],caveats=["Only press reporting found; no company statement opened."])

add(id="2026-12-jb-hifi",org="JB Hi-Fi",sector="Retail",country="Australia",incident_date="",date_reported="2026-12-11",
 method="Unauthorised access to the Commercial and Education customer portal, which is hosted by a third party.",
 impact="Some business and education customer account data, as reported.",
 method_tier=S,sources=[SC],caveats=["Only press reporting found; no company statement opened."])

add(id="2026-12-regional-australia-bank",org="Regional Australia Bank",sector="Banking",country="Australia",incident_date="2026-12-09",date_reported="2026-12-11",
 method="Not disclosed.",impact="Not yet known.",
 method_tier=S,ai=wave_ai(ABC),sources=[ABC],caveats=["Only press reporting found."])

add(id="2026-12-ofx",org="OFX",sector="Financial services",country="Australia",incident_date="",date_reported="2026-12-11",
 method="Unauthorised access to data. No method given.",impact="Not yet known.",
 method_tier=S,ai=wave_ai(ABC),sources=[ABC],caveats=["Only press reporting found."])

add(id="2026-12-university-of-sydney",org="University of Sydney",sector="Education",country="Australia",incident_date="",date_reported="2026-12-11",
 method="Unauthorised access to two servers. No method given.",
 impact="The university says there is no evidence of a data breach so far.",
 method_tier=S,ai=wave_ai(ABC),sources=[ABC],caveats=["Only press reporting found."])

# Andrew, 12 Dec: "You can count teams". The ABC coverage carries the ASD alert on criminals posing as IT support on Microsoft Teams.
TEAMS_NOTE="Coverage of this attack carries the ASD's warning that criminals are posing as IT support on Microsoft Teams to get remote access. The ASD says that warning is separate from the reported incidents, so it is mentioned only."
for x in I:
    if any(s_["url"]==ABC["url"] for s_ in x["sources"]) and not x["human"]:
        x["human"].append(hf("social_engineering","mentioned",TEAMS_NOTE,ABC))
path=sys.argv[1]
allrows=I
json.dump(allrows,open(path,"w"),indent=1,ensure_ascii=False)
os.makedirs("/home/user/seed_au",exist_ok=True)
for x in I: json.dump(x,open(f"/home/user/seed_au/{x['id']}.json","w"),ensure_ascii=False)
print(len(I),len(allrows))
