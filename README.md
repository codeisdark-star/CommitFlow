# CommitFlow 🚀

Akıllı Git Commit Asistanı — değişikliklerinizi analiz eder ve size **Conventional Commits** formatında hazır commit mesajları önerir.

[English](#english) | Türkçe

## Özellikler

- 🧠 **Akıllı analiz**: Staged değişikliklerinizi okur, dosya yollarına ve diff içeriğine göre `feat`, `fix`, `docs`, `test`, `refactor` gibi doğru tipi tahmin eder.
- 🌍 **Çift dil desteği**: Türkçe ve İngilizce commit mesajları.
- 📦 **Değişiklik özeti**: Hangi dosyaların değiştiğini renkli bir özetle gösterir.
- 😀 **İsteğe bağlı emoji** desteği.
- ⚙️ **Kalıcı ayarlar**: Dili ve stili bir kez ayarlayın, hep kullanın.

## Kurulum

```bash
git clone https://github.com/CodeIsDark/commitflow.git
cd commitflow
```

Kısayol eklemek isterseniz (opsiyonel):

```bash
# Linux/Mac — ~/.bashrc veya ~/.zshrc içine:
alias commitflow="python3 /path/to/commitflow -m commitflow"
```

## Kullanım

Herhangi bir git reposunun içinde:

```bash
# 1. Değişiklikleri hazırla
git add .

# 2. Commit mesajı öner
python3 -m commitflow suggest

# İngilizce öner
python3 -m commitflow suggest -l en

# Sadece değişiklik özeti
python3 -m commitflow summary

# Ayarları yönet
python3 -m commitflow config -l en        # varsayılan dili İngilizce yap
python3 -m commitflow config --emoji      # emojileri aç
python3 -m commitflow config            # mevcut ayarları göster
```

Örnek çıktı:

```
📦 Repo: benim-projem
📝 Değişen dosya sayısı: 3

Önerilen commit mesajları:
  1) fix(auth): hata düzeltildi (auth/login.py)
  2) refactor(auth): kod iyileştirildi (3 dosya)
  3) feat(auth): yeni özellik eklendi (3 dosya)

Bir mesajı seçip commit etmek için numara girin (Enter = sadece göster): 1

✅ Commit başarılı: fix(auth): hata düzeltildi (auth/login.py)
```

## Proje Yapısı

```
commitflow/
├── commitflow/
│   ├── __init__.py
│   ├── __main__.py      # python -m commitflow çalıştırıcı
│   ├── main.py          # Komut satırı arayüzü (CLI)
│   ├── analyzer.py      # Git komutlarını çalıştırır, değişiklikleri okur
│   ├── message_gen.py   # Akıllı commit mesajı üretimi
│   └── config.py        # Kullanıcı ayarları (~/.commitflow.json)
├── LICENSE              # MIT
└── README.md
```

## Yol Haritası (Roadmap)

- [ ] AI entegrasyonu (Ollama / OpenAI ile daha akıllı mesajlar)
- [ ] `commitflow hook` — prepare-commit-msg git hook'u
- [ ] VS Code eklentisi
- [ ] Pip ile kurulum: `pip install commitflow`

## Katkıda Bulunma

Katkılarınızı bekliyoruz! Issue açın veya pull request gönderin.

## Lisans

MIT — detaylar için [LICENSE](LICENSE) dosyasına bakın.

---

# English

Smart Git Commit Assistant — analyzes your staged changes and suggests ready-made commit messages in **Conventional Commits** format.

## Features

- 🧠 Smart analysis: reads your staged changes and predicts the right type (`feat`, `fix`, `docs`, `test`, `refactor`) based on file paths and diff content.
- 🌍 Bilingual: Turkish and English messages.
- 📦 Change summary, 😀 optional emojis, ⚙️ persistent settings.

## Usage

```bash
git add .
python3 -m commitflow suggest
python3 -m commitflow suggest -l en
python3 -m commitflow summary
```

MIT License.
