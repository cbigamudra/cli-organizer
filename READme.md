# 📂 Smart CLI Organizer

A powerful, safety-first terminal utility to declutter your folders instantly.

## ✨ Features
- **Dry Run:** Preview moves before they happen.
- **Undo:** Made a mistake? Use `--undo` to snap everything back.
- **Customizable:** Edit `config.yaml` to define your own folder rules.
- **Recursive:** Use `-r` to clean up nested subdirectories.
- **Beautiful UI:** Uses `Rich` for tables and progress bars.

## 🚀 Quick Start
1. **Clone & Install:**
   ```bash
   git clone [https://github.com/cbigamudra/cli-organizer.git](https://github.com/cbigamudra/cli-organizer.git)
   cd cli-organizer
   pip install -r requirements.txt

   # 📂 Smart CLI Organizer

A robust terminal utility to declutter folders using SHA-256 content hashing and automated categorization.

## ✨ Key Features
- **SHA-256 Duplicate Detection:** Identifies and skips duplicate files even if they have different names.
- **Undo System:** Keeps a local history log to revert the last organization session.
- **Dry Run Mode:** Preview exactly what will happen before a single file is moved.
- **Customizable:** Change rules via `config.yaml`.
- **Beautiful UI:** Powered by `Rich` for tables and progress bars.

## 🚀 Setup
1. Clone the repo.
2. Create a virtual environment: `python3 -m venv venv && source venv/bin/activate`
3. Install dependencies: `pip install -r requirements.txt`

## 🛠 Usage
```bash
python3 organizer.py ~/path/to/folder --dry-run