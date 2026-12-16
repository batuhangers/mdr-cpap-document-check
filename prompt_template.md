# LLM review prompt

Use this same prompt for each case. Paste the checklist and one synthetic excerpt beneath it. Keep the human reference labels in `evaluation.csv` out of the prompt.

```text
Review the excerpt against the four checklist items. For each item, return item_id, status (Present / Partial / Not found), evidence_quote, and reason. Use only the supplied excerpt. Quote the exact supporting text when available. Use Not found if the excerpt contains no evidence for the item.
```
