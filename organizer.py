import os
import shutil
import threading
from pathlib import Path
import customtkinter as ctk
from tkinter import messagebox

ROOT_DIR_NAME = "Desktop_Organized"

FILE_TYPES = {
    "Documents": [".pdf", ".docx", ".doc", ".txt", ".pptx", ".xlsx"],
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp"],
    "Videos": [".mp4", ".mov", ".avi", ".mkv"],
    "Audio": [".mp3", ".wav", ".aac", ".flac"],
    "Archives": [".zip", ".rar", ".tar", ".gz"],
    "Code": [".py", ".js", ".java", ".cpp", ".c", ".html", ".css"],
}

APP_CATEGORIES = {
    "Utility": ["terminal", "cmd", "powershell", "settings"],
    "Social Media": ["facebook", "twitter", "instagram", "tiktok", "discord", "whatsapp"],
    "Productivity": ["notion", "slack", "asana", "trello", "teams", "outlook"],
    "Finance": ["mint", "quickbooks", "stripe", "binance", "coinbase"],
    "Photo & Video": ["photoshop", "lightroom", "premiere", "vlc", "canva"],
    "Reading": ["kindle", "calibre", "pdf", "chrome", "firefox", "edge"],
}

def get_desktop_path() -> Path:
    return Path.home() / "Desktop"

def ensure_dir(p: Path):
    p.mkdir(parents=True, exist_ok=True)

def move_item(src: Path, dst_dir: Path):
    ensure_dir(dst_dir)
    dst = dst_dir / src.name
    try:
        shutil.move(str(src), str(dst))
        return f"[OK] Moved: {src.name} -> {dst_dir.name}"
    except Exception as e:
        return f"[ERR] {src}: {e}"

def bucket_for_file(path: Path) -> str:
    ext = path.suffix.lower()
    for bucket, exts in FILE_TYPES.items():
        if ext in exts:
            return bucket
    return "Others"

def categorize_app_name(name: str) -> str:
    n = name.lower()
    for category, keywords in APP_CATEGORIES.items():
        for kw in keywords:
            if kw in n:
                return category
    return "Utility"

def organize_desktop(callback):
    """Run organization and report progress via callback."""
    desktop = get_desktop_path()
    root = desktop / ROOT_DIR_NAME
    ensure_dir(root)

    folders_dir = root / "Folders"
    apps_root = root / "Apps"
    files_root = root / "Files"
    ensure_dir(folders_dir)
    ensure_dir(apps_root)
    ensure_dir(files_root)

    for category in APP_CATEGORIES.keys():
        ensure_dir(apps_root / category)

    for item in desktop.iterdir():
        if item == root:
            continue

        if item.is_dir():
            msg = move_item(item, folders_dir)
            callback(msg)
        elif item.is_file():
            if item.suffix.lower() in [".lnk", ".url", ".exe", ".app", ".desktop"]:
                category = categorize_app_name(item.name)
                msg = move_item(item, apps_root / category)
                callback(msg)
            else:
                bucket = bucket_for_file(item)
                msg = move_item(item, files_root / bucket)
                callback(msg)

    callback("Organization complete!")

def restore_desktop(callback):
    """Restore items back to Desktop and report progress."""
    desktop = get_desktop_path()
    root = desktop / ROOT_DIR_NAME
    if not root.exists():
        callback("No organized folder found to restore.")
        return

    for category in root.iterdir():
        for item in category.rglob("*"):
            if item.is_file() or item.is_dir():
                msg = move_item(item, desktop)
                callback(msg)

    callback("Restore complete!")

# -------------------------------
# GUI with threading
# -------------------------------
class OrganizerApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Desktop Organizer")
        self.geometry("500x400")

        self.label = ctk.CTkLabel(self, text="Desktop Organizer", font=("Arial", 20))
        self.label.pack(pady=10)

        # Progress log box
        self.log_box = ctk.CTkTextbox(self, width=450, height=200)
        self.log_box.pack(pady=10)

        self.organize_btn = ctk.CTkButton(self, text="Organize Desktop", command=self.run_organize)
        self.organize_btn.pack(pady=5)

        self.restore_btn = ctk.CTkButton(self, text="Restore Desktop", command=self.run_restore)
        self.restore_btn.pack(pady=5)

        self.quit_btn = ctk.CTkButton(self, text="Quit", command=self.quit)
        self.quit_btn.pack(pady=5)

    def log(self, message):
        """Update log box safely from background thread."""
        self.log_box.insert("end", message + "\n")
        self.log_box.see("end")

    def run_in_thread(self, func):
        """Run heavy work in background thread."""
        thread = threading.Thread(target=func, daemon=True)
        thread.start()

    def run_organize(self):
        self.log("Starting organization...")
        self.run_in_thread(lambda: organize_desktop(self.log))

    def run_restore(self):
        self.log("Starting restore...")
        self.run_in_thread(lambda: restore_desktop(self.log))

if __name__ == "__main__":
    ctk.set_appearance_mode("dark")
    ctk.set_default_color_theme("blue")
    app = OrganizerApp()
    app.mainloop()