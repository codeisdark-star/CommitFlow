"""message_gen.py — Değişikliklere göre akıllı commit mesajı üretir."""

from .analyzer import get_changed_files, get_staged_diff, get_repo_name

# Dosya yoluna göre kategori tahmini
PATH_KEYWORDS = {
    "test": ("test", "tests", "spec", "conftest"),
    "docs": ("docs", "doc", "readme", "md", "documentation"),
    "ci": (".github", "ci", "workflow", "dockerfile", "docker"),
    "auth": ("auth", "login", "user", "session", "token"),
    "config": ("config", "settings", "env", "setup", "requirements", "toml"),
    "ui": ("ui", "gui", "template", "html", "css", "frontend"),
    "api": ("api", "route", "endpoint", "controller", "view"),
}

# Diff içeriğine göre tip tahmini
FIX_KEYWORDS = ("fix", "bug", "error", "hata", "düzelt", "exception", "crash")
FEAT_KEYWORDS = ("add", "new", "ekle", "feature", "implement", "support")


def detect_scope(paths):
    """Dosya yollarına bakarak commit'in kapsamını (scope) bulur."""
    scopes = set()
    for path in paths:
        lower = path.lower()
        for scope, keywords in PATH_KEYWORDS.items():
            if any(kw in lower for kw in keywords):
                scopes.add(scope)
    if len(scopes) == 1:
        return scopes.pop()
    return None  # net bir kapsam yoksa None döner


def detect_type(files, diff):
    """Değişiklik tipini (feat/fix/docs/test...) belirler."""
    statuses = [f["status"] for f in files]
    paths = [f["path"] for f in files]
    diff_lower = diff.lower()

    # Tümü silinmiş dosyalar
    if statuses and all(s.startswith("D") for s in statuses):
        return "remove"

    # Dokümantasyon dosyaları
    if paths and all(
        p.lower().endswith((".md", ".rst", ".txt")) or "doc" in p.lower()
        for p in paths
    ):
        return "docs"

    # Test dosyaları
    if paths and any("test" in p.lower() or "spec" in p.lower() for p in paths):
        return "test"

    # Diff içeriğinde hata düzeltme kelimeleri
    if any(kw in diff_lower for kw in FIX_KEYWORDS):
        return "fix"

    # Yeni dosya eklenmişse
    if any(s.startswith("A") for s in statuses):
        return "feat"

    # İçerikte yeni özellik kelimeleri
    if any(kw in diff_lower for kw in FEAT_KEYWORDS):
        return "feat"

    # Hiçbiri değilse refactor
    return "refactor"


def build_message(change_type, scope, paths, language="tr"):
    """Conventional Commits formatında mesaj oluşturur."""
    prefix = change_type
    if scope:
        prefix = f"{change_type}({scope})"

    if language == "tr":
        templates = {
            "feat": "yeni özellik eklendi",
            "fix": "hata düzeltildi",
            "docs": "dokümantasyon güncellendi",
            "test": "testler eklendi/güncellendi",
            "refactor": "kod iyileştirildi",
            "remove": "kullanılmayan kod kaldırıldı",
            "chore": "küçük düzenlemeler yapıldı",
        }
    else:
        templates = {
            "feat": "add new feature",
            "fix": "fix a bug",
            "docs": "update documentation",
            "test": "add or update tests",
            "refactor": "improve code structure",
            "remove": "remove unused code",
            "chore": "minor cleanup",
        }

    summary = templates.get(change_type, templates["chore"])
    main_file = paths[0] if paths else ""
    detail = f" ({len(paths)} dosya)" if len(paths) > 1 else (f" — {main_file}" if main_file else "")

    return f"{prefix}: {summary}{detail}"


def generate_suggestions(language="tr", count=3):
    """Birden fazla mesaj önerisi döndürür."""
    files = get_changed_files(staged=True)
    diff = get_staged_diff()
    paths = [f["path"] for f in files]
    scope = detect_scope(paths)
    change_type = detect_type(files, diff)

    suggestions = []
    seen = set()

    # 1. Öneri: ana tahmin
    msg = build_message(change_type, scope, paths, language)
    suggestions.append(msg)
    seen.add(msg)

    # 2. Öneri: farklı tip
    alt_types = ["feat", "fix", "refactor"] if change_type not in ("feat", "fix") else ["refactor", "chore"]
    for t in alt_types:
        msg = build_message(t, scope, paths, language)
        if msg not in seen:
            suggestions.append(msg)
            seen.add(msg)
        if len(suggestions) >= count:
            break

    return suggestions[:count]
