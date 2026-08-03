# Human Feedback Analysis

Analyze human annotations from a CSV containing `item_id`, `annotator`, and `label`. The toolkit calculates coverage, pairwise agreement, and Cohen's kappa where two annotators overlap.

```bash
human-feedback-analysis annotations.csv --output feedback-report.json
pytest
```
