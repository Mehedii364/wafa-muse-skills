# Voucher Eligibility Check Compare

- **ID:** `shopping-offers-voucher-eligibility-check-compare`
- **Category:** Shopping & Offers (কেনাকাটা ও অফার)
- **Safety badge:** Check first
- **Status:** definition-only; not installed/tested in Muse
- **Credit:** MD. MEHEDI HASAN · Mehedi364 · WAFA ZONE

## Description
Voucher Eligibility Check নিয়ে বিকল্পগুলো তুলনা করে সেরাটি বেছে দেওয়া — কেনাকাটা ও অফার category-র জন্য Bangla-first workflow।

## When to use
যখন user Voucher Eligibility Check সম্পর্কে তুলনা চায় বা এই কাজটি দ্রুত, যাচাই করে শেষ করতে চায়।

## Inputs
Product, budget, delivery area

## Workflow
1. User-এর লক্ষ্য, deadline ও সীমা এক লাইনে নিশ্চিত করো; Voucher Eligibility Check-এর জন্য দরকারি তথ্য সংগ্রহ করো।
2. Source/fact যাচাই করো; যাচাই না হলে ‘যাচাই বাকি’ লেবেল দাও, অনুমানকে তথ্য বলো না।
3. Compare ধাপটি সম্পন্ন করো: মূল অংশ, বিকল্প/ঝুঁকি ও পরের action আলাদা করে সাজাও।
4. Output নিজে পড়ে ভুল, duplicate, cut-off, ভুল সংখ্যা ও privacy ঝুঁকি check করো।
5. Bangla numbered list-এ Done / Verified / Pendingসহ final result দাও।

## Output
Price table, per-piece math, delivery note, buy/wait verdict

## Safety rules
Cart total ও user confirm ছাড়া order নয়; headline discount বিশ্বাস করা যাবে না।

## Copy prompt
```text
Voucher Eligibility Check নিয়ে তুলনা করো। তথ্য যাচাই করে Bangla numbered list-এ দাও, যাচাই বাকি হলে লেবেল দাও, শেষে Done/Verified/Pending জানাও।
```

## Test checklist
- [ ] Title ও category ঠিক আছে
- [ ] Fact/source যাচাই হয়েছে বা যাচাই বাকি লেবেল আছে
- [ ] Output সম্পূর্ণ ও numbered list-এ আছে
- [ ] Safety rule ভাঙা হয়নি
- [ ] Credit ঠিক আছে
