# MDR CPAP Document Check

A Biomedical Engineering student portfolio demo of an AI-assisted first pass over technical documentation for the fictional AeroSleep CPAP-200. The workflow takes a short excerpt, asks an LLM to assign four evidence labels and quote its sources, then compares those labels with a human reference.

**Educational use only.** All excerpts and document references are synthetic. The rubric checks selected evidence within each excerpt. Use this demo for practice only. It does not determine MDR conformity or support clinical decisions.

## EU MDR Annex II mapping

| ID | Check | Reference |
| --- | --- | --- |
| `CHK-01` | Intended Purpose | §1.1(a) |
| `CHK-02` | Instructions for Use / Labeling | §2 |
| `CHK-03` | Risk Management Reference | §5, using ISO 14971 outputs as an example |
| `CHK-04` | Verification & Validation Evidence | §6 |

See the [scoring rules](checklist.md), [EU MDR official text](https://eur-lex.europa.eu/eli/reg/2017/745/oj/eng), and [ISO 14971 overview](https://www.iso.org/standard/14971).

## Repository structure

| File | Contents |
| --- | --- |
| [`README.md`](README.md) | Project guide and results |
| [`checklist.md`](checklist.md) | Four checks and scoring rules |
| [`sample_cases.md`](sample_cases.md) | Three synthetic excerpts |
| [`prompt_template.md`](prompt_template.md) | Reusable review prompt |
| [`evaluation.csv`](evaluation.csv) | Human reference labels, Claude labels, evidence quotes, and review notes |
| [`compare_results.py`](compare_results.py) | Standard-library Python script for scoring and mismatch review |
| [`review.ipynb`](review.ipynb) | Guided notebook with a label-editing exercise |

## LLM prompt

```text
Review the excerpt against the four checklist items. For each item, return item_id, status (Present / Partial / Not found), evidence_quote, and reason. Use only the supplied excerpt. Quote the exact supporting text when available. Use Not found if the excerpt contains no evidence for the item.
```

For a manual rerun, send this prompt with the checklist and one case at a time. Enter the returned status and quote in `ai_status` and `ai_evidence`, and record your human finding in `review_note`. Keep `expected` fixed. Update the model, run date, and summary after rerunning the comparison.

- **Model** — Claude Sonnet (5.5 medium)
- **Run date** — 2026-12-16

## Run the evaluation

**Terminal.** Open the repository folder and run the command below. Python 3 and the included CSV are sufficient. On Windows, use `python compare_results.py` if your installer provides the `python` command.

```bash
python3 compare_results.py
```

**Google Colab.** Download `review.ipynb` and `evaluation.csv` from this repository. Open Colab, choose **File → Upload notebook**, and select `review.ipynb`. Once connected, open the **Files** sidebar and upload `evaluation.csv` to the runtime's default folder (`/content`). Select **Runtime → Run all**. Upload the CSV again if you start a new runtime. [Google Colab FAQ](https://research.google.com/colaboratory/faq.html)

## Evaluation summary

**12/12 (100%)** of Claude's labels matched the human reference across the three synthetic cases.

| Case | Matches |
| --- | --- |
| `CASE-01` | 4/4 |
| `CASE-02` | 4/4 |
| `CASE-03` | 4/4 |

In `CASE-03`, the explicit scoring rules and exact-quote prompt helped Claude correctly mark both vague assertions as `Partial`. The risk management statement identifies no file or recorded outputs, and “Testing completed successfully” names no test, report, or concrete result. These three short synthetic cases are a small educational demo. The agreement score applies only to these examples.
