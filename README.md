# Smarter Technology Package Sorter

Implements:

```python
sort(width, height, length, mass) -> str
```

Returns one of:
- `STANDARD`
- `SPECIAL`
- `REJECTED`

## Rules encoded
- `bulky` if:
  - volume (`width * height * length`) is `>= 1_000_000`, or
  - any dimension is `>= 150`
- `heavy` if mass is `>= 20`
- dispatch:
  - both bulky + heavy -> `REJECTED`
  - one of bulky/heavy -> `SPECIAL`
  - neither -> `STANDARD`

## Run

```bash
python sort_dispatch.py
```

## Test

```bash
pytest -q
```
