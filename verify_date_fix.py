import re

def parse_year_js_logic(val):
    if not val: return None
    
    # Simulate JS: .toString().trim().replace(/^"|"$/g, '')
    s = str(val).strip().strip('"')
    
    # 1. Check for basic 4-digit year
    match = re.search(r'\b(20\d{2})\b', s)
    if match:
        return int(match.group(1))
    return None

def verify_fix():
    print("Verifying Date Parsing Logic Simulation...")
    
    test_cases = [
        ("2021-01-05", 2021),
        ("1/5/2021", 2021),
        ("12/31/2020", 2020),
        ("\"2022-05-10\"", 2022),
        ("2023", 2023),
        ("invalid", None)
    ]
    
    for input_val, expected in test_cases:
        result = parse_year_js_logic(input_val)
        status = "PASS" if result == expected else "FAIL"
        print(f"Input: '{input_val}' -> Parsed: {result} | Expected: {expected} [{status}]")

if __name__ == "__main__":
    verify_fix()
