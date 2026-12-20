"""Render 1200x630 share images in the existing behavioral-health-og.png style."""
import html, subprocess, pathlib

OUT = pathlib.Path('/Users/sunnybinjola/Desktop/Jarvis/elevate-ai-project/Website')
HERE = pathlib.Path(__file__).parent
CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'

LEAF = ('<svg width="34" height="34" viewBox="0 0 48 48" fill="none"><rect x="3" y="4" width="39" height="39" rx="9.8" fill="#00F33D"/>'
        '<path d="M14.2 30.5C13.6 24 15.2 18.8 19.9 15.6C23.5 13.2 27.7 13.4 32.1 10.2C33.9 18.5 31.6 25.6 25.7 28.8C21.9 30.9 18 30.7 15.4 29.6L14.2 30.5Z" fill="#071126"/>'
        '<path d="M13.4 32.1C15.8 26.9 19.8 22.9 25.3 20.1" stroke="#071126" stroke-width="2.7" stroke-linecap="round"/></svg>')

CARDS = [
    ('behavioral-health-og.png', 'Behavioral health operations · 2 to 12 locations',
     'Less census retyping. A clearer view of every center.',
     'Billing census automation and daily dashboards, built around the systems you already use. A person approves every line.',
     '637', 'entries in the first real run, zero conflicts'),
    ('websites-og.png', 'Treatment center website design',
     'Make the next step clear.',
     'Clear care information, real people and places, and an inquiry path tested before launch.',
     '4 sites', 'audited at one network; fixes, not rebuilds, where that was enough'),
    ('search-og.png', 'SEO for treatment centers',
     'Help the right people find the right center.',
     'Find what keeps your pages out of reach, fix it, and measure Google Search, Maps and AI-assisted search separately.',
     '51', 'location pages nothing linked to, at one network'),
    ('admissions-og.png', 'Admissions strategy and measurement',
     'Know what brings people in, and where the process breaks.',
     'Market research, launch planning and inquiry-to-admission measurement. Unknown sources stay unknown.',
     '3 costs', 'media, media + management, blended. Always reported apart'),
    ('ai-receptionist-og.png', 'AI receptionist · Inbound calls',
     "Calls answered when your team can't.",
     'Answers, takes messages, books and transfers to a person by rules you agree. After hours, or with daytime overflow.',
     '4 rules', 'for when it cannot answer, agreed before the first call'),
    ('agents-og.png', 'AI agents · One job each',
     'Agents that do the work your team carries by hand.',
     'Each one finds, checks and drafts. A person approves before anything reaches a customer or a record.',
     '3 rules', 'what it may do alone, what waits for you, what it never does'),
    ('automation-audit-og.png', 'Guide · Automation audit checklist',
     'What gets audited before anything is built.',
     'Eight areas to check, the evidence each finding needs, red flags, and questions to ask an auditor.',
     '8 areas', 'from how the work really runs to who owns it'),
    ('managing-multiple-locations-og.png', 'Guide · Managing multiple locations',
     'Seven workflows that break at the third location.',
     'How to spot each one as you add sites, and what fixing it looks like. Each new location should add a setting, not a copy.',
     '3 to 6', 'pairs of sites to keep consistent, going from three sites to four'),
    ('automate-weekly-reports-og.png', 'Guide · Automate weekly reports',
     'Automate the weekly report. Keep your software.',
     'Map every number to its source, write the rules down, run it in parallel, and show how old each number is.',
     '6 steps', 'from naming the decision to publishing where people already look'),
    ('when-to-automate-a-process-og.png', 'Guide · When to automate a process',
     'Hire another coordinator, or automate the work?',
     'Three questions tell them apart. Often the answer is both: automate the carrying, keep people for the judgment.',
     '3 questions', 'same steps every time, rules written down, data readable'),
    ('multi-location-dashboards-og.png', 'Guide · Multi-location dashboards',
     'Multi-site dashboards leadership can trust.',
     'Show how old every number is, give each one an owner, compare sites instead of averaging, and route exceptions to a person.',
     '5 rules', 'freshness, ownership, side by side, exceptions, aggregates'),
    ('cost-per-admission-og.png', 'Guide · Cost per admission',
     'Cost per admission, without sending patient data out.',
     'Spend comes in as totals. Admissions stay in your records. Three costs, always reported apart.',
     '3 costs', 'media, media plus management, blended. Never one number'),
    ('payer-mix-analysis-og.png', 'Guide · Payer mix analysis',
     'Payer mix, by days and by dollars.',
     'Calculate it twice and read the gap: which plans fill the program, and which ones pay for it.',
     '2 mixes', 'share of days and share of dollars, side by side'),
    ('level-of-care-denials-og.png', 'Guide · Level of care denials',
     'Prevent level-of-care denials in IOP and PHP.',
     'Four records have to agree: the authorization, the chart, the site log and the claim. Catch the difference the week it happens.',
     '4 records', 'one level of care, one effective date'),
    ('operations-og.png', 'Operations audit and automation',
     'When your systems stop keeping up with your growth.',
     'We find where manual work, disconnected systems and unreliable reporting cost you time and money, fix what matters, and keep it working.',
     '4 steps', 'audit, prioritize, build and verify, run and improve'),
    ('kipu-api-og.png', 'Guide · Kipu API',
     'The Kipu API, for the people who run treatment centers.',
     'How access works, what you can read, and six decisions to make before anyone connects to your EMR.',
     '4', 'Kipu instances connected read-only, September 2026'),
    ('five-leaks-og.png', 'The five leaks · behavioral health',
     'Five places treatment center performance breaks down.',
     'Census, reporting, program targets, search visibility and admissions. What we found, and what we built.',
     '3 of 5', 'running on real data every day, at one five-center network'),
    ('the-ten-second-run-og.png', 'Case study · Company AI · five treatment centers',
     'How a five-center network got its own Company AI.',
     'Kipu, Salesforce, ad spend and billing reports, read every night on one private site. What runs, and what is not claimed.',
     '5', 'treatment centers, read every night'),
    ('salesforce-og.png', 'Company AI · Salesforce for behavioral health',
     'Salesforce for your admissions team, built and connected.',
     'Kipu or your EHR, CallTrackingMetrics, your call center and Google Ads in one org, with dashboards and morning email reports.',
     '4', 'systems connected at a five-center network'),
    # Dec 19 2026: the two agent pages. Stats are what each page states, not results.
    ('prospecting-agent-og.png', 'Agents · Prospecting agent',
     'Know who to call next and why.',
     'Trade show lists and target territories turned into prospects for each rep, checked against your CRM.',
     '3 verdicts', 'good fit, wrong contact or not a fit'),
    ('hiring-agent-og.png', 'Agents · Hiring agent',
     'Find people who have already done the job.',
     'A job description turned into a ranked shortlist, with why each person fits and where they fall short.',
     '0', 'people contacted until your team decides'),
]
# Render only the named images when given (python3 make.py hiring-agent-og.png ...); all otherwise.
import sys
ONLY = set(sys.argv[1:])

PAGE = """<!doctype html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@500;600;700;800&display=block" rel="stylesheet">
<style>
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1200px;height:630px;overflow:hidden}}
body{{font-family:'Plus Jakarta Sans',sans-serif;background:#FAFAF8;position:relative;
 background-image:radial-gradient(#E3E3DC 1.2px,transparent 1.2px);background-size:24px 24px}}
.bar{{position:absolute;left:0;top:0;bottom:0;width:14px;background:#0B6E23}}
.wrap{{position:absolute;left:86px;top:78px;right:80px}}
.brand{{display:flex;align-items:center;gap:16px;font-weight:800;letter-spacing:.14em;color:#0B6E23;font-size:21px}}
.pill{{display:inline-block;margin-top:30px;border:2px solid #8FBF98;border-radius:999px;padding:9px 22px;
 font-weight:800;letter-spacing:.09em;text-transform:uppercase;color:#0B6E23;font-size:18px;background:#FAFAF8}}
h1{{margin-top:30px;font-size:62px;line-height:1.04;font-weight:800;letter-spacing:-.035em;color:#0A0F1C;max-width:900px}}
p.sub{{margin-top:18px;font-size:25px;line-height:1.4;font-weight:500;color:#5A5A6E;max-width:820px}}
.url{{position:absolute;left:86px;bottom:52px;font-size:20px;font-weight:600;color:#8A8A80}}
.stat{{position:absolute;right:48px;bottom:48px;background:#fff;border:1px solid #E0E0D8;border-left:4px solid #0B6E23;
 border-radius:14px;padding:22px 32px 20px;text-align:right;box-shadow:0 6px 24px rgba(10,15,28,.06);max-width:420px}}
.stat b{{display:block;font-size:52px;font-weight:800;letter-spacing:-.03em;color:#0B6E23;line-height:1}}
.stat span{{display:block;margin-top:10px;font-size:16px;font-weight:600;color:#3A3A48;line-height:1.35}}
</style></head><body>
<div class="bar"></div>
<div class="wrap">
 <div class="brand">{leaf}ELEVATE AI SYSTEMS</div>
 <div class="pill">{pill}</div>
 <h1>{h1}</h1>
 <p class="sub">{sub}</p>
</div>
<div class="url">elevateaisystem.com</div>
<div class="stat"><b>{stat}</b><span>{statl}</span></div>
</body></html>"""

for fn, pill, h1, sub, stat, statl in CARDS:
    if ONLY and fn not in ONLY:
        continue
    page = HERE / (fn.replace('.png', '.html'))
    page.write_text(PAGE.format(leaf=LEAF, pill=html.escape(pill), h1=html.escape(h1),
                                sub=html.escape(sub), stat=html.escape(stat), statl=html.escape(statl)))
    subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--hide-scrollbars',
                    '--window-size=1200,630', '--virtual-time-budget=4000',
                    f'--screenshot={OUT / fn}', page.as_uri()],
                   check=True, capture_output=True)
    print('rendered', fn)
