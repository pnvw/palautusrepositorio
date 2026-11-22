# Project instructions

## Build and test

- The project uses Python 3.14 (`.python-version`) and `uv`.
- Install/sync dependencies and run the full test suite:
  `uv run pytest -q`
- Run one test file:
  `uv run pytest -q src/tests/ostoskori_test.py`
- Run one test method:
  `uv run pytest -q src/tests/ostoskori_test.py::TestOstoskori::test_ostoskorin_hinta_ja_tavaroiden_maara_alussa`
- `uv run` creates or updates `.venv` and installs the development dependency `pytest`; do not rely on a globally installed `pytest`.
- No lint or formatting command is configured.

## Architecture

This is a small TDD exercise for a shopping cart. The implementation is flat under `src/`:

- `Tuote` represents a named product with a unit price. Its `__repr__` is used for the Finnish-readable product representation.
- `Ostos` represents one cart line: it holds a `Tuote` and a quantity, and calculates the line's total via `lukumaara() * tuote.hinta()`.
- `Ostoskori` is the cart aggregate responsible for managing line items, cart totals, and the collection returned by `ostokset()`.
- `index.py` is currently only a placeholder for possible manual/demo code.

Keep related cart behavior in `Ostoskori`, line-item quantity behavior in `Ostos`, and product data in `Tuote`.

## Code and test conventions

- Public class and method names are Finnish. Preserve names such as `lisaa_tuote`, `poista_tuote`, `tavaroita_korissa`, and `ostokset`.
- `Ostos.muuta_lukumaaraa()` is the quantity mutation point and never allows a negative quantity.
- Tests use `unittest.TestCase` with `setUp`; pytest is the configured runner and discovers these tests.
- Add test methods with descriptive Finnish names and exercise behavior through `Ostoskori` rather than testing private fields where public methods exist.
- Modules use absolute sibling imports (`from tuote import Tuote`, `from ostoskori import Ostoskori`) and should continue to be run/tested in the `src/` module layout.
- Public methods are mostly untyped, but parameter annotations are used where present (for example, `lisaa_tuote(lisattava: Tuote)` and `muuta_lukumaaraa(muutos: int)`); keep annotations consistent for new method parameters.

## Additional instructions

- All tests executed with uv run pytest
- Never change ostos.py or tuote.py
- Tests should not be edited unless explicitly asked
- Always implement absolutely minimal code that makes the tests pass
- Implement only the functionality required by the current test. Do not anticipate future requirements