from file_utils import (
    get_youtube_folder,
    read_all_markdown,
)

folder = get_youtube_folder("Jason Bay")

documents = read_all_markdown(folder)

print(f"Found {len(documents)} documents\n")

print("First filename:")
print(documents[0][0])

print("\nFirst 500 characters:\n")

print(documents[0][1][:500])