"""config.py — Kullanıcı ayarlarını yönetir."""

import json
import os

CONFIG_PATH = os.path.expanduser("~/.commitflow.json")

DEFAULTS = {
    "language": "tr",       # tr veya en
    "style": "conventional", # conventional veya simple
    "emoji": False,          # mesajlarda emoji kullan
}

EMOJIS = {
    "feat": "✨", "fix": "🐛", "docs": "📚", "test": "✅",
    "refactor": "♻️", "remove": "🗑️", "chore": "🔧",
}


def load_config():
    """Ayarları diskten okur, eksikleri varsayılanlarla doldurur."""
    config = DEFAULTS.copy()
    if os.path.exists(CONFIG_PATH):
        try:
            with open(CONFIG_PATH, "r", encoding="utf-8") as f:
                saved = json.load(f)
            config.update(saved)
        except (json.JSONDecodeError, OSError):
            pass
    return config


def save_config(updates):
    """Yeni ayarları kaydeder."""
    config = load_config()
    config.update(updates)
    with open(CONFIG_PATH, "w", encoding="utf-8") as f:
        json.dump(config, f, indent=2, ensure_ascii=False)
    return config
