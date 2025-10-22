#!/usr/bin/env python3
"""
Crude Chinese to Cantonese Translation Tool

A CLI tool that reads text files from the 'in/' directory,
maps Mandarin characters to Cantonese characters using mappings.json,
and outputs the translated text to the 'out/' directory.
"""

import json
import os
import sys
import argparse
from pathlib import Path


def load_mappings(mappings_file="mappings.json"):
    """Load character mappings from JSON file."""
    try:
        with open(mappings_file, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"Error: {mappings_file} not found!")
        sys.exit(1)
    except json.JSONDecodeError as e:
        print(f"Error: Invalid JSON in {mappings_file}: {e}")
        sys.exit(1)


def translate_text(text, mappings):
    """
    Translate text by replacing Mandarin characters with Cantonese characters.

    Args:
        text (str): Input text to translate
        mappings (dict): Dictionary mapping Mandarin to Cantonese characters

    Returns:
        str: Translated text
    """
    # Sort mappings by length (longest first) to handle multi-character phrases
    sorted_mappings = sorted(mappings.items(), key=lambda x: len(x[0]), reverse=True)

    translated_text = text

    for mandarin, cantonese in sorted_mappings:
        translated_text = translated_text.replace(mandarin, cantonese)

    return translated_text


def process_file(input_file, output_file, mappings):
    """Process a single file from input to output."""
    try:
        # Read input file
        with open(input_file, "r", encoding="utf-8") as f:
            content = f.read()

        # Translate content
        translated_content = translate_text(content, mappings)

        # Write to output file
        with open(output_file, "w", encoding="utf-8") as f:
            f.write(translated_content)

        print(f"✓ Processed: {input_file} -> {output_file}")
        return True

    except Exception as e:
        print(f"✗ Error processing {input_file}: {e}")
        return False


def main():
    """Main CLI function."""
    parser = argparse.ArgumentParser(
        description="Translate Mandarin characters to Cantonese characters",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python crude-chinese-to-cantonese-translation.py
  python crude-chinese-to-cantonese-translation.py --input custom.txt
  python crude-chinese-to-cantonese-translation.py --verbose
        """,
    )

    parser.add_argument(
        "--input",
        "-i",
        help="Specific input file to process (default: process all files in in/ directory)",
    )

    parser.add_argument(
        "--output", "-o", help="Output file name (only used with --input)"
    )

    parser.add_argument(
        "--verbose", "-v", action="store_true", help="Show detailed output"
    )

    args = parser.parse_args()

    # Load mappings
    if args.verbose:
        print("Loading mappings from mappings.json...")

    mappings = load_mappings("mappings.json")

    if args.verbose:
        print(f"Loaded {len(mappings)} character mappings")

    # Ensure directories exist
    os.makedirs("in", exist_ok=True)
    os.makedirs("out", exist_ok=True)

    success_count = 0
    total_count = 0

    if args.input:
        # Process single file
        input_path = Path(args.input)
        if not input_path.exists():
            print(f"Error: Input file '{args.input}' not found!")
            sys.exit(1)

        # Determine output filename
        if args.output:
            output_path = Path("out") / args.output
        else:
            output_path = (
                Path("out") / f"{input_path.stem}_cantonese{input_path.suffix}"
            )

        total_count = 1
        if process_file(input_path, output_path, mappings):
            success_count = 1

    else:
        # Process all files in in/ directory
        input_dir = Path("in")
        if not input_dir.exists() or not any(input_dir.iterdir()):
            print("No files found in 'in/' directory!")
            print("Please add some text files to the 'in/' directory and try again.")
            sys.exit(1)

        # Get all text files
        text_extensions = {
            ".txt",
            ".md",
            ".tex",
            ".py",
            ".js",
            ".html",
            ".xml",
            ".json",
        }
        input_files = [
            f
            for f in input_dir.iterdir()
            if f.is_file() and f.suffix.lower() in text_extensions
        ]

        if not input_files:
            print("No supported text files found in 'in/' directory!")
            print(f"Supported extensions: {', '.join(text_extensions)}")
            sys.exit(1)

        total_count = len(input_files)

        for input_file in input_files:
            output_file = (
                Path("out") / f"{input_file.stem}_cantonese{input_file.suffix}"
            )
            if process_file(input_file, output_file, mappings):
                success_count += 1

    # Summary
    print(f"\nTranslation complete!")
    print(f"Successfully processed: {success_count}/{total_count} files")

    if success_count < total_count:
        sys.exit(1)


if __name__ == "__main__":
    main()
