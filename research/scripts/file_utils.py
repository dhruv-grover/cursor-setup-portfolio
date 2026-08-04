from pathlib import Path
import re

# Root folders
ROOT = Path(__file__).resolve().parent.parent

YOUTUBE_DIR = ROOT / "youtube-transcripts"
LINKEDIN_DIR = ROOT / "linkedin-posts"
SUMMARY_DIR = ROOT / "expert-summaries"


def normalize(text: str) -> str:
    """
    Lowercase and remove all non-alphanumeric characters.
    """
    return re.sub(r"[^a-z0-9]", "", text.lower())


def expert_keywords(expert_name: str) -> list[str]:
    """
    Convert an expert name into searchable keywords.

    Example:
    Morgan J Ingram -> ["morgan", "ingram"]
    Jason Bay -> ["jason", "bay"]
    TK Kader -> ["tk", "kader"]
    """

    words = re.findall(r"[a-zA-Z0-9]+", expert_name.lower())

    keywords = []

    for word in words:

        # Ignore middle initials like J, M, K etc.
        if len(word) == 1:
            continue

        keywords.append(word)

    return keywords


def folder_matches(folder_name: str, expert_name: str) -> bool:
    """
    Returns True if ALL important words of the expert name
    exist somewhere inside the folder name.

    Example:

    Folder:
    30-minutes-with-jason-bay

    Expert:
    Jason Bay

    -> True
    """

    folder = normalize(folder_name)

    for keyword in expert_keywords(expert_name):

        if normalize(keyword) not in folder:
            return False

    return True


def find_expert_folder(base_folder: Path, expert_name: str):
    """
    Finds the folder belonging to an expert.

    Works even if the folder contains extra words.

    Examples:

    30-minutes-with-jason-bay

    outbound-masterclass-jason-bay

    jason_bay

    all match Jason Bay.
    """

    if not base_folder.exists():
        return None

    for folder in base_folder.iterdir():

        if folder.is_dir():

            if folder_matches(folder.name, expert_name):
                return folder

    return None


def get_youtube_folder(expert_name: str):
    return find_expert_folder(YOUTUBE_DIR, expert_name)


def get_linkedin_folder(expert_name: str):
    return find_expert_folder(LINKEDIN_DIR, expert_name)


def get_markdown_files(folder: Path):
    """
    Returns all markdown files sorted alphabetically.
    """

    if folder is None:
        return []

    return sorted(folder.glob("*.md"))
    
def read_markdown_file(file_path: Path) -> str:
    """
    Reads a markdown file and returns its contents.
    """

    with open(file_path, "r", encoding="utf-8") as file:
        return file.read()


def read_all_markdown(folder: Path):
    """
    Reads every markdown file inside a folder.

    Returns:
        [
            (filename, content),
            (filename, content),
            ...
        ]
    """

    documents = []

    for file in get_markdown_files(folder):

        content = read_markdown_file(file)

        documents.append(
            (
                file.name,
                content
            )
        )

    return documents