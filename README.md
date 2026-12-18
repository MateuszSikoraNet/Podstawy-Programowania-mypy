# Podstawy Programowania - statyczne sprawdzanie typów z mypy

Ćwiczenia dotyczące adnotacji typów i sprawdzania ich narzędziem [mypy](https://mypy.readthedocs.io/)
z przedmiotu Podstawy Programowania.

## Jak utworzyć własne repozytorium z tego szablonu

Zanim rozpoczniesz rozwiązywanie zadań, musisz utworzyć własną kopię tego projektu na swoim koncie GitHub. Projekt ten jest przygotowany jako **szablon (template)**. Aby to zrobić, postępuj zgodnie z poniższymi krokami:

1. Upewnij się, że jesteś zalogowany na swoje konto GitHub.
2. Na stronie głównej tego repozytorium (nad listą plików, po prawej stronie) znajdź i kliknij zielony przycisk **"Use this template"**.
3. Z rozwijanego menu wybierz opcję **"Create a new repository"**.
4. W formularzu tworzenia nowego repozytorium:
   * **Owner:** Wybierz swoje konto studenta.
   * **Repository name:** Nazwij swoje repozytorium zgodnie z następującym szablonem `grupa-nralbumu-Nazwisko-Imie-mypy` (np. `INF-1-12-26-27Z-12345-Sikora-Mateusz-mypy`).
   * **Privacy:** Wybierz **Public** (publiczne).
5. Kliknij przycisk **"Create repository from template"** na dole strony.
6. GitHub wygeneruje dla Ciebie nowe repozytorium, zawierające wszystkie pliki z tego szablonu, ale z czystą historią commitów.
7. Otwórz terminal, sklonuj swoje **nowo utworzone** repozytorium na dysk (`git clone <link-do-twojego-repo>`) i przejdź do instrukcji poniżej.

## Jaki jest cel

W pliku `src/gradebook.py` jest gotowa klasa `Gradebook` - dziennik ocen jednego studenta. Potrafi dodać ocenę
z przedmiotu, policzyć średnią, sprawdzić zaliczenie, wskazać najlepszy przedmiot i wypisać raport.
**Kod działa poprawnie** - wszystkie testy przechodzą. Ma jednak problem z **adnotacjami typów**: części brakuje,
a część **kłamie** (np. metoda zapowiada, że zwraca `float`, a czasem zwraca `None`).

Twoim zadaniem jest **poprawić kod w `src/gradebook.py` tak, aby `mypy --strict` nie zgłaszał żadnego błędu**,
a testy dalej przechodziły.

Zadanie jest zaliczone, gdy:

* `mypy --strict` nie zgłasza **żadnego** błędu - ani w `src`, ani w `tests`,
* wszystkie testy przechodzą,
* w `src` nie ma komentarzy `# type: ignore` (wyciszają błędy zamiast je naprawiać).

Testy są tu Twoją siatką bezpieczeństwa: jeśli po zmianie któryś test się wywali, to znaczy, że zmieniłeś
nie tylko typy, ale i działanie kodu.

Potrzebujesz **aktualnej wersji uv**. Pythona 3.12, 3.13 lub 3.14 uv znajdzie na komputerze,
a jeśli go nie ma, **sam go pobierze**. CI działa na wszystkich trzech wersjach.

## Struktura repozytorium

| Plik | Co zawiera |
|---|---|
| `src/gradebook.py` | klasa `Gradebook` z brakującymi i błędnymi typami - **tu poprawiasz kod** |
| `tests/test_gradebook.py` | pełne testy klasy `Gradebook` z poprawnymi adnotacjami typów (**nie zmieniaj ich**) |
| `pyproject.toml` | konfiguracja projektu, narzędzia `mypy` i `pytest` w grupie `dev` oraz ustawienia mypy |
| `uv.lock` | dokładne wersje wszystkich pakietów |
| `.github/workflows/mypy.yml` | CI uruchamiające testy i `mypy` |

Plików `tests/test_gradebook.py`, `pyproject.toml`, `uv.lock` i `.github/workflows/mypy.yml` **nie zmieniaj**.
Ustawienia z sekcji `[tool.mypy]` w `pyproject.toml`:

* `strict = true` - najostrzejszy tryb: każda funkcja musi mieć pełne adnotacje typów,
* `mypy_path = "src"` - pozwala mypy znaleźć moduł `gradebook` importowany w testach,
* `files = ["src", "tests"]` - samo `mypy` sprawdza i kod, i testy.

CI pomija ten plik (flaga `--config-file=`) i zawsze uruchamia `mypy --strict`, więc poluzowanie ustawień
w `pyproject.toml` nic nie da.

## Czym jest mypy

Python jest językiem **dynamicznie typowanym**: interpreter nie sprawdza typów przed uruchomieniem.
Adnotacje typów (`def average(self) -> float:`) są dla interpretera tylko komentarzem - Python je ignoruje.
Dlatego kod z **błędnymi** adnotacjami działa i przechodzi testy.

`mypy` to narzędzie do **statycznej analizy kodu**: czyta kod, **nie uruchamiając go**, i sprawdza, czy typy
do siebie pasują. Znajduje błędy, zanim kod trafi do użytkownika, np. wywołanie metody na wartości,
która może być `None`.

Każda linia raportu wygląda tak:

```
src/gradebook.py:44: error: Incompatible return value type (got "None", expected "float")  [return-value]
```

| Część | Znaczenie |
|---|---|
| `src/gradebook.py:44` | plik i numer linii |
| `error` | rodzaj komunikatu (`note` to dodatkowa podpowiedź do błędu wyżej) |
| `Incompatible return value type ...` | opis problemu |
| `[return-value]` | kod błędu |

Błędy, które pojawią się w tym zadaniu:

| Kod | Problem | Jak poprawić |
|---|---|---|
| `no-untyped-def` | funkcja nie ma adnotacji parametrów lub typu zwracanego | dopisz typy, np. `def summary(self) -> str:`, `def __init__(self, name: str) -> None:` |
| `no-untyped-call` | wywołanie funkcji bez adnotacji z kodu, który je ma | zniknie, gdy dopiszesz adnotacje do wywoływanej funkcji |
| `type-arg` | typ ogólny bez parametru (`list`, `dict`) | podaj typ elementów: `list[str]`, `dict[str, list[float]]` |
| `var-annotated` | mypy nie wie, jakiego typu jest zmienna (np. pusty słownik `{}`) | dopisz adnotację: `self._grades: dict[str, list[float]] = {}` |
| `assignment` | do zmiennej przypisano wartość innego typu niż zadeklarowany | popraw adnotację albo wartość (np. `0` to `int`, a `0.0` to `float`) |
| `arg-type` | argument ma inny typ niż parametr | sprawdź, czy adnotacja parametru jest prawdziwa (czy ocena może wynosić `3.5`?) |
| `return-value` | funkcja zwraca inny typ niż zapowiada | jeśli funkcja czasem zwraca `None`, typ to np. `float \| None` |
| `no-any-return` | funkcja zwraca wartość typu `Any` (nieznanego) | popraw typy danych, z których pochodzi wynik |
| `operator` | operacja niedozwolona dla danego typu (np. `None >= 3.0`) | najpierw sprawdź `if x is not None:`, mypy wtedy wie, że `x` to nie `None` |

Przydatne zapisy typów:

| Zapis | Znaczenie |
|---|---|
| `int`, `float`, `str`, `bool` | typy proste. Tam, gdzie mypy oczekuje `float`, można podać też `int` |
| `list[float]` | lista liczb zmiennoprzecinkowych |
| `dict[str, list[float]]` | słownik: klucz `str`, wartość lista `float` |
| `float \| None` | `float` **albo** `None` |
| `-> None` | funkcja niczego nie zwraca (np. `__init__`) |

Dokumentacja:

* https://mypy.readthedocs.io/en/stable/getting_started.html
* https://mypy.readthedocs.io/en/stable/cheat_sheet_py3.html
* https://mypy.readthedocs.io/en/stable/kinds_of_types.html#optional-types-and-the-none-type
* https://mypy.readthedocs.io/en/stable/error_code_list.html
* https://mypy.readthedocs.io/en/stable/error_code_list2.html

Na co uważać:

* **Błędy w `tests/` naprawiasz w `src/`.** Testy mają poprawne typy. Jeśli mypy zgłasza błąd w teście,
  to znaczy, że adnotacja w `src/gradebook.py` nie zgadza się z tym, jak klasa jest używana.
* **Liczba błędów może chwilowo wzrosnąć.** Gdy dopiszesz brakujące typy, mypy zaczyna sprawdzać więcej
  i znajduje kolejne niezgodności. To normalne - to właśnie te błędy, które wcześniej były ukryte.
* **Nie zmieniaj działania kodu.** Popraw adnotacje i - tam, gdzie trzeba - kod tak, aby mypy mógł
  udowodnić, że typy się zgadzają (np. jawne `is not None` zamiast `bool(x)`). Po każdej poprawce uruchom testy.
* **`# type: ignore`, `Any` i `cast` to nie poprawka.** Wyłączają sprawdzanie zamiast naprawić typ.
  CI odrzuca każdy `type: ignore` w `src`.

## Przygotowanie środowiska

Wszystkie komendy uruchamiaj **z głównego katalogu repozytorium**.

Zainstaluj uv (jednorazowo, globalnie dla użytkownika) zgodnie z instrukcją w dokumentacji:
https://docs.astral.sh/uv/getting-started/installation/

Sprawdź instalację:

```bash
uv --version                     # powinno pokazać uv 0.x.y
```

**Nie tworzysz** ręcznie `venv`. uv samo zakłada wirtualne środowisko projektu w katalogu `.venv`
i instaluje do niego `mypy` oraz `pytest` (grupa `dev` instaluje się domyślnie):

```bash
uv sync
```

Polecenia uruchamiasz w tym środowisku przez `uv run ...` (np. `uv run mypy`).
Środowisko leży w katalogu `.venv` (przydaje się do wskazania interpretera w IDE). Nie commitujesz go -
jest w `.gitignore`.

## Jak uruchomić mypy

### Kod i testy (tak jak w CI)

```bash
uv run mypy
```

Na początku pracy mypy zgłosi **33 błędy w 2 plikach**. Na końcu ma wypisać:

```
Success: no issues found in 2 source files
```

### Z fragmentem kodu, w którym jest błąd

```bash
uv run mypy --pretty
```

### Tylko kod, bez testów

```bash
uv run mypy src
```

## Jak uruchomić testy

```bash
uv run pytest -v
```

Flaga `-v` (verbose) wypisuje nazwy testów. Bez niej zobaczysz tylko kropki.
Testy przechodzą już na starcie i **mają przechodzić przez cały czas**.

## Tryb pracy krok po kroku

1. Zainstaluj środowisko: `uv sync`.
2. Uruchom testy: `uv run pytest -v`. Wszystkie są zielone.
3. Uruchom `uv run mypy` i zacznij od błędów `no-untyped-def`: dopisz brakujące adnotacje.
   Zastanów się, jakie typy **naprawdę** przyjmuje i zwraca każda metoda - przeczytaj jej kod, docstring i testy.
4. Uruchom ponownie testy i mypy. Testy mają być zielone. Popraw kolejne błędy, które zgłasza mypy.
5. Zrzuć pracę do Gita i wyślij na GitHub
   (np. `git add src/gradebook.py && git commit -m "Typy w metodzie average" && git push`).
   Rób tak po **każdej** poprawionej metodzie.
   Lepiej wiele małych commitów niż jeden duży.
6. Powtarzaj, aż `uv run mypy` wypisze `Success`.

## CI

Każdy push odpala automatycznie workflow GitHub Actions
(`.github/workflows/mypy.yml`) osobno dla Pythona 3.12, 3.13 i 3.14. Workflow:

1. instaluje uv i wybraną wersję Pythona,
2. instaluje pakiety dokładnie w wersjach z `uv.lock` (`uv sync --locked`),
3. uruchamia testy (`pytest`),
4. sprawdza, czy w `src` nie ma komentarzy `# type: ignore`,
5. uruchamia `mypy --strict src tests` - bez względu na ustawienia w `pyproject.toml`.

Jeśli którykolwiek test nie przechodzi, w `src` jest `type: ignore` **albo** mypy zgłasza choć jeden błąd,
CI jest czerwone.

Na starcie CI jest czerwone - to normalne. Zadanie jest skończone,
gdy **CI jest zielone na wszystkich trzech wersjach Pythona**.
