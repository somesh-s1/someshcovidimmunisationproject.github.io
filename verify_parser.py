
import csv

def simulate_js_parser(filepath):
    print(f"Reading {filepath}...")
    
    with open(filepath, 'r') as f:
        lines = f.readlines()
        
    all_rows = []
    for line in lines:
        if line.strip():
            all_rows.append(line.strip().split(','))
            
    
    # scan for header row
    header_row = None
    total_idx = -1
    header_row_idx = -1
    
    for i, row in enumerate(all_rows[:10]):
        if i == 1:
            print(f"DEBUG ROW 1 REPR: {[repr(c) for c in row]}")
            
        if not row: continue
        # row is list of strings
        for col_idx, cell in enumerate(row):
            val = cell.strip().lower()
            if cell and (val == 'total' or val == 'all'):
                print(f"FOUND TOTAL/ALL at col {col_idx} in '{cell}'")
                header_row = row
                total_idx = col_idx
                header_row_idx = i
                break
        if header_row:
            break
            
    print(f"Total Index found at: {total_idx} in row {header_row_idx}")
    
    if total_idx > 0:
        yearly_data = {}
        
        for row in all_rows[header_row_idx+1:]:
            if not row or len(row) < 2: continue
            
            label_col = row[0]
            parts = label_col.split('-')
            if len(parts) < 2: continue
            
            year_str = parts[0].strip()
            try:
                year = int(year_str)
            except:
                continue
                
            disease = parts[1].strip().lower()
            
            val_str = row[total_idx]
            try:
                val = float(val_str)
            except:
                val = 0
            
            if year not in yearly_data:
                yearly_data[year] = {'covid': 0, 'flu': 0, 'rsv': 0}
                
            if 'covid' in disease:
                 yearly_data[year]['covid'] += val
            elif 'influenza' in disease or 'flu' in disease:
                 yearly_data[year]['flu'] += val
            elif 'rsv' in disease:
                 yearly_data[year]['rsv'] += val
                 
        print("\nParsed Data:")
        for year in sorted(yearly_data.keys()):
            print(f"{year}: {yearly_data[year]}")
            
    else:
        print("Total column not found, parser would fail.")

simulate_js_parser('Acute respiratory infection associated deaths, 2023-2025 (a)(b)(c)(d)(e).csv')
