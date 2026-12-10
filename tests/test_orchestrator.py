"""Smoke test without an LLM: model=None builds the graph, so no API key is needed.

The cleaning agent needs a model, so these tests cover the graph shape and the
PII path, which stops before cleaning. The full run is example_usage.py.
"""

import pandas as pd

from data_analyst_agent import DataAnalystAgent


def test_graph_has_expected_edges():
    graph = DataAnalystAgent(model=None)._compiled_graph.get_graph()
    edges = {(edge.source, edge.target, edge.conditional) for edge in graph.edges}

    assert edges == {
        ("__start__", "pii_check", False),
        ("pii_check", "clean_data", True),
        ("pii_check", "__end__", True),
        ("clean_data", "run_eda", True),
        ("clean_data", "__end__", True),
        ("run_eda", "__end__", False),
    }


def test_pii_column_stops_before_cleaning(tmp_path):
    csv_path = tmp_path / "customers.csv"
    pd.DataFrame({"name": ["Ann", "Bo"], "email": ["a@x.com", "b@x.com"]}).to_csv(csv_path, index=False)

    agent = DataAnalystAgent(model=None)
    agent.invoke_workflow(str(csv_path))

    # With model=None, the cleaning node would fail if it ran, so reaching here means it was skipped.
    assert agent.get_pii_flags() == ["email"]
    assert agent.get_data_cleaned() is None
    assert agent.get_eda_summary() is None
