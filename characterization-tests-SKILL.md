---
name: characterization-tests
description: Write characterization tests for unknown/legacy code using approval tests. Creates a safety net for refactoring by capturing current behavior with readable, combinatorial tests. Use when preparing code for refactoring, working with legacy code, or when the user wants to understand existing behavior through tests.
---

# Characterization Tests mit Approval Tests

## Ziel

Unbekannten Code durch Tests absichern, ohne ihn vorher im Detail verstehen zu müssen. Die Tests dokumentieren das aktuelle Verhalten und schaffen eine Basis für sicheres Refactoring.

## Workflow

1. **Einstiegspunkt finden**: `main()` Funktion oder ähnliches als Startpunkt
2. **Erster Approval Test**: Einen einfachen Test schreiben, der die Funktion aufruft und das Ergebnis verifiziert
3. **Variablen identifizieren**: Welche Inputs beeinflussen das Verhalten?
4. **Kombinatorische Tests**: Mit `verify_all_combinations_with_labeled_input` alle Kombinationen testen
5. **Coverage prüfen**: Werte hinzufügen bis alle Branches abgedeckt sind
6. **Approved-Datei committen**: Die `.approved.txt` Datei ist die Dokumentation des Verhaltens

## Approval Tests (Python)

```bash
pip install approvaltests pytest-cov
```

### Einfacher Approval Test

```python
from approvaltests import verify

def test_function():
    result = function_under_test(some_input)
    verify(result)
```

### Kombinatorischer Approval Test

```python
from approvaltests import verify_all_combinations_with_labeled_input

def do_function(param1, param2, param3):
    """Helper die die zu testende Funktion aufruft."""
    # Inputs aufbauen
    # Funktion aufrufen
    # Ergebnis als String zurückgeben
    return str(result)

def test_all_combinations():
    verify_all_combinations_with_labeled_input(
        do_function,
        param1=["value1", "value2"],
        param2=[True, False],
        param3=[100, 500, 1000],
    )
```

## Lesbarkeit

Die Approved-Datei muss für Menschen lesbar sein:

**Gut:**
```
param1=value1, param2=True, param3=100 => success
param1=value1, param2=False, param3=100 => rejected
```

**Schlecht:**
```
args: ('value1', True, 100, <SomeEnum.VALUE: 'x'>) => success
```

Tipps:
- Verwende `verify_all_combinations_with_labeled_input` (nicht `verify_all_combinations`)
- Sprechende Parameternamen wählen
- Strings statt Enum-Objekte in den Listen wenn möglich
- Komplexe Objekte im Helper zu lesbaren Strings konvertieren

## Coverage prüfen

```bash
pytest --cov=module --cov-branch --cov-report=term-missing
```

Iterativ Werte zu den Listen hinzufügen bis:
- 100% Branch Coverage erreicht ist
- Oder bewusst entschieden wird, bestimmte Pfade auszulassen (z.B. Exception-Handler, `main()`).
Interessant ist was für eine Testabdeckung der Nutzer hat, wenn ein Parameter weniger benutzt wird. Denn das könnte sein, dass das dann immer noch gut genug ist. 

## Compare
Stelle sicher, dass bei der Ausführung der Tests durch Approval Test kein Compare Programm aufgeht.

## Ergebnis

Nach Abschluss hast du:
- Tests die das aktuelle Verhalten dokumentieren
- Eine `.approved.txt` Datei als lesbare Referenz
- Eine sichere Basis für Refactoring – jede Verhaltensänderung wird sofort sichtbar
