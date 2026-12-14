"""analyzer.py — Git değişikliklerini analiz eden modül."""

import subprocess


def run_git(args):
    """Git komutunu çalıştırır ve çıktısını döndürür."""
    try:
        result = subprocess.run(
            ["git"] + args,
            capture_output=True,
            text=True,
        )
        if result.returncode != 0:
            return None
        return result.stdout
    except FileNotFoundError:
        return None


def is_git_repo():
    """Bulunulan klasör bir git reposu mu?"""
    return run_git(["rev-parse", "--is-inside-work-tree"]) is not None


def get_changed_files(staged=True):
    """Değişen dosyaların listesini döndürür."""
    if staged:
        output = run_git(["diff", "--cached", "--name-status"])
    else:
        output = run_git(["diff", "--name-status"])

    if output is None:
        return []

    files = []
    for line in output.strip().splitlines():
        parts = line.split("\t")
        if len(parts) >= 2:
            status, path = parts[0], parts[-1]
            files.append({"status": status, "path": path})
    return files


def get_staged_diff():
    """Staged (hazırlanmış) değişikliklerin diff çıktısını döndürür."""
    return run_git(["diff", "--cached"]) or ""


def has_staged_changes():
    """Staged değişiklik var mı?"""
    return len(get_changed_files(staged=True)) > 0


def get_repo_name():
    """Repo adını döndürür."""
    output = run_git(["rev-parse", "--show-toplevel"])
    if output:
        return output.strip().split("/")[-1]
    return "unknown-repo"


def get_recent_commits(count=5):
    """Son commit mesajlarını döndürür (stil uyumu için)."""
    output = run_git(["log", f"-{count}", "--pretty=%s"])
    if output:
        return [line for line in output.strip().splitlines() if line]
    return []
