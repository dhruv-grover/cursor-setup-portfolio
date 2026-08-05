import json

from prompt_loader import load_prompt
from gemini_client import generate_response

from config import (
    SYNTHESIZE_PROMPT,
    EXPERT_SUMMARIES_DIR,
)

from json_utils import expert_json_path

def main():

    expert = "Jason Bay"

    output_file = EXPERT_SUMMARIES_DIR / f"{expert.replace(' ', '_')}.md"

    if output_file.exists():

        print(f"Skipping {expert} (playbook already exists).")

        return

    # -----------------------------
    # Load expert JSON
    # -----------------------------

    json_path = expert_json_path(expert)

    with open(json_path, "r", encoding="utf-8") as file:

        expert_data = json.load(file)

    # -----------------------------
    # Load synthesis prompt
    # -----------------------------

    prompt = load_prompt(SYNTHESIZE_PROMPT)

    # -----------------------------
    # Build full prompt
    # -----------------------------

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

    # -----------------------------
    # Gemini
    # -----------------------------

    try:

        response = generate_response(full_prompt)

    except Exception as e:

        print("❌ Gemini request failed.")

        print(e)

        return

    print("Playbook received.\n")

    # -----------------------------
    # Save markdown
    # -----------------------------

    with open(output_file, "w", encoding="utf-8") as file:

        file.write(response)

    print(f"✓ Saved playbook to:\n{output_file}")


if __name__ == "__main__":
    main()