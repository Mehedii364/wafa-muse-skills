# Electricity Notice Summary Audit

- **ID:** `bangladesh-local-info-electricity-notice-summary-audit`
- **Category:** Bangladesh Local Info (বাংলাদেশের স্থানীয় তথ্য)
- **Safety badge:** Check first
- **Status:** definition-only; not installed/tested in Muse
- **Credit:** MD. MEHEDI HASAN · Mehedi364 · WAFA ZONE

## Description
Electricity Notice Summary নিয়ে ভুল, ঝুঁকি ও ঘাটতি খুঁজে বের করা — বাংলাদেশের স্থানীয় তথ্য category-র জন্য Bangla-first workflow।

## When to use
যখন user Electricity Notice Summary সম্পর্কে যাচাই চায় বা এই কাজটি দ্রুত, যাচাই করে শেষ করতে চায়।

## Inputs
District/union, topic, date

## Workflow
1. User-এর লক্ষ্য, deadline ও সীমা এক লাইনে নিশ্চিত করো; Electricity Notice Summary-এর জন্য দরকারি তথ্য সংগ্রহ করো।
2. Source/fact যাচাই করো; যাচাই না হলে ‘যাচাই বাকি’ লেবেল দাও, অনুমানকে তথ্য বলো না।
3. Audit ধাপটি সম্পন্ন করো: মূল অংশ, বিকল্প/ঝুঁকি ও পরের action আলাদা করে সাজাও।
4. Output নিজে পড়ে ভুল, duplicate, cut-off, ভুল সংখ্যা ও privacy ঝুঁকি check করো।
5. Bangla numbered list-এ Done / Verified / Pendingসহ final result দাও।

## Output
Verified summary, source, date, next step

## Safety rules
গুজব নয়; তারিখ ও source যাচাই করে যাচাই বাকি লেবেল দিতে হবে।

## Copy prompt
```text
Electricity Notice Summary নিয়ে যাচাই করো। তথ্য যাচাই করে Bangla numbered list-এ দাও, যাচাই বাকি হলে লেবেল দাও, শেষে Done/Verified/Pending জানাও।
```

## Test checklist
- [ ] Title ও category ঠিক আছে
- [ ] Fact/source যাচাই হয়েছে বা যাচাই বাকি লেবেল আছে
- [ ] Output সম্পূর্ণ ও numbered list-এ আছে
- [ ] Safety rule ভাঙা হয়নি
- [ ] Credit ঠিক আছে
