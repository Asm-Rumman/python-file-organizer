#!/usr/bin/env python3
"""Sort the files in a folder into sub-folders by type (Images, Documents, ...).

Usage:
    python organize.py ~/Downloads --dry-run   # preview only
    python organize.py ~/Downloads             # actually move files
"""
import argparse
import shutil
from pathlib import Path

CATEGORIES = {
    "Images": {".jpg", ".jpeg", ".png", ".gif", ".bmp", ".webp", ".svg"},
    "Documents": {".pdf", ".doc", ".docx", ".txt", ".odt", ".rtf", ".md"},
    "Spreadsheets": {".xls", ".xlsx", ".csv", ".ods"},
    "Presentations": {".ppt", ".pptx", ".odp"},
    "Audio": {".mp3", ".wav", ".aac", ".flac", ".m4a"},
    "Video": {".mp4", ".mkv", ".avi", ".mov", ".webm"},
    "Archives": {".zip", ".rar", ".7z", ".tar", ".gz"},
    "Code": {".py", ".java", ".cpp", ".js", ".html", ".css", ".sh"},
}


def category_for(path: Path) -> str:
    ext = path.suffix.lower()
    for name, extensions in CATEGORIES.items():
        if ext in extensions:
            return name
    return "Other"


def unique_target(target: Path) -> Path:
    """Add ' (1)', ' (2)' ... to the name if a file with the same name already exists."""
    counter = 1
    candidate = target
    while candidate.exists():
        candidate = target.with_name(f"{target.stem} ({counter}){target.suffix}")
        counter += 1
    return candidate


def organize(folder: Path, dry_run: bool = False) -> dict:
    """Move files in 'folder' (not sub-folders) into category folders. Returns counts per category."""
    counts = {}
    for item in sorted(folder.iterdir()):
        if not item.is_file() or item.name.startswith("."):
            continue
        category = category_for(item)
        destination = folder / category
        counts[category] = counts.get(category, 0) + 1
        print(f"{'[dry-run] ' if dry_run else ''}{item.name} -> {category}/")
        if not dry_run:
            destination.mkdir(exist_ok=True)
            shutil.move(str(item), str(unique_target(destination / item.name)))
    return counts


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("folder", type=Path, help="folder to organize")
    parser.add_argument("--dry-run", action="store_true", help="show what would happen without moving anything")
    args = parser.parse_args()
    if not args.folder.is_dir():
        parser.error(f"{args.folder} is not a folder")
    counts = organize(args.folder, args.dry_run)
    total = sum(counts.values())
    print(f"\n{total} file(s) {'would be ' if args.dry_run else ''}organized.")


if __name__ == "__main__":
    main()
