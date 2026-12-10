import argparse
import logging
import warnings
from contextlib import redirect_stdout

warnings.filterwarnings("ignore", category=FutureWarning)
logging.basicConfig(level=logging.INFO)

from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

from data_analyst_agent import DataAnalystAgent


def run_and_print(agent):
    """Run the pipeline on the sample CSV and print the results."""
    # Update the CSV path for your local dataset.
    csv_path = "./data/cafe_sales.csv"

    print("\n=== Running Pipeline ===")
    agent.invoke_workflow(
        filepath=csv_path,
        user_instructions="Apply standard cleaning, then keep types consistent.",
    )

    print("\n=== Pipeline Complete ===\n")

    cleaned_df = agent.get_data_cleaned()
    summary = agent.get_eda_summary()
    recommendations = agent.get_eda_recommendations()

    print("=== Cleaned Data Preview ===")
    if cleaned_df is not None:
        print(cleaned_df.head())
    else:
        print("No cleaned data produced.")

    print("\n=== EDA Summary ===")
    print(summary or "No summary produced.")

    print("\n=== EDA Recommendations ===")
    if recommendations:
        for i, item in enumerate(recommendations, start=1):
            print(f"{i}. {item}")
    else:
        print("No recommendations produced.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Run the pipeline on the sample CSV.")
    parser.add_argument(
        "--save-docs",
        action="store_true",
        help="Write docs/graph.png and the printed results to docs/sample_run.txt.",
    )
    args = parser.parse_args()

    load_dotenv()

    llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)
    agent = DataAnalystAgent(model=llm)

    # Save a visual diagram of the graph, and with --save-docs the results too.
    if args.save_docs:
        agent._compiled_graph.get_graph().draw_mermaid_png(output_file_path="docs/graph.png")
        with open("docs/sample_run.txt", "w", encoding="utf-8") as f, redirect_stdout(f):
            run_and_print(agent)
        print("Saved docs/graph.png and docs/sample_run.txt")
    else:
        agent._compiled_graph.get_graph().draw_mermaid_png(output_file_path="graph.png")
        print("Graph diagram saved to graph.png")
        run_and_print(agent)
