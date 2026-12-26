#!/usr/bin/env python3
import json, re, os, html
from pathlib import Path
from collections import Counter

ROOT = Path.home()/"workspace/proactivity/2026-12-26-wafa-skill-library-1000"
CREDIT = "MD. MEHEDI HASAN · Mehedi364 · WAFA ZONE"

# category: (slug, bangla, subjects[17], inputs, output, safety, badge)
CATS = [
 ("Video & Shorts","ভিডিও ও Shorts",
  ["Train Journey Short","Phone Privacy Short","Health Awareness Short","Money Saving Short","Job Circular Short","District Story Short","Weather Alert Short","Exam Tips Short","Shopping Offer Short","AI Tool Warning Short","Village Life Short","Travel Guide Short","Salary Explainer Short","Vaccine Reminder Short","Scam Warning Short","History Story Short","Product Review Short"],
  "Topic, verified facts, target duration, audience","Script, scene list, voiceover text, caption, frame checklist",
  "AI voice/visual label দিতে হবে; ভুল তথ্য, অন্যের clip/music copy করা যাবে না।","Check first"),
 ("YouTube & Facebook","YouTube ও Facebook",
  ["Channel Growth Plan","Video Title Set","Thumbnail Brief","Pinned Comment Set","Community Post","Reel Caption Set","Playlist Plan","Analytics Review","Comment Reply Drafts","Content Calendar","Series Plan","Hook Library","Description Template","Hashtag Set","Cross-Post Plan","Audience Poll","Weekly Report"],
  "Channel stats, recent posts, goal","Ranked plan, titles/captions, posting schedule, metrics checklist",
  "Fake view/subscriber/like, spam comment, অন্যের content reupload করা যাবে না।","Safe"),
 ("Train & Travel","ট্রেন ও ভ্রমণ",
  ["Route Timetable Card","Ticket Rule Explainer","Station Guide","Journey Cost Estimate","Seat Class Compare","Weekly Off-Day Check","Delay Notice Summary","Luggage Checklist","Family Trip Plan","District Tour Plan","Bus Route Card","River Journey Guide","Hotel Area Shortlist","Travel Safety Checklist","Map Route Brief","Fare Compare","Holiday Rush Plan"],
  "From, to, date, passengers, budget","Route, time, fare note, checklist, source label",
  "Live fare/delay যাচাই ছাড়া নিশ্চিত বলা যাবে না; আনুমানিক হলে লেবেল দিতে হবে।","Check first"),
 ("Jobs & Exam","চাকরি ও পরীক্ষা",
  ["Circular Summary","Eligibility Match","Application Checklist","Exam Syllabus Map","MCQ Practice Set","Written Answer Practice","Viva Question Set","Admit Card Tracker","Fee Calculator","Deadline Reminder","CV Builder","Cover Letter Draft","Typing Practice Plan","Math Weakness Drill","English Grammar Drill","Bangla Grammar Drill","Result Checker Guide"],
  "Circular/link, education, age, deadline","Eligibility label, checklist, practice set, next step",
  "Preview ও user OK ছাড়া submit নয়; fee circular থেকে যাচাই করতে হবে।","Check first"),
 ("Shopping & Offers","কেনাকাটা ও অফার",
  ["Offer Verification","Per-Piece Price Math","Diaper Price Compare","Grocery Basket Compare","Voucher Eligibility Check","Free Delivery Check","Fake Discount Audit","Rice Cooker Shortlist","Tablet Price Compare","TV Price Compare","Beauty BOGO Compare","Book Offer Compare","Pharmacy Price Compare","Fashion Sale Compare","Electronics Sale Compare","Furniture Offer Compare","Marketplace Safety Check"],
  "Product, budget, delivery area","Price table, per-piece math, delivery note, buy/wait verdict",
  "Cart total ও user confirm ছাড়া order নয়; headline discount বিশ্বাস করা যাবে না।","Check first"),
 ("Website & App","ওয়েবসাইট ও অ্যাপ",
  ["Landing Page Plan","Admin Panel Plan","Login Flow Design","Database Schema Draft","API Endpoint Map","Mobile Layout Audit","SEO Checklist","Speed Audit","Form Validation Plan","Offline Mode Plan","PWA Checklist","Bug Report Template","Release Checklist","Backup Plan","Privacy Page Draft","Terms Page Draft","User Guide Draft"],
  "Project goal, users, features","Spec, page list, schema/API map, test checklist",
  "Secret/key frontend-এ রাখা যাবে না; deploy-এর আগে preview ও backup লাগবে।","Check first"),
 ("Documents & PDF","ডকুমেন্ট ও PDF",
  ["Bangla PDF Layout","Calendar Page Design","CV One-Page","Application Letter","Notice Summary","Report Formatter","Table Cleanup","Photo ID Sheet","Certificate Draft","Invoice Template","Receipt Template","Study Note PDF","Question Book Layout","Answer Sheet Layout","Poster Text Layout","Leaflet Draft","Checklist PDF"],
  "Text/data, page size, purpose","Print-ready layout brief, headings, page checklist",
  "Bangla shaping যাচাই করতে হবে; ব্যক্তিগত তথ্য অপ্রয়োজনে ছাপা যাবে না।","Safe"),
 ("Money & Hisab","টাকা ও হিসাব",
  ["Monthly Budget Sheet","Salary Breakdown","Overtime Calculator","Loan Installment Plan","Cash Hisab Ledger","Savings Goal Plan","Eid Bonus Estimate","Leave Encashment Estimate","Expense Category Review","Debt Payoff Plan","Family Budget Split","Shop Price List","Service Price List","Income Idea Audit","Bill Reminder Plan","Emergency Fund Plan","Yearly Money Review"],
  "Income, expenses, dates, amounts as given","Exact hisab table, total, remaining, next date",
  "সংখ্যা যেভাবে দেওয়া হবে সেভাবেই লিখতে হবে; অনুমান হলে লেবেল দিতে হবে।","Safe"),
 ("Family & Health","পরিবার ও স্বাস্থ্য",
  ["Baby Food Chart","Vaccine Reminder","Vitamin Campaign Note","Doctor Visit Questions","Medicine Price Note","Health Symptom Diary","Family Document Checklist","Birth Registration Guide","School Admission Checklist","Elder Care Routine","Pregnancy Care Note","Nutrition Meal Plan","Water Safety Note","Heat Safety Note","Winter Care Checklist","First Aid Basics","Hospital Bag Checklist"],
  "Age, date, symptoms/context if given","Plain Bangla guide, dates, warning signs, next step",
  "Diagnosis নয়; জরুরি লক্ষণে doctor/hospital পরামর্শ দিতে হবে।","Check first"),
 ("Study","পড়াশোনা",
  ["Chapter Summary","Exam Routine Plan","Revision Schedule","Note Making","MCQ Explanation","Math Step Solver","English Translation Practice","Bangla Essay Outline","History Timeline","Economics Concept Map","Islamic Studies Note","ICT Concept Note","Geography Map Note","Science Diagram Brief","Memory Trick Set","Weak Topic Drill","Result Analysis"],
  "Subject, chapter, exam date, level","Simple explanation, examples, practice questions",
  "Exam-এ copy/cheating সহায়তা নয়; নিজে শেখার জন্য ব্যাখ্যা দিতে হবে।","Safe"),
 ("Security & Privacy","নিরাপত্তা ও privacy",
  ["Password Safety Audit","Phishing Link Check","Account Recovery Guide","Privacy Settings Review","Public Website Audit","Permission Review","Backup Safety Plan","Scam Message Analysis","Fake Offer Warning","Data Sharing Review","Child Photo Safety","Location Sharing Review","App Permission Audit","Router Safety Checklist","Email Safety Review","Social Profile Privacy","Incident Response Note"],
  "Link/screenshot/settings, owner permission status","Risk list, fix steps, verify checklist",
  "অন্যের account/data-তে অনুমতি ছাড়া প্রবেশ নয়; deep test শুধু owner permission-এ।","Owner permission only"),
 ("Bangladesh Local Info","বাংলাদেশের স্থানীয় তথ্য",
  ["District Info Card","Union Service Guide","Upazila Office Guide","College Notice Summary","Local News Brief","Weather District Note","River Erosion Note","Market Price Note","Road Condition Note","Electricity Notice Summary","Water Supply Note","Local Event Plan","Blood Donation Post","Volunteer Activity Note","Village History Note","Local Hero Story","Public Service Guide"],
  "District/union, topic, date","Verified summary, source, date, next step",
  "গুজব নয়; তারিখ ও source যাচাই করে যাচাই বাকি লেবেল দিতে হবে।","Check first"),
 ("Productivity","কাজের গতি ও পরিকল্পনা",
  ["Daily Task Plan","Weekly Review","Deadline Tracker","Meeting Note Summary","Decision List","Priority Matrix","Reminder Plan","File Naming System","Folder Cleanup Plan","Idea Capture Sheet","Project Status Report","Habit Tracker","Time Block Plan","Checklist Builder","Template Library","Automation Idea Audit","Focus Session Plan"],
  "Tasks, deadlines, priority","Numbered plan, done/pending, next action",
  "ব্যক্তিগত তথ্য অপ্রয়োজনে share করা যাবে না।","Safe"),
 ("Design","ডিজাইন",
  ["Logo Brief","Poster Layout","Facebook Cover Brief","YouTube Banner Brief","ID Card Layout","Calendar Design Brief","Price List Design","Shop Sign Brief","Invitation Card Brief","Certificate Design Brief","Social Post Template","Product Photo Brief","Color Palette Set","Font Pairing Guide","Icon Set Brief","Infographic Layout","Presentation Slide Brief"],
  "Purpose, size, text, brand colors","Layout brief, colors, fonts, export checklist",
  "অন্যের logo/design copy নয়; original design বানাতে হবে।","Safe"),
 ("Coding","কোডিং",
  ["Bug Fix Plan","Code Review Checklist","API Integration Plan","Database Query Draft","Form Validation Code","Search Feature Plan","Pagination Plan","File Upload Plan","Authentication Flow","Error Handling Plan","Test Case Set","Refactor Plan","Performance Fix Plan","Security Header Checklist","Deployment Checklist","README Draft","Changelog Draft"],
  "Stack, code/error, goal","Step plan, code outline, tests, rollback note",
  "Secret hardcode নয়; destructive command-এর আগে backup/confirm লাগবে।","Check first"),
 ("Automation","অটোমেশন",
  ["Daily Report Automation","Offer Watch Plan","News Watch Plan","Deadline Watch Plan","Views Check Plan","Backup Reminder","File Organizer Plan","Spreadsheet Formula Set","Email Draft Workflow","Social Post Schedule","Data Entry Checklist","Report Generator Plan","Alert Message Template","Sync Checklist","Archive Plan","Monitoring Dashboard Brief","Workflow Audit"],
  "Trigger, frequency, source, destination","Workflow steps, alert rules, stop condition",
  "Spam, fake engagement, unauthorized scraping/automation করা যাবে না।","Check first"),
]

ACTIONS = [
 ("Plan","পরিকল্পনা", "ধাপে ধাপে পরিকল্পনা তৈরি করা"),
 ("Create","তৈরি", "ব্যবহারযোগ্য খসড়া তৈরি করা"),
 ("Audit","যাচাই", "ভুল, ঝুঁকি ও ঘাটতি খুঁজে বের করা"),
 ("Compare","তুলনা", "বিকল্পগুলো তুলনা করে সেরাটি বেছে দেওয়া"),
]

def slug(s): return re.sub(r'[^a-z0-9]+','-',s.lower()).strip('-')

skills=[]
for cat,bn,subjects,inputs,output,safety,badge in CATS:
    for subj in subjects:
        for act,act_bn,act_desc in ACTIONS:
            title=f"{subj} {act}"
            sid=slug(cat+"-"+title)
            desc=f"{subj} নিয়ে {act_desc} — {bn} category-র জন্য Bangla-first workflow।"
            when=f"যখন user {subj} সম্পর্কে {act_bn} চায় বা এই কাজটি দ্রুত, যাচাই করে শেষ করতে চায়।"
            workflow=[
              f"User-এর লক্ষ্য, deadline ও সীমা এক লাইনে নিশ্চিত করো; {subj}-এর জন্য দরকারি তথ্য সংগ্রহ করো।",
              "Source/fact যাচাই করো; যাচাই না হলে ‘যাচাই বাকি’ লেবেল দাও, অনুমানকে তথ্য বলো না।",
              f"{act} ধাপটি সম্পন্ন করো: মূল অংশ, বিকল্প/ঝুঁকি ও পরের action আলাদা করে সাজাও।",
              "Output নিজে পড়ে ভুল, duplicate, cut-off, ভুল সংখ্যা ও privacy ঝুঁকি check করো।",
              "Bangla numbered list-এ Done / Verified / Pendingসহ final result দাও।",
            ]
            prompt=f"{subj} নিয়ে {act_bn} করো। তথ্য যাচাই করে Bangla numbered list-এ দাও, যাচাই বাকি হলে লেবেল দাও, শেষে Done/Verified/Pending জানাও।"
            tests=["Title ও category ঠিক আছে","Fact/source যাচাই হয়েছে বা যাচাই বাকি লেবেল আছে","Output সম্পূর্ণ ও numbered list-এ আছে","Safety rule ভাঙা হয়নি","Credit ঠিক আছে"]
            skills.append(dict(id=sid,title=title,category=cat,category_bn=bn,description=desc,
              when_to_use=when,inputs=inputs,workflow=workflow,output=output,safety=safety,
              safety_badge=badge,copy_prompt=prompt,test_checklist=tests,credit=CREDIT,
              status="definition-only; not installed/tested in Muse"))

assert len(skills)>=1000, len(skills)
assert len({s['id'] for s in skills})==len(skills)
assert len({s['title'] for s in skills})==len(skills)

# write catalog + skill files
(ROOT/"catalog.json").write_text(json.dumps({"name":"WAFA Skill Library","count":len(skills),
 "existing_custom_skills":72,"note":"Skill definitions/catalog pack. Not all installed/tested in Muse.",
 "credit":CREDIT,"skills":skills},ensure_ascii=False,indent=1),encoding="utf-8")
for s in skills:
    d=ROOT/"skills"/slug(s['category']); d.mkdir(parents=True,exist_ok=True)
    md=f"""# {s['title']}

- **ID:** `{s['id']}`
- **Category:** {s['category']} ({s['category_bn']})
- **Safety badge:** {s['safety_badge']}
- **Status:** {s['status']}
- **Credit:** {CREDIT}

## Description
{s['description']}

## When to use
{s['when_to_use']}

## Inputs
{s['inputs']}

## Workflow
"""+"\n".join(f"{i+1}. {w}" for i,w in enumerate(s['workflow']))+f"""

## Output
{s['output']}

## Safety rules
{s['safety']}

## Copy prompt
```text
{s['copy_prompt']}
```

## Test checklist
"""+"\n".join(f"- [ ] {t}" for t in s['test_checklist'])+"\n"
    (d/f"{s['id']}.md").write_text(md,encoding="utf-8")

counts=Counter(s['category'] for s in skills)
cat_rows="\n".join(f"| {c} | {n} |" for c,n in counts.items())
readme=f"""# WAFA Skill Library — 1000+ Muse Skills

**{CREDIT}**

A Bangla-first catalog of **{len(skills)} original Muse skill definitions** for video, YouTube/Facebook, train/travel, jobs/exam, shopping, website/app, documents, money/hisab, family/health, study, security/privacy, Bangladesh local info, productivity, design, coding and automation.

> Honest note: this is a skill-definition catalog pack. Not every definition is installed or individually tested inside Muse. Each skill includes workflow, inputs, output, safety rules, copy prompt and test checklist. Existing custom skills in the owner's workspace: 72 (counted separately).

## Categories

| Category | Skills |
|---|---:|
{cat_rows}
| **Total** | **{len(skills)}** |

## How to use

1. Open `index.html` (GitHub Pages preview) and search/filter.
2. Copy the prompt from a skill card, or open its file under `skills/`.
3. Paste the prompt/workflow into Muse and add your topic, facts and deadline.
4. Follow the safety badge: **Safe**, **Check first**, or **Owner permission only**.

## Safety

Original content only. No hacking others, referral farming, fake engagement, piracy, credential theft or bypass instructions. Verify facts, label unverified items, and get owner permission before deep security testing.

## Files

- `catalog.json` — machine-readable catalog
- `skills/` — one Markdown file per skill
- `index.html` — searchable preview
- `VALIDATION.txt` — count/duplicate/safety scan result

## License

MIT — see `LICENSE`.
"""
(ROOT/"README.md").write_text(readme,encoding="utf-8")
(ROOT/"LICENSE").write_text(f"""MIT License

Copyright (c) 2026 MD. MEHEDI HASAN (Mehedi364, WAFA ZONE)

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
""",encoding="utf-8")

# preview index.html with compact embedded data
compact=[{k:s[k] for k in ("id","title","category","category_bn","description","safety_badge","copy_prompt")} for s in skills]
data=json.dumps(compact,ensure_ascii=False).replace("</","<\\/")
cats=json.dumps(sorted(counts),ensure_ascii=False)
page=f"""<!DOCTYPE html><html lang="bn"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>WAFA Skill Library — {len(skills)} Skills</title>
<style>
*{{box-sizing:border-box}}body{{margin:0;font-family:system-ui,'Noto Sans Bengali',sans-serif;background:#0b1220;color:#e8eefc}}
header{{padding:28px 20px;background:linear-gradient(135deg,#123,#1b3a6b)}}h1{{margin:0 0 8px;font-size:30px}}
.sub{{opacity:.85}}.bar{{display:flex;gap:10px;flex-wrap:wrap;padding:16px 20px;position:sticky;top:0;background:#0b1220}}
input,select{{padding:11px 14px;border-radius:10px;border:1px solid #335;background:#13203c;color:#fff;font-size:16px}}
input{{flex:1;min-width:200px}}main{{padding:0 20px 30px;display:grid;grid-template-columns:repeat(auto-fill,minmax(270px,1fr));gap:14px}}
.card{{background:#13203c;border:1px solid #27406e;border-radius:14px;padding:16px}}.card h3{{margin:0 0 8px;font-size:17px}}
.meta{{font-size:13px;opacity:.8}}.badge{{display:inline-block;padding:2px 9px;border-radius:99px;background:#1d5c3a;font-size:12px}}
button{{margin-top:10px;padding:8px 14px;border:0;border-radius:9px;background:#f5b301;font-weight:700;cursor:pointer}}
footer{{padding:20px;text-align:center;opacity:.8}}#count{{padding:0 20px 12px;font-weight:700}}
</style></head><body>
<header><h1>WAFA Skill Library</h1><div class="sub">{len(skills)} original Muse skill definitions · Bangla-first · {CREDIT}</div>
<div class="sub">Definition catalog — not every skill is installed/tested in Muse. Existing custom skills: 72 (separate).</div></header>
<div class="bar"><input id="q" placeholder="Search skill..."><select id="c"><option value="">All categories</option></select></div>
<div id="count"></div><main id="grid"></main>
<footer>{CREDIT}</footer>
<script>
const DATA={data};const CATS={cats};
const sel=document.getElementById('c');CATS.forEach(c=>{{const o=document.createElement('option');o.value=o.textContent=c;sel.appendChild(o)}});
function render(){{const q=document.getElementById('q').value.toLowerCase(),c=sel.value;
 const list=DATA.filter(s=>(!c||s.category===c)&&(!q||(s.title+s.category+s.description).toLowerCase().includes(q)));
 document.getElementById('count').textContent=list.length+' skills found (showing first 60)';
 document.getElementById('grid').innerHTML=list.slice(0,60).map(s=>`<div class="card"><h3>${{s.title}}</h3>
 <div class="meta">${{s.category}} · ${{s.category_bn}}</div><p>${{s.description}}</p>
 <span class="badge">${{s.safety_badge}}</span><br><button onclick="navigator.clipboard.writeText(this.dataset.p)" data-p="${{s.copy_prompt.replace(/"/g,'&quot;')}}">Copy prompt</button></div>`).join('')}}
document.getElementById('q').addEventListener('input',render);sel.addEventListener('change',render);render();
</script></body></html>"""
(ROOT/"index.html").write_text(page,encoding="utf-8")
(ROOT/"preview"/"index.html").write_text(page,encoding="utf-8")
print(len(skills)); print(counts)
