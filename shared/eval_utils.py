"""Evaluation utilities for agent testing."""

import re
import time
import yaml
from dataclasses import dataclass, field
from pathlib import Path
from typing import Callable

from shared.base import AgentResult


@dataclass
class Scenario:
    """A test scenario for agent evaluation."""
    name: str
    description: str
    task: str
    expected_contains: list[str] = field(default_factory=list)
    expected_any: list[str] = field(default_factory=list)  # Pass if ANY of these match
    max_steps: int = 10


@dataclass
class EvalResult:
    """Result of evaluating an agent on a scenario."""
    scenario_name: str
    passed: bool
    output: str
    steps_count: int
    latency_ms: float
    tokens_used: int
    error: str | None = None


@dataclass
class EvalSummary:
    """Summary of evaluation results for a framework."""
    framework: str
    total_scenarios: int
    passed: int
    failed: int
    avg_latency_ms: float
    avg_tokens: float
    avg_steps: float
    results: list[EvalResult] = field(default_factory=list)


def load_scenarios(scenarios_path: Path | str) -> list[Scenario]:
    """Load test scenarios from a YAML file.

    Args:
        scenarios_path: Path to scenarios.yaml

    Returns:
        List of Scenario objects
    """
    path = Path(scenarios_path)
    with open(path) as f:
        data = yaml.safe_load(f)

    scenarios = []
    for s in data.get("scenarios", []):
        scenarios.append(Scenario(
            name=s["name"],
            description=s.get("description", ""),
            task=s["task"],
            expected_contains=s.get("expected_contains", []),
            expected_any=s.get("expected_any", []),
            max_steps=s.get("max_steps", 10),
        ))
    return scenarios


def normalize_output(text: str) -> str:
    """Normalize output for flexible matching.

    - Converts large numbers to word equivalents
    - Handles comma-formatted numbers
    """
    normalized = text.lower()

    # Find numbers (with optional commas) and convert large ones to words
    def replace_large_numbers(match):
        num_str = match.group(0).replace(",", "")
        try:
            num = float(num_str)
            if num >= 1_000_000_000:
                return f"{match.group(0)} billion"
            elif num >= 1_000_000:
                return f"{match.group(0)} million"
        except ValueError:
            pass
        return match.group(0)

    # Match numbers with optional commas and decimals
    normalized = re.sub(r'[\d,]+\.?\d*', replace_large_numbers, normalized)
    return normalized


def evaluate_scenario(
    agent_fn: Callable[[str], AgentResult],
    scenario: Scenario,
) -> EvalResult:
    """Evaluate an agent on a single scenario.

    Args:
        agent_fn: Function that takes a task and returns AgentResult
        scenario: The scenario to evaluate

    Returns:
        EvalResult with pass/fail and metrics
    """
    start_time = time.time()
    error = None
    result = None

    try:
        result = agent_fn(scenario.task)
    except Exception as e:
        error = str(e)

    latency_ms = (time.time() - start_time) * 1000

    if error or result is None:
        return EvalResult(
            scenario_name=scenario.name,
            passed=False,
            output="",
            steps_count=0,
            latency_ms=latency_ms,
            tokens_used=0,
            error=error,
        )

    # Normalize output for flexible matching (adds "billion"/"million" to large numbers)
    normalized_output = normalize_output(result.output)

    # Check if output contains ALL expected strings
    passed = all(
        expected.lower() in normalized_output
        for expected in scenario.expected_contains
    )

    # Check if output contains ANY of the alternative expected strings
    if scenario.expected_any and not any(
        expected.lower() in normalized_output
        for expected in scenario.expected_any
    ):
        passed = False

    # Check step count
    if len(result.steps) > scenario.max_steps:
        passed = False

    return EvalResult(
        scenario_name=scenario.name,
        passed=passed,
        output=result.output,
        steps_count=len(result.steps),
        latency_ms=latency_ms,
        tokens_used=result.metadata.get("tokens", 0),
        error=None,
    )


def run_evaluation(
    framework: str,
    agent_fn: Callable[[str], AgentResult],
    scenarios: list[Scenario],
    delay_between_scenarios: float = 1.0,
) -> EvalSummary:
    """Run evaluation on all scenarios for a framework.

    Args:
        framework: Name of the framework being evaluated
        agent_fn: Function that takes a task and returns AgentResult
        scenarios: List of scenarios to evaluate
        delay_between_scenarios: Seconds to wait between scenarios (rate limiting)

    Returns:
        EvalSummary with aggregated results
    """
    results = []
    for i, scenario in enumerate(scenarios):
        result = evaluate_scenario(agent_fn, scenario)
        results.append(result)
        print(f"  {scenario.name}: {'PASS' if result.passed else 'FAIL'}")

        # Rate limiting: wait between scenarios (except after last one)
        if delay_between_scenarios > 0 and i < len(scenarios) - 1:
            time.sleep(delay_between_scenarios)

    passed = sum(1 for r in results if r.passed)
    failed = len(results) - passed

    total_latency = sum(r.latency_ms for r in results)
    total_tokens = sum(r.tokens_used for r in results)
    total_steps = sum(r.steps_count for r in results)

    return EvalSummary(
        framework=framework,
        total_scenarios=len(results),
        passed=passed,
        failed=failed,
        avg_latency_ms=total_latency / len(results) if results else 0,
        avg_tokens=total_tokens / len(results) if results else 0,
        avg_steps=total_steps / len(results) if results else 0,
        results=results,
    )


def print_summary(summaries: list[EvalSummary]):
    """Print a comparison table of evaluation results.

    Args:
        summaries: List of EvalSummary for each framework
    """
    print("\n" + "=" * 70)
    print("EVALUATION SUMMARY")
    print("=" * 70)

    # Header
    print(f"{'Framework':<20} {'Pass':<8} {'Fail':<8} {'Latency':<12} {'Tokens':<10} {'Steps':<8}")
    print("-" * 70)

    for s in summaries:
        print(
            f"{s.framework:<20} "
            f"{s.passed:<8} "
            f"{s.failed:<8} "
            f"{s.avg_latency_ms:>8.0f} ms "
            f"{s.avg_tokens:>8.0f} "
            f"{s.avg_steps:>6.1f}"
        )

    print("=" * 70)
