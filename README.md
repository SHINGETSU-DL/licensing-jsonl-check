# JSON Lines Checker

Validate JSONL and locate malformed records.

Run with Python 3.10+ (no external dependencies):

```sh
python main.py < input.txt
```

## Contract

solve(text: str) returns {'valid': int, 'invalid_lines': list[int]}. Ignore blank lines; count any valid JSON value; invalid line numbers are 1-based.

## Verification

`python -m unittest -v test_tool`

AI-assisted SHINGETSU utility. Review source before use.
