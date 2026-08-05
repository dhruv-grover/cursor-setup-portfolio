import json
import time

from file_utils import (
    get_youtube_folder,
    get_linkedin_folder,
    read_all_markdown,
)

from prompt_loader import load_prompt
from gemini_client import generate_response

from config import EXTRACT_PROMPT

from json_utils import (
    build_source_object,
    append_source,
    get_processed_sources,
)


def process_sources(
    expert: str,
    folder,
    source_type: str,
):
    """
    Processes all markdown files inside a folder
    (YouTube or LinkedIn) and appends them
    to the expert JSON.
    """

    if folder is None:
        print(f"\nNo {source_type} folder found.\n")
        return

    documents = read_all_markdown(folder)

    if not documents:
        print(f"\nNo {source_type} markdown files found.\n")
        return

    processed = get_processed_sources(expert)

    # Load the prompt only once
    prompt = load_prompt(EXTRACT_PROMPT)

    print(f"\n========== {source_type.upper()} ==========\n")

    for filename, content in documents:

        if filename in processed:

            print(f"Skipping already processed: {filename}")

            continue

        print(f"\nProcessing: {filename}")

        full_prompt = (
            prompt
            + "\n\n"
            + "-------------------------\n"
            + "SOURCE CONTENT\n"
            + "-------------------------\n\n"
            + content
        )

        print("Sending request to Gemini...")

        # -----------------------------
        # Gemini API
        # -----------------------------

        try:
            response = generate_response(full_prompt)

        except Exception as e:

            print(f"❌ Gemini API failed for {filename}")

            print(e)

            time.sleep(10)

            continue

        print("Gemini response received.")

        # -----------------------------
        # Parse JSON
        # -----------------------------

        try:
            extracted_json = json.loads(response)

        except json.JSONDecodeError:

            print(f"❌ Invalid JSON returned for {filename}")

            print(response)

            continue

        # -----------------------------
        # Build source object
        # -----------------------------

        source_object = build_source_object(
            filename=filename,
            source_type=source_type,
            markdown_content=content,
            extracted_json=extracted_json,
        )

        # -----------------------------
        # Save
        # -----------------------------

        append_source(
            expert_name=expert,
            source_data=source_object,
        )

        # Prevent duplicate processing
        # during the same run.
        processed.add(filename)

        print(f"✓ Saved: {filename}")

        # Prevent hitting Gemini rate limits
        time.sleep(3)


def main():

    experts = [

        "Armand Farrokh",
        "Alex Berman",
        "Connor Murray",
        "Donald Kelly",
        "Jason Bay",
        "John Barrows",
        "Michael Humblet",
        "Morgan J Ingram",
        "Taylor Haren",
        "TK Kader"

    ]

    for expert in experts:

        print("\n" + "=" * 80)
        print(f"Processing Expert: {expert}")
        print("=" * 80)

        process_sources(
            expert=expert,
            folder=get_youtube_folder(expert),
            source_type="YouTube",
        )

        process_sources(
            expert=expert,
            folder=get_linkedin_folder(expert),
            source_type="LinkedIn",
        )

        print(f"\n✓ Finished {expert}")

    print("\n🎉 Finished processing all experts.")


if __name__ == "__main__":
    main()