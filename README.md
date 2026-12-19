# Python File Organizer

Command-line tool that sorts a messy folder into Images, Documents, Archives and more.

## Features
- Sorts files by extension into category folders (Images, Documents, Spreadsheets, Presentations, Audio, Video, Archives, Code, Other)
- --dry-run mode shows what would happen without moving anything
- Never overwrites: a name clash becomes "name (1).ext"
- Hidden files and sub-folders are left alone

## How to run
Needs Python 3.8+ and no extra packages.

~~~
python organize.py ~/Downloads --dry-run   # preview first
python organize.py ~/Downloads             # move the files
~~~

Edit the CATEGORIES dictionary in organize.py to add your own file types.
