import json
import time

from prompt_loader import load_prompt
from gemini_client import generate_response

from config import (
    SYNTHESIZE_PROMPT,
    EXPERT_SUMMARIES_DIR,
)

from json_utils import expert_json_path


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
        "TK Kader",

    ]

    # ---------------------------------
    # Load synthesis prompt only once
    # ---------------------------------

    prompt = load_prompt(SYNTHESIZE_PROMPT)

    for expert in experts:

        print("\n" + "=" * 80)
        print(f"Processing Expert: {expert}")
        print("=" * 80)

        output_file = (
            EXPERT_SUMMARIES_DIR /
            f"{expert.replace(' ', '_')}.md"
        )

        # ---------------------------------
        # Skip if playbook already exists
        # ---------------------------------

        if output_file.exists():

            print(f"Skipping {expert} (playbook already exists).")

            continue

        # ---------------------------------
        # Load expert JSON
        # ---------------------------------

        json_path = expert_json_path(expert)

        if not json_path.exists():

            print(f"❌ Expert JSON not found for {expert}")

            continue

        with open(json_path, "r", encoding="utf-8") as file:

            expert_data = json.load(file)

        # ---------------------------------
        # Build full prompt
        # ---------------------------------

        full_prompt = (
            prompt
            + "\n\n"
            + "------------------------------------------------------------\n"
            + "STRUCTURED KNOWLEDGE BASE\n"
            + "------------------------------------------------------------\n\n"
            + json.dumps(
                expert_data,
                indent=4,
                ensure_ascii=False,
            )
        )

        print("Sending expert knowledge base to Gemini...\n")

        # ---------------------------------
        # Gemini
        # ---------------------------------

        try:

            response = generate_response(full_prompt)

        except Exception as e:

            print(f"❌ Gemini request failed for {expert}")

            print(e)

            time.sleep(10)

            continue

        print("Playbook received.\n")

        # ---------------------------------
        # Save markdown
        # ---------------------------------

        with open(output_file, "w", encoding="utf-8") as file:

            file.write(response)

        print(f"✓ Saved playbook to:\n{output_file}")

        # ---------------------------------
        # Prevent rate limiting
        # ---------------------------------

        time.sleep(5)

    print("\n🎉 Finished generating all expert playbooks.")


if __name__ == "__main__":
    main()