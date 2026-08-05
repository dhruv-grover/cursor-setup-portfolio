import json

from file_utils import (
    get_youtube_folder,
    read_all_markdown,
)

from json_utils import build_source_object


def main():

    expert = "Jason Bay"

    folder = get_youtube_folder(expert)

    documents = read_all_markdown(folder)

    filename, content = documents[0]

    # Fake Gemini response
    extracted_json = {
        "summary": "Test summary",
        "key_topics": ["Cold Email"],
        "actionable_recommendations": [],
        "frameworks": [],
        "metrics": [],
        "common_mistakes": []
    }

    source = build_source_object(
        filename=filename,
        source_type="YouTube",
        markdown_content=content,
        extracted_json=extracted_json,
    )

    print(json.dumps(source, indent=4))


if __name__ == "__main__":
    main()