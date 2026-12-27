import json

def solve(text):
    valid_count = 0
    invalid_lines = []
    
    for index, line in enumerate(text.splitlines(), start=1):
        if not line.strip():
            continue
        try:
            json.loads(line)
            valid_count += 1
        except json.JSONDecodeError:
            invalid_lines.append(index)
    
    return {'valid': valid_count, 'invalid_lines': invalid_lines}
