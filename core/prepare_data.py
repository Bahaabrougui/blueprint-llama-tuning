"""
A script to generate, from a single strategic blueprint JSON a diverse set of
instruction-based training examples for the "Re-expression" phase.

Output: A training_data.jsonl file
Format per example:
{
    "instruction": <string>,
    "context": <string>,
    "response": ""
}

Notes:
- `response` is kept empty for now, refilled in a next step of the
    ingestion pipeline by the re-expression model will fill it later.
"""

import json
from pathlib import Path
import yaml

from core.utils.utility import blueprint_to_context


def generate_training_set(
        blue_print_file_path: str,
        training_data_output_path: str,
) -> None:
    # Load blueprint file
    try:
        with open(Path(blue_print_file_path), "r", encoding="utf-8") as f:
            blueprint = json.load(f)
    except FileNotFoundError:
        raise FileNotFoundError(
            f"Blueprint file not found at"
            f" {Path(blue_print_file_path).resolve()}"
        )

    context_text = blueprint_to_context(blueprint)

    # Load instructions
    with open("prompts/instructions.yaml", "r", encoding="utf-8") as f:
        instructions = yaml.safe_load(f)["instructions"]

    # Create examples triplets
    examples = [
        {
            "instruction": instr,
            "context": context_text,
            "response": ""
        }
        for instr in instructions
    ]

    # Save as JSONL
    with open(Path(training_data_output_path), "w", encoding="utf-8") as f:
        for ex in examples:
            f.write(json.dumps(ex, ensure_ascii=False) + "\n")

    print(f"Generated {len(examples)} training examples "
          f"-> {Path(training_data_output_path).resolve()}")


if __name__ == '__main__':
    import argparse

    parser = argparse.ArgumentParser(
        description='Generate data for fine-tuning.'
    )

    parser.add_argument(
        '--blueprint_path',
        type=str,
        default='../local_data/strategic_blueprint.json',
        help='Blueprint file path.'
    )

    parser.add_argument(
        '--training_data_output_path',
        type=str,
        default='../local_data/training.jsonl',
        help='Output training data path.'
    )

    args = parser.parse_args()
    generate_training_set(args.blueprint_path, args.training_data_output_path)
