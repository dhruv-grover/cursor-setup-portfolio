from file_utils import (
    get_youtube_folder,
    get_linkedin_folder,
    read_all_markdown,
)


def process_expert(expert_name: str):

    print("=" * 80)
    print(f"Processing Expert: {expert_name}")
    print("=" * 80)

    youtube_folder = get_youtube_folder(expert_name)
    linkedin_folder = get_linkedin_folder(expert_name)

    youtube_documents = read_all_markdown(youtube_folder)
    linkedin_documents = read_all_markdown(linkedin_folder)

    print(f"\nYouTube Sources: {len(youtube_documents)}")
    print(f"LinkedIn Sources: {len(linkedin_documents)}")

    print("\nStarting processing...\n")

    total = 0

    # ------------------------
    # YouTube
    # ------------------------

    for filename, content in youtube_documents:

        total += 1

        print(f"[{total}] YouTube")
        print(f"File : {filename}")
        print(f"Characters : {len(content)}")
        print()

    # ------------------------
    # LinkedIn
    # ------------------------

    for filename, content in linkedin_documents:

        total += 1

        print(f"[{total}] LinkedIn")
        print(f"File : {filename}")
        print(f"Characters : {len(content)}")
        print()

    print("=" * 80)
    print(f"Finished processing {total} sources.")
    print("=" * 80)


if __name__ == "__main__":

    process_expert("Jason Bay")