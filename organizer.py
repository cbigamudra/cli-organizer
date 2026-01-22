import os
import json
import yaml
import logging
import argparse
from pathlib import Path
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.progress import track

console = Console()

# Setup logging
logging.basicConfig(
    filename='organizer_debug.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

DEFAULT_CONFIG = {
    'Images': ['.jpg', '.jpeg', '.png', '.gif', '.svg'],
    'Documents': ['.pdf', '.docx', '.txt', '.xlsx', '.pptx', '.csv'],
    'Videos': ['.mp4', '.mov', '.avi', '.mkv'],
    'Archives': ['.zip', '.tar.gz', '.rar', '.7z'],
    'Audio': ['.mp3', '.wav', '.flac'],
    'Code': ['.py', '.js', '.html', '.css', '.cpp', '.java']
}

HISTORY_FILE = ".organizer_history.json"
CONFIG_FILE = "config.yaml"

def load_config():
    if not os.path.exists(CONFIG_FILE):
        with open(CONFIG_FILE, 'w') as f:
            yaml.dump(DEFAULT_CONFIG, f)
        return DEFAULT_CONFIG
    with open(CONFIG_FILE, 'r') as f:
        return yaml.load(f, Loader=yaml.FullLoader)

def get_reverse_map(config):
    """Turns {Folder: [Exts]} into {Ext: Folder}"""
    reverse_map = {}
    for folder, exts in config.items():
        for ext in exts:
            reverse_map[ext.lower()] = folder
    return reverse_map

def organize(target_dir, dry_run=False, recursive=False):
    path = Path(target_dir)
    config = load_config()
    file_map = get_reverse_map(config)
    history = []
    
    # logic to find files
    pattern = "**/*" if recursive else "*"
    files_to_move = [f for f in path.glob(pattern) if f.is_file() and f.suffix.lower() in file_map]

    if not files_to_move:
        console.print("[yellow]Everything looks tidy! No files to move.[/yellow]")
        return

    table = Table(title="✨ Organization Plan", show_header=True, header_style="bold cyan")
    table.add_column("File", style="dim")
    table.add_column("Category", style="green")

    valid_moves = []
    for file in files_to_move:
        # Don't organize the script or config itself
        if file.name in [__file__, CONFIG_FILE, HISTORY_FILE]: continue
        
        dest_folder_name = file_map[file.suffix.lower()]
        dest_folder = path / dest_folder_name
        dest_path = dest_folder / file.name

        if not dest_path.exists():
            table.add_row(file.name, dest_folder_name)
            valid_moves.append((file, dest_folder, dest_path))

    console.print(table)

    if not dry_run and valid_moves:
        for file, folder, dest in track(valid_moves, description="Sorting..."):
            folder.mkdir(exist_ok=True)
            history.append({"from": str(dest.absolute()), "to": str(file.absolute())})
            file.rename(dest)
            logging.info(f"MOVED: {file.name} to {folder}")
        
        with open(HISTORY_FILE, 'w') as f:
            json.dump(history, f)
        console.print(Panel(f"[bold green]Done![/bold green] Moved {len(history)} files."))
    elif dry_run:
        console.print(Panel("[yellow]Preview Mode: No changes made.[/yellow]"))

def main():
    parser = argparse.ArgumentParser(description="Professional CLI File Organizer")
    parser.add_argument("path", nargs="?", default=".", help="Target folder")
    parser.add_argument("--dry-run", action="store_true", help="Preview mode")
    parser.add_argument("--undo", action="store_true", help="Undo last action")
    parser.add_argument("--recursive", "-r", action="store_true", help="Organize subfolders too")

    args = parser.parse_args()
    
    # (Undo logic remains the same as previous version)
    if args.undo:
        # ... (Insert previous undo logic here)
        pass
    else:
        organize(args.path, dry_run=args.dry_run, recursive=args.recursive)

if __name__ == "__main__":
    main()