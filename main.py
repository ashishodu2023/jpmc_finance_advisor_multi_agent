"""JPMC Finance Advisor – multi-agent investment advice entry point."""
from __future__ import annotations

import argparse
import json
import logging
import sys
from pathlib import Path

from config.settings import get_openai_api_key, is_verbose, load_env_file
from crew import InvestmentCrew
from model.investment_models import parse_recommendation_from_text

logging.basicConfig(
    level=logging.DEBUG if is_verbose() else logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
)
logger = logging.getLogger(__name__)


def run_crew(verbose: bool = False) -> str:
    """Build the crew, run kickoff, and return the raw result string."""
    crew = InvestmentCrew().crew()
    result = crew.kickoff()
    return str(result) if result is not None else ""


def validate_and_print_result(raw_result: str, verbose: bool) -> None:
    """Print the result and, if possible, validate and display structured recommendation."""
    print("\n" + "=" * 60 + "\nFinal Result\n" + "=" * 60 + "\n")
    print(raw_result)
    parsed = parse_recommendation_from_text(raw_result)
    if parsed is not None:
        print("\n" + "-" * 60 + "\nValidated recommendation (structured):\n" + "-" * 60)
        print(parsed.to_display())
        if verbose:
            print("\nJSON:", json.dumps(parsed.model_dump(), indent=2))
    else:
        logger.info("Could not parse a structured InvestmentRecommendation from output (optional).")


def main() -> int:
    """Entry point: run the investment crew and optionally save output."""
    load_env_file()
    try:
        get_openai_api_key()
    except ValueError as e:
        print(f"Configuration error: {e}", file=sys.stderr)
        sys.exit(1)

    parser = argparse.ArgumentParser(description="Run the JPMC Finance Advisor multi-agent system.")
    parser.add_argument(
        "--output", "-o",
        type=Path,
        default=None,
        help="Write the final result text to this file.",
    )
    parser.add_argument(
        "--verbose", "-v",
        action="store_true",
        help="Verbose logging and show validated JSON if available.",
    )
    args = parser.parse_args()

    try:
        raw_result = run_crew(verbose=args.verbose)
        if not raw_result:
            logger.warning("Crew returned empty result.")
        validate_and_print_result(raw_result, verbose=args.verbose)
        if args.output:
            args.output.write_text(raw_result, encoding="utf-8")
            logger.info("Result written to %s", args.output)
        return 0
    except Exception as e:
        logger.exception("Crew run failed: %s", e)
        return 1


if __name__ == "__main__":
    sys.exit(main())
