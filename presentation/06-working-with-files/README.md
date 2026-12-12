# 06. Working with Files

## The problem
Comparing two spreadsheets, merging lists or pulling numbers out of a PDF takes hours of careful copy and paste.

## The solution
Attach the file to the chat (paperclip icon or drag and drop) and describe what you want. Claude can read documents, PDFs, spreadsheets (CSV, Excel) and images.

## Steps
1. Click the paperclip, or drag the file into the chat.
2. Say what the file is and what you need.
3. Ask for the output as a table or a downloadable file.
4. Spot-check a few rows yourself.

## Example: compare two price lists
Two supplier price lists (made up), each with 200 products. Find products whose price changed by more than 5%.
- Manually: about 2 hours, easy to miss rows.
- With Claude: 5 minutes to ask, 15 minutes to spot-check 10 rows.

## Copyable prompt
```
I attached two price lists: old_prices.csv and new_prices.csv.
Match products by "Product code".
Give me a table of products whose price changed by more than 5%,
with old price, new price and % change, sorted by biggest change.
Also list any product codes that appear in only one file.
```

## Expected result
A sorted table of changed products, plus a list of products found in only one file.

## Other ideas
- Merge three team contact lists and remove duplicates.
- Turn a long PDF policy into a one-page summary.
- Pull totals from a photo of a receipt (made-up receipt for practice).

## Practice
Make two small made-up spreadsheets with a few differences. Ask Claude to find every difference, then check its answer.

## Warning
Never upload real customer, employee or confidential data unless your company has approved the tool for it.
