# Travel Safety Checklist Compare

- **ID:** `train-travel-travel-safety-checklist-compare`
- **Category:** Train & Travel (ট্রেন ও ভ্রমণ)
- **Safety badge:** Check first
- **Status:** definition-only; not installed/tested in Muse
- **Credit:** MD. MEHEDI HASAN · Mehedi364 · WAFA ZONE

## Description
Travel Safety Checklist নিয়ে বিকল্পগুলো তুলনা করে সেরাটি বেছে দেওয়া — ট্রেন ও ভ্রমণ category-র জন্য Bangla-first workflow।

## When to use
যখন user Travel Safety Checklist সম্পর্কে তুলনা চায় বা এই কাজটি দ্রুত, যাচাই করে শেষ করতে চায়।

## Inputs
From, to, date, passengers, budget

## Workflow
1. User-এর লক্ষ্য, deadline ও সীমা এক লাইনে নিশ্চিত করো; Travel Safety Checklist-এর জন্য দরকারি তথ্য সংগ্রহ করো।
2. Source/fact যাচাই করো; যাচাই না হলে ‘যাচাই বাকি’ লেবেল দাও, অনুমানকে তথ্য বলো না।
3. Compare ধাপটি সম্পন্ন করো: মূল অংশ, বিকল্প/ঝুঁকি ও পরের action আলাদা করে সাজাও।
4. Output নিজে পড়ে ভুল, duplicate, cut-off, ভুল সংখ্যা ও privacy ঝুঁকি check করো।
5. Bangla numbered list-এ Done / Verified / Pendingসহ final result দাও।

## Output
Route, time, fare note, checklist, source label

## Safety rules
Live fare/delay যাচাই ছাড়া নিশ্চিত বলা যাবে না; আনুমানিক হলে লেবেল দিতে হবে।

## Copy prompt
```text
Travel Safety Checklist নিয়ে তুলনা করো। তথ্য যাচাই করে Bangla numbered list-এ দাও, যাচাই বাকি হলে লেবেল দাও, শেষে Done/Verified/Pending জানাও।
```

## Test checklist
- [ ] Title ও category ঠিক আছে
- [ ] Fact/source যাচাই হয়েছে বা যাচাই বাকি লেবেল আছে
- [ ] Output সম্পূর্ণ ও numbered list-এ আছে
- [ ] Safety rule ভাঙা হয়নি
- [ ] Credit ঠিক আছে
