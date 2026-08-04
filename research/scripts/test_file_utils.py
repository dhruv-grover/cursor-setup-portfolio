from file_utils import (
    get_youtube_folder,
    get_linkedin_folder,
)

expert = "Jason Bay"

youtube = get_youtube_folder(expert)
linkedin = get_linkedin_folder(expert)

print("\nSearching for:", expert)

print("\nYouTube Folder:")
print(youtube)

print("\nLinkedIn Folder:")
print(linkedin)

from file_utils import (
    get_youtube_folder,
    get_linkedin_folder,
    get_markdown_files,
)

expert = "Jason Bay"

youtube = get_youtube_folder(expert)
linkedin = get_linkedin_folder(expert)

print("\nYouTube Folder:")
print(youtube)

print("\nYouTube Markdown Files:")

for file in get_markdown_files(youtube):
    print(file.name)

print("\nLinkedIn Folder:")
print(linkedin)

print("\nLinkedIn Markdown Files:")

for file in get_markdown_files(linkedin):
    print(file.name)