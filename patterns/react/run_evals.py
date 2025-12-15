#!/usr/bin/env python3
"""Evaluation runner for the ReAct pattern."""

import argparse
import sys
from pathlib import Path

# Add project root to path
project_root = Path(__file__).parent.parent.parent
sys.path.insert(0, str(project_root))

from shared.eval_utils import load_scenarios, run_evaluation, print_summary


def get_langchain_agent():
    """Get the LangChain implementation."""
    from patterns.react.langchain.agent import ReactAgent
    agent = ReactAgent()
    return agent.run


def get_autogen_agent():
    """Get the AutoGen implementation."""
    from patterns.react.autogen.agent import ReactAgent
    agent = ReactAgent()
    return agent.run


def get_openai_agent():
    """Get the OpenAI SDK implementation."""
    from patterns.react.openai.agent import ReactAgent
    agent = ReactAgent()
    return agent.run


FRAMEWORKS = {
    "langchain": get_langchain_agent,
    "autogen": get_autogen_agent,
    "openai": get_openai_agent,
}


def main():
    parser = argparse.ArgumentParser(description="Run ReAct pattern evaluations")
    parser.add_argument(
        "--framework",
        choices=list(FRAMEWORKS.keys()),
        help="Run only this framework (default: all)",
    )
    args = parser.parse_args()

    # Load scenarios
    scenarios_path = Path(__file__).parent / "scenarios.yaml"
    scenarios = load_scenarios(scenarios_path)
    print(f"Loaded {len(scenarios)} scenarios\n")

    # Determine which frameworks to run
    frameworks_to_run = (
        [args.framework] if args.framework else list(FRAMEWORKS.keys())
    )

    # Run evaluations
    summaries = []
    for framework in frameworks_to_run:
        print(f"Evaluating {framework}...")
        try:
            agent_fn = FRAMEWORKS[framework]()
            summary = run_evaluation(framework, agent_fn, scenarios)
            summaries.append(summary)
        except ImportError as e:
            print(f"  Skipping {framework}: {e}")
        except Exception as e:
            print(f"  Error running {framework}: {e}")
        print()

    # Print summary
    if summaries:
        print_summary(summaries)


if __name__ == "__main__":
    main()
