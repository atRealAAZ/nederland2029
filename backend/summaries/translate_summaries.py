#!/usr/bin/env python3
"""
Script to translate Dutch party summaries to English using OpenAI API.
Creates English versions of all party summary JSON files.

Usage:
    python translate_summaries.py

Requirements:
    pip install openai

    Set environment variable:
    export OPENAI_API_KEY='your-api-key-here'
"""

import json
import os
from pathlib import Path
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

# Initialize OpenAI client
client = OpenAI(api_key=os.environ.get("OPENAI_API_KEY"))

DATABASE_DIR = Path(__file__).parent.parent / "database" 
OUTPUT_DIR = DATABASE_DIR  # Will create *_en.json files in same directory

# All party files to translate
PARTY_FILES = [
    "pvv_summary.json",
    "gl_summary.json",
    "vvd_summary.json",
    "nsc_summary.json",
    "d66_summary.json",
    "bbb_summary.json",
    "cda_summary.json",
    "sp_summary.json",
    "denk_summary.json",
    "pvdd_summary.json",
    "fvd_summary.json",
    "sgp_summary.json",
    "cu_summary.json",
    "volt_summary.json",
    "ja21_summary.json"
]


def translate_text(text: str, context: str = "") -> str:
    """
    Translate Dutch text to English using OpenAI API.

    Args:
        text: Dutch text to translate
        context: Additional context about what is being translated

    Returns:
        Translated English text
    """
    prompt = f"""Translate the following Dutch political party text to English.

IMPORTANT INSTRUCTIONS:
- Maintain a neutral, factual tone
- Preserve political terminology accurately
- Keep the same structure and formatting
- Do not add opinions or interpretations
- Translate policy positions faithfully without bias
{f'- Context: {context}' if context else ''}

Dutch text:
{text}

Provide ONLY the English translation, no explanations or additional text."""

    response = client.chat.completions.create(
        model="gpt-5-mini",
        messages=[
            {"role": "system", "content": "You are a professional translator specializing in political content. Translate accurately and neutrally."},
            {"role": "user", "content": prompt}
        ]
    )

    return response.choices[0].message.content.strip()


def translate_party_summary(input_file: Path) -> dict:
    """
    Translate a party summary JSON file from Dutch to English.

    Args:
        input_file: Path to the Dutch JSON file

    Returns:
        Translated party data dictionary
    """
    print(f"\n{'='*60}")
    print(f"Translating: {input_file.name}")
    print(f"{'='*60}")

    # Load Dutch data
    with open(input_file, 'r', encoding='utf-8') as f:
        dutch_data = json.load(f)

    # Get the party key (e.g., "PVV", "GL", etc.)
    party_key = list(dutch_data.keys())[0]
    dutch_party = dutch_data[party_key]

    print(f"Party: {party_key}")

    # Translate each field
    print("Translating current_vision...")
    current_vision_en = translate_text(
        dutch_party["current_vision"],
        context="This is a political party's assessment of the current state of the Netherlands"
    )

    print("Translating future_vision...")
    future_vision_en = translate_text(
        dutch_party["future_vision"],
        context="This is a political party's vision for the future of the Netherlands"
    )

    print("Translating key_policies...")
    key_policies_en = []
    for i, policy in enumerate(dutch_party["key_policies"], 1):
        print(f"  - Translating policy {i}/{len(dutch_party['key_policies'])}...")
        policy_en = translate_text(
            policy,
            context="This is a key policy point from a political party's program"
        )
        key_policies_en.append(policy_en)

    # Create English version
    english_data = {
        party_key: {
            "current_vision": current_vision_en,
            "future_vision": future_vision_en,
            "key_policies": key_policies_en
        }
    }

    print(f"✓ Successfully translated {party_key}")

    return english_data


def main():
    """Main function to translate all party summaries."""

    # Check API key
    if not os.environ.get("OPENAI_API_KEY"):
        print("ERROR: OPENAI_API_KEY environment variable not set!")
        print("Please set it with: export OPENAI_API_KEY='your-api-key-here'")
        return

    print("Dutch Political Party Summary Translator")
    print("=" * 60)
    print(f"Input directory: {DATABASE_DIR}")
    print(f"Output directory: {OUTPUT_DIR}")
    print(f"Files to translate: {len(PARTY_FILES)}")
    print()

    # Confirm before starting
    response = input("Start translation? This will use OpenAI API credits. (y/n): ")
    if response.lower() != 'y':
        print("Translation cancelled.")
        return

    translated_count = 0
    failed = []

    for filename in PARTY_FILES:
        input_path = DATABASE_DIR / "nl" / filename
        output_filename = filename.replace('.json', '_en.json')
        output_path = OUTPUT_DIR / "en" / output_filename

        # Skip if English version already exists
        if output_path.exists():
            response = input(f"\n{output_filename} already exists. Overwrite? (y/n): ")
            if response.lower() != 'y':
                print(f"Skipping {filename}")
                continue

        try:
            # Translate
            english_data = translate_party_summary(input_path)

            # Save to file
            with open(output_path, 'w', encoding='utf-8') as f:
                json.dump(english_data, f, ensure_ascii=False, indent=2)

            print(f"✓ Saved to: {output_filename}")
            translated_count += 1

        except Exception as e:
            print(f"✗ ERROR translating {filename}: {e}")
            failed.append(filename)
            continue

    # Summary
    print("\n" + "=" * 60)
    print("TRANSLATION COMPLETE")
    print("=" * 60)
    print(f"Successfully translated: {translated_count}/{len(PARTY_FILES)}")

    if failed:
        print(f"\nFailed translations ({len(failed)}):")
        for f in failed:
            print(f"  - {f}")
    else:
        print("\n✓ All translations completed successfully!")

    print("\nEnglish summary files are ready in the database directory.")


if __name__ == "__main__":
    main()
