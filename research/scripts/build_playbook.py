from prompt_loader import load_prompt
from gemini_client import generate_response

from config import (
    MASTER_PLAYBOOK_PROMPT,
    EXPERT_SUMMARIES_DIR,
    MASTER_PLAYBOOK,
)


def main():

    # ==========================================================
    # Load synthesis prompt
    # ==========================================================

    prompt = load_prompt(MASTER_PLAYBOOK_PROMPT)

    # ==========================================================
    # Collect expert playbooks
    # ==========================================================

    expert_files = sorted(
        EXPERT_SUMMARIES_DIR.glob("*.md")
    )

    if not expert_files:

        print("No expert playbooks found.")

        return

    print(f"Found {len(expert_files)} expert playbooks.\n")

    combined_playbooks = []

    for file in expert_files:

        print(f"Loading: {file.name}")

        try:

            with open(file, "r", encoding="utf-8") as f:

                content = f.read()

        except Exception as e:

            print(f"Failed to read {file.name}")
            print(e)
            continue

        combined_playbooks.append(
            f"""
============================================================
EXPERT PLAYBOOK
============================================================

Expert:
{file.stem.replace("_", " ")}

------------------------------------------------------------

{content}
"""
        )

    if not combined_playbooks:

        print("No expert playbooks could be loaded.")

        return

    # ==========================================================
    # Build final prompt
    # ==========================================================

    full_prompt = (
        prompt
        + "\n\n"
        + "============================================================\n"
        + "EXPERT PLAYBOOKS\n"
        + "============================================================\n\n"
        + "The following expert playbooks are provided in alphabetical order.\n\n"
        + "Treat every expert playbook as an equally important synthesized knowledge base.\n"
        + "Do NOT assume that earlier playbooks are more authoritative than later playbooks.\n"
        + "Cross-reference all expert playbooks before producing the final output.\n"
        + "Build one unified methodology based on the collective evidence from every expert.\n\n"
        + "\n\n".join(combined_playbooks)
    )

    print(f"\nTotal expert playbooks : {len(combined_playbooks)}")
    print(f"Prompt size            : {len(full_prompt):,} characters\n")

    print("Sending expert playbooks to Gemini...\n")

    # ==========================================================
    # Gemini
    # ==========================================================

    try:

        response = generate_response(full_prompt)

    except Exception as e:

        print("Gemini request failed.")
        print(e)
        return

    if not response.strip():

        print("Gemini returned an empty response.")
        return

    print("Master playbook received.\n")

    # ==========================================================
    # Save markdown (overwrite if it already exists)
    # ==========================================================

    try:

        with open(MASTER_PLAYBOOK, "w", encoding="utf-8") as f:

            f.write(response)

    except Exception as e:

        print("Failed to save the master playbook.")
        print(e)
        return

    print("✓ Master playbook saved successfully.")

    if MASTER_PLAYBOOK.exists():
        print("Existing playbook overwritten (if present).")

    print(f"\nSaved to:\n{MASTER_PLAYBOOK}")


if __name__ == "__main__":

    main()