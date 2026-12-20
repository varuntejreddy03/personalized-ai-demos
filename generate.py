#!/usr/bin/env python3
import json, html, os, re
BASE=os.path.dirname(os.path.abspath(__file__))
data=json.load(open(os.path.join(BASE,'demos.json')))
def slug(s): return re.sub(r'[^a-z0-9]+','-',s.lower()).strip('-')
CSS="""
*{box-sizing:border-box}body{margin:0;font-family:Inter,system-ui,-apple-system,Segoe UI,Roboto,sans-serif;background:#f7f3ea;color:#17201a}
header{padding:18px 24px;display:flex;justify-content:space-between;gap:16px;flex-wrap:wrap;border-bottom:1px solid #ddd2bd;background:#fffdf7}
.brand{font-weight:800}.tag{color:#5b665e;font-size:14px}
main{max-width:1120px;margin:0 auto;padding:42px 22px 56px}
.eyebrow{letter-spacing:.14em;text-transform:uppercase;font-size:12px;font-weight:800;color:#0b6b3a}
h1{font-size:clamp(34px,6vw,62px);line-height:1.02;margin:12px 0 16px;max-width:820px}
.lead{font-size:19px;line-height:1.55;color:#3d4a40;max-width:760px}
.grid{display:grid;grid-template-columns:1fr 1fr;gap:22px;margin-top:34px}@media(max-width:820px){.grid{grid-template-columns:1fr}}
.card{background:#fff;border:1px solid #e2d9c6;border-radius:20px;padding:24px;box-shadow:0 12px 32px rgba(60,50,20,.07)}
.card h2{margin:0 0 12px;font-size:22px}.issue{border-left:5px solid #d97706}.fix{border-left:5px solid #0b6b3a}
.phone{background:#0f2418;color:#eef7f0;border-radius:26px;padding:20px}
.phone h2{color:#fff}.chat{display:flex;flex-direction:column;gap:10px;margin-top:16px}
.bubble{max-width:88%;padding:11px 14px;border-radius:16px;line-height:1.45;font-size:15px}
.cust{align-self:flex-end;background:#dcf8c6;color:#17201a;border-bottom-right-radius:4px}
.agent{align-self:flex-start;background:#fff;color:#17201a;border-bottom-left-radius:4px}
.who{font-size:11px;font-weight:800;letter-spacing:.08em;text-transform:uppercase;opacity:.65;margin-bottom:4px}
.report{background:#17201a;color:#f2f5f0}.report li{margin:8px 0;line-height:1.5}
.steps{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;margin-top:22px}@media(max-width:820px){.steps{grid-template-columns:1fr}}
.step{background:#fff;border:1px solid #e2d9c6;border-radius:16px;padding:18px}.step b{color:#0b6b3a}
.cta{margin-top:30px;background:#0b6b3a;color:#fff;border-radius:20px;padding:26px}
.cta a{color:#fff;font-weight:800}
footer{max-width:1120px;margin:0 auto;padding:0 22px 36px;color:#6a746c;font-size:13px;line-height:1.5}
.pill{display:inline-block;background:#e7f4ec;color:#0b6b3a;border-radius:999px;padding:6px 12px;font-weight:700;font-size:13px;margin:4px 4px 0 0}
"""
for d in data:
    s=d.get('slug') or slug(d['company']); d['slug']=s
    pills=''.join(f'<span class="pill">{html.escape(x)}</span>' for x in d['services'])
    chat=''.join(f'<div class="bubble {"cust" if who=="Customer" else "agent"}"><div class="who">{who}</div>{html.escape(msg)}</div>' for who,msg in d['chat'])
    report=''.join(f'<li>{html.escape(x)}</li>' for x in d['report'])
    page=f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Demo for {html.escape(d['company'])} — AI lead agent by Varun</title><meta name="robots" content="noindex"><style>{CSS}</style></head><body>
<header><div class="brand">Personalized demo for {html.escape(d['company'])}</div><div class="tag">Prepared by Varun · varuntej.in · {html.escape(d['city'])}, {html.escape(d['country'])}</div></header>
<main><div class="eyebrow">Built for {html.escape(d['company'])} only</div>
<h1>{html.escape(d['headline'])}</h1><p class="lead">{html.escape(d['intro'])}</p><div>{pills}</div>
<div class="grid">
<section class="card issue"><h2>The issue I found</h2><p>{html.escape(d['issue'])}</p></section>
<section class="card fix"><h2>How the agent fixes it</h2><p>{html.escape(d['fix'])}</p></section>
<section class="card phone"><h2>Example conversation</h2><p style="color:#cfe5d6">A sample enquiry, answered in seconds — with your services, not a generic script.</p><div class="chat">{chat}</div></section>
<section class="card report"><h2>What your team receives</h2><ul>{report}</ul><p>No new app for customers. Your team only steps in for the qualified enquiry.</p></section>
</div>
<div class="steps"><div class="step"><b>1. Instant first reply</b><p>Every enquiry gets an answer right away, including evenings and weekends.</p></div>
<div class="step"><b>2. Right questions</b><p>The agent collects the details {html.escape(d['company'])} actually needs before quoting or confirming.</p></div>
<div class="step"><b>3. Clean handover</b><p>A short summary lands with your team, ready to close — plus a daily lead report.</p></div></div>
<section class="cta"><h2>Want this live for {html.escape(d['company'])}?</h2><p>Reply to my email and I will set up a version with your real prices, availability rules and handover process. Setup + monthly maintenance, no hire needed.</p><p>— Varun, <a href="https://varuntej.in">varuntej.in</a></p></section>
</main><footer>Demo prepared for {html.escape(d['company'])} by Varun. This is a sample conversation only — no real messages are sent from this page, and it is not affiliated with {html.escape(d['company'])}. Details shown are based on your public website.</footer>
</body></html>"""
    out=os.path.join(BASE,'demo',s); os.makedirs(out,exist_ok=True)
    open(os.path.join(out,'index.html'),'w').write(page)
index="<!doctype html><html><head><meta charset=utf-8><title>Personalized AI lead demos by Varun</title><meta name=robots content=noindex></head><body style='font-family:system-ui;padding:40px'><h1>Personalized AI lead demos</h1><p>Each business receives its own private demo link by email.</p><p>— Varun, <a href='https://varuntej.in'>varuntej.in</a></p></body></html>"
open(os.path.join(BASE,'index.html'),'w').write(index)
print('\n'.join(d['slug'] for d in data))
