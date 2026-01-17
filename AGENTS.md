# Arjan Projekt – AI-generierte Characterization Tests

## Ziel

Zeigen, dass eine AI (Claude) Characterization Tests für Legacy Code schreiben kann, die **100% Branch Coverage** erreichen.

## Kontext

- **Arjans Video:** Mensch schreibt Characterization Tests (unvollständige Coverage, viel manuelle Arbeit)
- **Dieses Experiment:** AI schreibt die Tests automatisch

## Der Code

`1_starting_point.py` enthält Legacy Code mit verschachtelter Logik. Die Struktur ist unbekannt und muss durch Tests erschlossen werden.

## Aufgabe für die AI

1. Analysiere `1_starting_point.py`
2. Schreibe Characterization Tests mit **Approval Tests** (`approvaltests` Library)
3. Verwende kombinatorische Tests um Coverage zu erreichen
4. Erreiche 100% Branch Coverage
5. Verifiziere mit `pytest --cov=order_approval --cov-branch --cov-report=term-missing`

## Technischer Rahmen

- **Approval Tests**: `approvaltests` Python Library
- Kombinatorische Tests mit `verify_all_combinations_with_labeled_input(func, param1=[...], param2=[...], ...)`
- Approved-Dateien müssen für Menschen lesbar sein

## Projektstruktur

```
arjan/
├── venv/                    ← Python Environment (source venv/bin/activate)
├── 1_starting_point.py        ← Der Legacy Code
├── test_1_starting_point.py   ← Characterization Tests (AI-generiert)
└── AGENTS.md                ← Diese Datei
```

sd
```bash
# Environment aktivieren
source venv/bin/activate

# Tests ausführen mit Coverage
pytest --cov=order_approval --cov-branch --cov-report=term-missing

# Nur Tests ausführen
pytest -v
```

## Erfolgskriterium

Coverage-Report zeigt:
- 100% Statement Coverage
- 100% Branch Coverage
- Keine "Missing" Zeilen
