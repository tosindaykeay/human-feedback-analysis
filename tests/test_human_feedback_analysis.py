from human_feedback_analysis import analyze

def test_perfect_agreement_has_kappa_one():
    rows = [{"item_id": "1", "annotator": "a", "label": "yes"}, {"item_id": "1", "annotator": "b", "label": "yes"}, {"item_id": "2", "annotator": "a", "label": "no"}, {"item_id": "2", "annotator": "b", "label": "no"}]
    report = analyze(rows)
    assert report["pairwise_agreement"] == 1.0 and report["cohen_kappa"] == 1.0
