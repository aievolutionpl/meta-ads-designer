![Meta Ads Designer v6.8 — profesjonalne reklamy social media: typografia 3D, floating, wierność produktu i prezentera, obowiązkowy audyt](../assets/showcase/hero-pro-showcase.jpg)

# Meta Ads Designer (Wersja polska)

### Od briefu do reklamy jak od profesjonalnego grafika — z obowiązkowym audytem.

Skill dla agentów AI, który zamienia brief w **reklamy social media o jakości topowego studia graficznego**: z precyzyjną typografią i polskimi znakami, rzeźbionymi napisami 3D, kompozycjami floating, świadomymi efektami graficznymi, wiernym odwzorowaniem produktu lub twarzy prezentera — oraz **obowiązkowym audytem każdej kreacji przed oddaniem**.

[English (Main README)](../README.md) · [Instrukcja skilla](../SKILL.md) · [Szybki start](#szybki-start) · [Przykłady](../examples/README.md)

![Version](https://img.shields.io/badge/version-6.8.0-222222)
![License](https://img.shields.io/badge/license-MIT-222222)
![Model independent](https://img.shields.io/badge/prompts-model_independent-222222)
[![CI](https://github.com/aievolutionpl/meta-ads-designer/actions/workflows/ci.yml/badge.svg)](https://github.com/aievolutionpl/meta-ads-designer/actions/workflows/ci.yml)

## Co robi ten skill

Pomaga agentowi myśleć i projektować jak **senior art director i grafik reklamowy**: ustala jedną główną myśl, dobiera jeden z **41 języków wizualnych**, precyzyjnie ustawia typografię (płaską lub 3D), warstwowanie głębi (floating, depth-sandwich, high-speed splash), światło studyjne i wierność referencji produktu lub prezentera — a po generacji **zawsze przeprowadza rygorystyczny audyt (`R58`)** i poprawia błędy przed dostarczeniem.

Działa przy tworzeniu reklam Meta/Instagram/TikTok, posterów, kreacji personal-brand, packshotów produktowych i całych kampanii. Wiedza projektowa jest niezależna od modelu obrazu.

## Zobacz, skąd bierze się efekt

Plansza powyżej prezentuje cztery różne kierunki graficzne wygenerowane i zweryfikowane dwurundowym audytem `R58` ([pełny opis i prompty](../examples/10-graphic-craft-3d-and-presenter.md)):

| Reklama | Język wizualny (Atlas 2026) | Co decyduje o jakości jak od profesjonalnego grafika |
|---|---|---|
| **01 · Napój („PEŁNA MOC”)** | `37` Typografia 3D + `38` Floating studio levitation | Lewitująca puszka w 3 planach głębi, świeże limonki i krople, rzeźbione napisy 3D z fazowaniem i jednym kierunkiem światła + czyste polskie „Ł” i płaski przycisk CTA |
| **02 · Personal brand („SKALUJ REKLAMY”)** | `39` Presenter-led graphic hero | Realistyczna faktura skóry, wierna geometria twarzy (`R57`), neutralne światło na twarzy + chłodny rim light na ramionach, zero obwódki po wycięciu i wielki nagłówek schowany za sylwetką |
| **03 · Słuchawki („CZYSTY DŹWIĘK”)** | `40` Depth-sandwich product poster | Produkt wysunięty przed masywną żółtą typografię 3D, miękki cień rzucany na litery, bezpieczny odstęp dla „Ź” i „Ę” oraz jedna konkretna pigułka specyfikacji (`40 H`) |
| **04 · Serum („BLASK W 7 DNI”)** | `41` High-speed motion freeze & splash | Zamrożony rozbryzg złotego płynu podświetlony od tyłu (1/4000s), ostra butelka z matowego szkła i spokojna górna strefa pod szeryfowy nagłówek |

Ten sam skill równie pewnie prowadzi spokojniejszy kierunek editorial, bez zbędnych efektów:

![Wariant editorial: naturalne światło, spokojniejsze kolory i czytelna hierarchia](../assets/meta-ads-designer-editorial.png)

## Nowość w 6.8: warsztat profesjonalnego grafika i obowiązkowy audyt

- **`R56` · Warsztat graficzny: typografia 3D, floating i świadome efekty.** Przewodnik [graphic-craft-3d-and-fidelity.md](../references/graphic-craft-3d-and-fidelity.md) opisuje precyzyjny kerning i ochronę polskich znaków, pięć studyjnych materiałów napisów 3D, kompozycje floating w 3 planach głębi oraz granicę między efektem studyjnym a AI-slopem.
- **`R57` · Wierność produktu i twarzy prezentera.** Twarda blokada referencji produktu (kształt, proporcje, etykieta, materiał) oraz portretu prezentera/eksperta (rysy twarzy, naturalna skóra z porami, neutralne światło kluczowe na skórze, chłodny rim light na sylwetce, zero obwódki „cutout halo”).
- **`R58` · Zawsze rób audyt.** Żadna kreacja nie wychodzi bez audytu: pre-flight promptu (`scripts/prompt_lint.py` sprawdza także ogólnikowe „modern sans-serif” pod `R17`), a po generacji obowiązkowy 6-punktowy raport audytowy ([qa-gate.md](../references/qa-gate.md) §7) z pętlą poprawek poniżej 16/20.
- **Pięć nowych stylów graficznych (37–41)** w [Atlasie stylów 2026](../references/style-atlas-2026.md) — łącznie **41 języków wizualnych**.

## Szybki start

### W zwykłym czacie

Wklej [core.md](../core.md) jako instrukcję lub dodaj go jako materiał do rozmowy. Potem podaj krótki brief:

> Zaprojektuj reklamę 4:5 na Instagram dla mojego napoju rzemieślniczego. Załączam zdjęcie puszki (zachowaj 1:1). Styl: floating + rzeźbiona typografia 3D. Nagłówek: „PEŁNA MOC”, przycisk: „ZAMÓW TERAZ”. Zadbaj o polskie „Ł”, spójne światło studyjne i przeprowadź pełny audyt R58 przed oddaniem.

### Jako skill dla agenta

```bash
git clone https://github.com/aievolutionpl/meta-ads-designer.git
```

Instrukcją wejściową jest [SKILL.md](../SKILL.md). Szczegóły instalacji: [INSTALL.md](../INSTALL.md).

## Materiały w repozytorium

| Materiał | Do czego służy |
|---|---|
| [SKILL.md](../SKILL.md) | Instrukcja agenta i dobór materiałów |
| [core.md](../core.md) | Samodzielna instrukcja do wklejenia w czacie |
| [Graphic craft, 3D & fidelity](../references/graphic-craft-3d-and-fidelity.md) | Typografia, napisy 3D, floating, efekty studyjne, wierność produktu i twarzy prezentera |
| [Visual Advertising Engine](../visual-advertising-engine.md) | Kanoniczne reguły R01–R58 |
| [Atlas stylów 2026](../references/style-atlas-2026.md) | 41 języków wizualnych (w tym 37–41: 3D, floating, prezenter, depth-sandwich, splash) |
| [QA gate](../references/qa-gate.md) | Linter promptów, 3 warstwy QA i karta audytu `R58` |
| [Przykłady 3D, floating & prezenter](../examples/10-graphic-craft-3d-and-presenter.md) | Cztery profesjonalne briefy, gotowe prompty i realny dwurundowy audyt `R58` |
| [Pozostałe przykłady](../examples/README.md) | Briefy, prompty i omówienie decyzji |

---

Created by **AI Evolution Labs** · [MIT License](../LICENSE) · [aievolutionlabs.io](https://aievolutionlabs.io/)
