"""CommitFlow — Akıllı Git Commit Asistanı

Kullanım:
    python -m commitflow suggest            # Commit mesajı öner
    python -m commitflow suggest -l en      # İngilizce öner
    python -m commitflow summary            # Değişiklik özeti
    python -m commitflow config -l en       # Varsayılan dili İngilizce yap
"""

import argparse
import subprocess
import sys

from .analyzer import is_git_repo, has_staged_changes, get_changed_files, get_repo_name, run_git
from .message_gen import generate_suggestions
from .config import load_config, save_config, EMOJIS


def cmd_suggest(args):
    """Önerilen commit mesajlarını gösterir."""
    if not is_git_repo():
        print("❌ Hata: Burası bir git reposu değil!")
        sys.exit(1)

    if not has_staged_changes():
        print("⚠️  Staged (git add ile hazırlanmış) değişiklik yok.")
        print("    Önce 'git add <dosya>' komutuyla değişiklikleri hazırlayın.")
        sys.exit(0)

    language = args.lang or load_config()["language"]
    suggestions = generate_suggestions(language=language, count=3)

    cfg = load_config()
    if cfg["emoji"]:
        suggestions = [
            EMOJIS.get(s.split(":")[0].split("(")[0], "") + " " + s
            for s in suggestions
        ]

    print(f"\n📦 Repo: {get_repo_name()}")
    print(f"📝 Değişen dosya sayısı: {len(get_changed_files())}\n")
    print("Önerilen commit mesajları:")
    for i, msg in enumerate(suggestions, 1):
        print(f"  {i}) {msg}")

    # Kullanıcı birini seçip commit edebilir
    choice = input("\nBir mesajı seçip commit etmek için numara girin (Enter = sadece göster): ").strip()
    if choice in ("1", "2", "3"):
        selected = suggestions[int(choice) - 1]
        if run_git(["commit", "-m", selected]) is not None:
            print(f"\n✅ Commit başarılı: {selected}")
        else:
            print("\n❌ Commit başarısız oldu.")
    return


def cmd_summary(args):
    """Değişikliklerin özetini gösterir."""
    if not is_git_repo():
        print("❌ Hata: Burası bir git reposu değil!")
        sys.exit(1)

    files = get_changed_files()
    if not files:
        print("ℹ️  Değişiklik yok.")
        return

    added = sum(1 for f in files if f["status"].startswith("A"))
    modified = sum(1 for f in files if f["status"].startswith("M"))
    deleted = sum(1 for f in files if f["status"].startswith("D"))

    print(f"\n📊 '{get_repo_name()}' projesindeki değişiklikler:")
    print(f"   ➕ Eklenen:   {added}")
    print(f"   ✏️  Değiştirilen: {modified}")
    print(f"   🗑️  Silinen:    {deleted}")
    print("\n   Dosyalar:")
    for f in files:
        icon = {"A": "➕", "M": "✏️", "D": "🗑️"}.get(f["status"][0], "•")
        print(f"   {icon} {f['path']}")


def cmd_config(args):
    """Ayarları görüntüler veya değiştirir."""
    updates = {}
    if args.lang:
        updates["language"] = args.lang
        print(f"🌐 Dil ayarlandı: {args.lang}")
    if args.emoji is not None:
        updates["emoji"] = args.emoji
        print(f"😀 Emoji: {'açık' if args.emoji else 'kapalı'}")

    if updates:
        cfg = save_config(updates)
    else:
        cfg = load_config()
        print("\n⚙️  Mevcut ayarlar:")
        for key, value in cfg.items():
            print(f"   {key}: {value}")


def main():
    parser = argparse.ArgumentParser(
        prog="commitflow",
        description="CommitFlow — Akıllı Git Commit Asistanı",
    )
    subparsers = parser.add_subparsers(dest="command")

    # suggest komutu
    p_suggest = subparsers.add_parser("suggest", help="Commit mesajı öner")
    p_suggest.add_argument("-l", "--lang", choices=["tr", "en"], help="Mesaj dili")

    # summary komutu
    subparsers.add_parser("summary", help="Değişiklik özetini göster")

    # config komutu
    p_config = subparsers.add_parser("config", help="Ayarları yönet")
    p_config.add_argument("-l", "--lang", choices=["tr", "en"], help="Varsayılan dil")
    p_config.add_argument("--emoji", action="store_true", help="Emojileri aç")
    p_config.add_argument("--no-emoji", action="store_false", dest="emoji", help="Emojileri kapat")

    args = parser.parse_args()

    if args.command == "suggest":
        cmd_suggest(args)
    elif args.command == "summary":
        cmd_summary(args)
    elif args.command == "config":
        cmd_config(args)
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
