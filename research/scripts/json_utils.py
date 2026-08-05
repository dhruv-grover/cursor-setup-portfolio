import json
from pathlib import Path
from datetime import datetime

from file_utils import SUMMARY_DIR


# research/expert-data/
EXPERT_DATA_DIR = SUMMARY_DIR.parent / "expert-data"


def expert_json_path(expert_name: str) -> Path:
    """
    Returns the JSON file path for an expert.
    """

    filename = expert_name.replace(" ", "_") + ".json"

    return EXPERT_DATA_DIR / filename


def create_expert_json(expert_name: str):
    """
    Creates an empty JSON file if it does not already exist.
    """

    path = expert_json_path(expert_name)

    if path.exists():
        return

    data = {
        "expert": expert_name,
        "generated_at": datetime.now().isoformat(),
        "sources": []
    }

    with open(path, "w", encoding="utf-8") as file:

        json.dump(
            data,
            file,
            indent=4,
            ensure_ascii=False
        )


def load_expert_json(expert_name: str):
    """
    Loads an expert JSON file.
    Creates it first if it doesn't exist.
    """

    create_expert_json(expert_name)

    path = expert_json_path(expert_name)

    with open(path, "r", encoding="utf-8") as file:

        return json.load(file)


def save_expert_json(expert_name: str, data):
    """
    Saves an expert JSON file.
    """

    path = expert_json_path(expert_name)

    with open(path, "w", encoding="utf-8") as file:

        json.dump(
            data,
            file,
            indent=4,
            ensure_ascii=False
        )

def append_source(expert_name: str, source_data: dict):
    """
    Appends one processed source to the expert JSON.
    """

    data = load_expert_json(expert_name)

    data["sources"].append(source_data)

    save_expert_json(expert_name, data)

import re


def build_source_object(
    filename: str,
    source_type: str,
    markdown_content: str,
    extracted_json: dict,
):
    """
    Builds the complete JSON object for one source.
    """

    title = ""
    published = ""
    url = ""

    # ----------------------------
    # Extract title
    # ----------------------------

    match = re.search(r"^#\s+(.*)", markdown_content, re.MULTILINE)

    if match:
        title = match.group(1).strip()

# ----------------------------
# Extract published date
# ----------------------------

    match = re.search(
        r"\*?\*?Published:\*?\*?\s*(.+)",
        markdown_content,
        re.IGNORECASE,
    )

    if match:
        published = match.group(1).strip()

# ----------------------------
# Extract URL
# ----------------------------

    match = re.search(
        r"\*?\*?(?:Video URL|Post URL|URL):\*?\*?\s*(https?://\S+)",
        markdown_content,
        re.IGNORECASE,
    )

    if match:
        url = match.group(1).strip()
        
    return {

        "filename": filename,

        "source_type": source_type,

        "title": title,

        "published": published,

        "url": url,

        "processed": True,

        "processed_at": datetime.now().isoformat(),

        "extracted": extracted_json,
    }
def get_processed_sources(expert_name: str):
    """
    Returns a set containing the filenames that have
    already been processed for an expert.
    """

    data = load_expert_json(expert_name)

    processed = set()

    for source in data["sources"]:

        if source.get("processed", False):

            processed.add(source["filename"])

    return processed