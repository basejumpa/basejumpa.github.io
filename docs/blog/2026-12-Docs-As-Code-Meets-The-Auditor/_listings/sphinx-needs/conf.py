project = "Infusion pump (fictional)"
extensions = ["myst_parser", "sphinx_needs"]
html_theme = "furo"
needs_types = [
    dict(directive="risk", title="Risk", prefix="RISK-", color="#eeeeee", style="node"),
    dict(directive="req", title="Requirement", prefix="REQ-", color="#eeeeee", style="node"),
    dict(directive="test", title="Test case", prefix="TC-", color="#eeeeee", style="node"),
]
needs_id_regex = "^[A-Z]+-[0-9]+$"
needs_links = {
    "mitigates": {"incoming": "is mitigated by", "outgoing": "mitigates"},
    "verifies": {"incoming": "is verified by", "outgoing": "verifies"},
}
