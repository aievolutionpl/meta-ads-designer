![Meta Ads Designer v6.8 — profesjonalne reklamy social media: typografia 3D, floating, wierność produktu i prezentera, obowiązkowy audyt](assets/showcase/hero-pro-showcase.jpg)

# Meta Ads Designer

### Od briefu do reklamy jak od profesjonalnego grafika — z obowiązkowym audytem.

Skill dla agentów AI, który zamienia brief w **reklamy social media o jakości topowego studia graficznego**: z precyzyjną typografią i polskimi znakami, rzeźbionymi napisami 3D, kompozycjami floating, świadomymi efektami graficznymi, wiernym odwzorowaniem produktu lub twarzy prezentera — oraz **obowiązkowym audytem każdej kreacji przed oddaniem**.

[English](README.en.md) · [Instrukcja skilla](SKILL.md) · [Szybki start](#szybki-start) · [Przykłady](examples/README.md)

![Version](https://img.shields.io/badge/version-6.8.0-222222)
![License](https://img.shields.io/badge/license-MIT-222222)
![Model independent](https://img.shields.io/badge/prompts-model_independent-222222)
[![CI](https://github.com/aievolutionpl/meta-ads-designer/actions/workflows/ci.yml/badge.svg)](https://github.com/aievolutionpl/meta-ads-designer/actions/workflows/ci.yml)

## Co robi ten skill

Pomaga agentowi myśleć i projektować jak **senior art director i grafik reklamowy**: ustala jedną główną myśl, dobiera jeden z **41 języków wizualnych**, precyzyjnie ustawia typografię (płaską lub 3D), warstwowanie głębi (floating, depth-sandwich, high-speed splash), światło studyjne i wierność referencji produktu lub prezentera — a po generacji **zawsze przeprowadza rygorystyczny audyt (R58)** i poprawia błędy przed dostarczeniem.

Działa przy tworzeniu reklam Meta/Instagram/TikTok, posterów, kreacji personal-brand, packshotów produktowych i całych kampanii. Wiedza projektowa jest niezależna od modelu obrazu.

## Zobacz, skąd bierze się efekt

Plansza powyżej prezentuje cztery różne kierunki graficzne wygenerowane i zweryfikowane dwurundowym audytem `R58` ([pełny opis i prompty](examples/10-graphic-craft-3d-and-presenter.md)):

| Reklama | Język wizualny (Atlas 2026) | Co decyduje o jakości jak od profesjonalnego grafika |
|---|---|---|
| **01 · Napój („PEŁNA MOC”)** | `37` Typografia 3D + `38` Floating studio levitation | Lewitująca puszka w 3 planach głębi, świeże limonki i krople, rzeźbione napisy 3D z fazowaniem i jednym kierunkiem światła + czyste polskie „Ł” i płaski przycisk CTA |
| **02 · Personal brand („SKALUJ REKLAMY”)** | `39` Presenter-led graphic hero | Realistyczna faktura skóry, wierna geometria twarzy (`R57`), neutralne światło na twarzy + chłodny rim light na ramionach, zero obwódki po wycięciu i wielki nagłówek schowany za sylwetką |
| **03 · Słuchawki („CZYSTY DŹWIĘK”)** | `40` Depth-sandwich product poster | Produkt wysunięty przed masywną żółtą typografię 3D, miękki cień rzucany na litery, bezpieczny odstęp dla „Ź” i „Ę” oraz jedna konkretna pigułka specyfikacji (`40 H`) |
| **04 · Serum („BLASK W 7 DNI”)** | `41` High-speed motion freeze & splash | Zamrożony rozbryzg złotego płynu podświetlony od tyłu (1/4000s), ostra butelka z matowego szkła i spokojna górna strefa pod szeryfowy nagłówek |

Ten sam skill równie pewnie prowadzi spokojniejszy kierunek editorial, bez zbędnych efektów:

![Wariant editorial: naturalne światło, spokojniejsze kolory i czytelna hierarchia](assets/meta-ads-designer-editorial.png)

*Druga plansza demonstracyjna (kierunek editorial). Skill dobiera styl do marki i briefu — od mocnej grafiki 3D i floatingu po minimalistyczny editorial.*

### Anti-slop w praktyce: przed vs po

| Wymiar | Domyślny prompt AI (przed) | Meta Ads Designer 6.8 (po) |
|---|---|---|
| **Copy i typografia** | „Najlepsza kawa w mieście! 🔥”, brak kroju, ucięte polskie znaki *(blokowane przez `prompt_lint.py`)* | Nazwany krój lub wykończenie 3D, konkretny nagłówek w cudzysłowie z polskimi znakami (`Ł`, `Ź`, `Ę`, `Ó`) + jawny zakaz `no other text` |
| **Efekty i głębia** | Losowe neonowe poświaty, iskierki, płaski naklejony packshot | Świadomy floating w 3 planach głębi, spójny kierunek światła studyjnego, uziemione cienie, high-speed splash i kontrolowany rim light (`R56`) |
| **Produkt i twarz prezentera** | Zmyślony kształt produktu, plastikowa twarz z AI | Blokada wierności 1:1 dla produktu (`R03`) oraz geometrii twarzy, porów skóry i czystej krawędzi bez halo dla prezentera (`R57`) |
| **Weryfikacja** | „Wygląda nieźle” na oko | **Obowiązkowy audyt `R58`** przed i po generacji: `prompt_lint.py` + transkrypcja tekstu, kontrola wierności 100%, test miniatury, ocena `/20` i pętla poprawek |

## Nowość w 6.8: warsztat profesjonalnego grafika i obowiązkowy audyt

- **`R56` · Warsztat graficzny: typografia 3D, floating i świadome efekty.** Osobny przewodnik [graphic-craft-3d-and-fidelity.md](references/graphic-craft-3d-and-fidelity.md) opisuje precyzyjny kerning i ochronę polskich znaków, pięć studyjnych materiałów napisów 3D (matowy blok, szczotkowany chrom, nadmuchiwany winyl, fazowane szkło akrylowe, warstwowa wycinanka), kompozycje floating w 3 planach głębi oraz wyraźną granicę między efektem studyjnym a AI-slopem.
- **`R57` · Wierność produktu i twarzy prezentera.** Twarda blokada referencji produktu (kształt, proporcje, etykieta, materiał) oraz portretu prezentera/eksperta (rysy twarzy, naturalna skóra z porami, neutralne światło kluczowe na skórze, chłodny rim light na sylwetce, zero obwódki „cutout halo”).
- **`R58` · Zawsze rób audyt.** Żadna kreacja nie wychodzi bez audytu: pre-flight promptu (`scripts/prompt_lint.py` sprawdza teraz także ogólnikowe „modern sans-serif” pod `R17`), a po generacji obowiązkowy 6-punktowy raport audytowy (transkrypcja + diakrytyki, wierność produktu/prezentera, fizyka efektów i światła, test miniatury 150px, hard faile `R56-type-break` / `R57-likeness`, ocena `/20` i automatyczna pętla poprawek poniżej 16/20).
- **Pięć nowych stylów graficznych (37–41)** w [Atlasie stylów 2026](references/style-atlas-2026.md): *Sculpted 3D type hero (37)*, *Floating studio levitation (38)*, *Presenter-led graphic hero (39)*, *Depth-sandwich product poster (40)* oraz *High-speed motion freeze & splash (41)* — łącznie **41 języków wizualnych**.
- **Nowe przykłady z pełnym audytem:** [10-graphic-craft-3d-and-presenter.md](examples/10-graphic-craft-3d-and-presenter.md) i gotowe prompty [graphic-craft-3d-and-presenter.txt](examples/prompts/graphic-craft-3d-and-presenter.txt).

### Fundamenty z wersji 6.0–6.7

- **Zawsze generacja AI od zera (`R50`) + najpierw research i pytania (`R51`).** Agent bada stronę marki, Meta Ad Library, konkurencję i opinie, zadaje 3–6 trafnych pytań naraz z domyślnymi odpowiedziami i generuje finalną reklamę razem z typografią i układem.
- **Słowa muszą sprzedawać (`R52`).** Test sprzedażowy na każdym nagłówku — konkretna korzyść i dowód zamiast pustych haseł nastrojowych.
- **Atlas 41 stylów + 15 formatów perswazji (`R45`–`R48`).** Jeden spójny język wizualny na reklamę, format wynikający wyłącznie z realnego dowodu, strefy bezpieczne Reels/Stories (14% góra, 35% dół) i eksport 4:5 (1440×1800).
- **Odporność na trendy i prawo UE (`R53`–`R55`).** Weryfikacja zużytych motywów w Ad Library, projektowanie pod remiks Advantage+ oraz zakaz udawania prawdziwych dowodów przez obrazy AI (zgodnie z art. 50 AI Act).

## Jak działa

```mermaid
flowchart LR
    A["Brief i research"] --> B["Format + styl (1 z 41)"]
    B --> C["Prompt + pre-flight lint"]
    C --> D["Generacja AI"]
    D --> E["Obowiązkowy audyt R58"]
    E -->|"< 16/20 lub fail"| C
    E -->|"≥ 16/20 · 0 faili"| F["Gotowa reklama"]
```

1. **Research i pytania (`R51`)** — agent bada markę, Ad Library i konkurencję, zadaje 3–6 pytań i spisuje notatkę decyzyjną.
2. **Format i styl (`R45`, `R46`)** — dobiera szkielet perswazji, na który pozwala dowód, oraz jeden z 41 języków wizualnych (w tym 3D, floating, prezenter, editorial, craft).
3. **Warsztat i wierność (`R56`, `R57`)** — precyzuje typografię z polskimi znakami, głębię 3D/floating, wspólne światło studyjne i twardą blokadę referencji produktu lub twarzy prezentera.
4. **Prompt + pre-flight (`R50`)** — zapisuje spójny prompt z dokładnymi cytatami i odpala `scripts/prompt_lint.py`.
5. **Obowiązkowy audyt i pętla poprawek (`R58`)** — po generacji agent zawsze transkrybuje tekst, sprawdza wierność w 100%, ocenia efekty, test miniatury i punktuje `/20`. Przy błędzie zmienia jedną decyzję i generuje ponownie aż do pełnego PASS.

Jeśli prosisz tylko o prompt, praca kończy się audytem pre-flight promptu. Agent nigdy nie ocenia obrazu, którego nie widział.

## Szybki start

### W zwykłym czacie

Wklej [core.md](core.md) jako instrukcję lub dodaj go jako materiał do rozmowy. Potem podaj krótki brief:

> Zaprojektuj reklamę 4:5 na Instagram dla mojego napoju rzemieślniczego. Załączam zdjęcie puszki (zachowaj 1:1). Styl: floating + rzeźbiona typografia 3D. Nagłówek: „PEŁNA MOC”, przycisk: „ZAMÓW TERAZ”. Zadbaj o polskie „Ł”, spójne światło studyjne i przeprowadź pełny audyt R58 przed oddaniem.

### Jako skill dla agenta

Sklonuj repozytorium i umieść cały katalog w katalogu skilli swojego agenta:

```bash
git clone https://github.com/aievolutionpl/meta-ads-designer.git
```

Instrukcją wejściową jest [SKILL.md](SKILL.md). Szczegóły dla poszczególnych hostów znajdziesz w [INSTALL.md](INSTALL.md).

## Co pomaga wyeliminować AI-slop

- **Jedna dominanta i czytelna głębia.** Produkt, prezenter albo rzeźbiony nagłówek 3D prowadzi wzrok w sekundę.
- **Typografia bez zgadywania.** Konkretny krój, ciężar, odstępy, materiał 3D i ochrona polskich diakrytyków (`ą ć ę ł ń ó ś ź ż`).
- **Wierność produktu i twarzy (`R03`, `R57`).** Referencje to dokument techniczny — zero zniekształconych etykiet i zero plastikowych twarzy AI.
- **Świadome efekty zamiast filtrów (`R56`).** Jeden kierunek światła, realne cienie i 3 plany głębi zamiast losowych neonów i iskierek.
- **Zawsze audyt (`R58`).** Transkrypcja co do znaku, kontrola w 100% i test miniatury przed oddaniem każdej kreacji.

## Materiały w repozytorium

| Materiał | Do czego służy |
|---|---|
| [SKILL.md](SKILL.md) | Instrukcja agenta i dobór materiałów |
| [core.md](core.md) | Samodzielna instrukcja do wklejenia w czacie |
| [Graphic craft, 3D & fidelity](references/graphic-craft-3d-and-fidelity.md) | Typografia, napisy 3D, floating, efekty studyjne, wierność produktu i twarzy prezentera |
| [Art direction](references/art-direction.md) | Od celu marketingowego do kompozycji i typografii |
| [Prompt craft](references/prompt-craft.md) | Pisanie i pre-flight audit promptów |
| [Research i pytania](references/discovery-and-research.md) | Research, pytania przed generacją, notatka decyzyjna, obowiązkowy audyt wyników |
| [Atlas stylów 2026](references/style-atlas-2026.md) | 41 języków wizualnych (w tym 37–41: 3D, floating, prezenter, depth-sandwich, splash) |
| [Formaty statyczne](references/static-ad-formats.md) | Szkielety perswazji, dowód, lejek i dopasowanie do branży |
| [Visual Advertising Engine](visual-advertising-engine.md) | Kanoniczne reguły R01–R58 |
| [QA gate](references/qa-gate.md) | Linter promptów (`scripts/prompt_lint.py`), 3 warstwy QA i karta audytu `R58` |
| [Przykłady 3D, floating & prezenter](examples/10-graphic-craft-3d-and-presenter.md) | Cztery profesjonalne briefy, gotowe prompty i realny dwurundowy audyt `R58` |
| [Layout system](references/layout-system.md) | Punkty wyjścia dla siatki, marginesów i skali tekstu |
| [Diagnostyka kreacji](references/creative-diagnostics.md) | Z eksportu Ads Managera do kolejnego briefu (`scripts/creative_diagnostics.py`) |
| [Platformy](references/platform-compliance.md) | Strefy bezpieczne, limity tekstu, remiks Advantage+, etykiety AI, AI Act |
| [Pozostałe przykłady](examples/README.md) | Briefy, prompty i omówienie decyzji |

## Weryfikacja i rozwój

```bash
pip install -r requirements.txt
python scripts/check_docs.py
python scripts/test_qa.py
python scripts/test_diagnostics.py
python scripts/test_prompt_lint.py
python scripts/prompt_lint.py examples/prompts/*.txt
```

Kontrole dokumentacji sprawdzają linki (w tym grafiki), odwołania do reguł, wersje (`SKILL.md`, `plugin.json`, `README`, `CHANGELOG`) i strukturę frontmatter. Skrypt QA bada wybrane cechy techniczne obrazu; pełny audyt kompozycji, pisowni i wierności wymaga kroku wizyjnego `R58`.

Zasady współpracy: [CONTRIBUTING.md](CONTRIBUTING.md). Historia zmian: [CHANGELOG.md](CHANGELOG.md).

---

Created by **AI Evolution Labs** · [MIT License](LICENSE) · [aievolutionlabs.io](https://aievolutionlabs.io/)
