Desktop Organizer - README.mdOverviewDesktop Organizer is a simple, user-friendly Python application that helps declutter your desktop by automatically organizing files, folders, and application shortcuts into categorized folders. It features a modern dark-mode GUI built with CustomTkinter, real-time progress logging, and a reversible "Restore" function.The app creates a main folder called Desktop_Organized on your desktop and sorts everything inside it, leaving your desktop clean while keeping all your items easily accessible.FeaturesOne-click organization: Moves files and folders from the desktop into structured categories.
Smart categorization:Files: Sorted by extension (Documents, Images, Videos, Audio, Archives, Code, Others).
Folders: All moved to a dedicated "Folders" section.
App shortcuts (.lnk, .url, .exe, etc.): Grouped by inferred category (e.g., Social Media, Productivity, Photo & Video) based on name keywords.

Restore function: Moves everything back to the desktop exactly as it was.
Real-time logging: See progress and any errors in the GUI window.
Threaded operation: GUI remains responsive during organization.
Cross-platform: Works on Windows, macOS, and Linux (desktop path detection via Path.home() / "Desktop").

Folder Structure After Organization

Desktop/
└── Desktop_Organized/
    ├── Folders/                  # All original folders
    ├── Apps/
    │   ├── Utility/
    │   ├── Social Media/
    │   ├── Productivity/
    │   ├── Finance/
    │   ├── Photo & Video/
    │   └── Reading/
    └── Files/
        ├── Documents/
        ├── Images/
        ├── Videos/
        ├── Audio/
        ├── Archives/
        ├── Code/
        └── Others/

RequirementsPython 3.6+
customtkinter library

Install the dependency:bash

pip install customtkinter

How to UseSave the script as organizer_gui.py.
Run it:

bash

python organizer_gui.py

In the GUI:Click Organize Desktop to sort everything.
View progress in the log box.
Click Restore Desktop to undo the organization.
Click Quit to close.

Warning: The script moves files (using shutil.move). It skips the Desktop_Organized folder itself to avoid recursion. Test on a non-critical desktop first if concerned.CustomizationYou can easily extend the categorization by editing the dictionaries in the code:FILE_TYPES: Add or modify file extensions.
APP_CATEGORIES: Add keywords or new categories for app shortcuts.

Limitations & NotesApp categorization is keyword-based and may not be perfect (e.g., relies on shortcut names containing words like "chrome" for browsers).
Does not handle nested organization beyond the initial sort.
On some systems (especially Linux), the desktop path might vary slightly, but Path.home() / "Desktop" works for most standard setups.
No undo beyond the full "Restore" button.

LicenseFeel free to use, modify, and share this script (MIT-style – no restrictions).Enjoy a cleaner desktop! 

