import csv

def verify_files(data_file, csv_file, num_lines=3106):
    """
    Compares the original .data file (Result at end) 
    to the converted .csv file (Result at beginning).
    """
    
    # Define the attribute names in UCI order (36 total)
    attributes = [
        "bkblk", "bknwy", "bkon8", "bkona", "bkspr", "bkxbq", "bkxcr", "bkxwp", "blxwp", "bxqsq", 
        "cntxt", "dsopp", "dwipd", "hdchk", "katri", "mulch", "qxmsq", "r2ar8", "reskd", "reskr", 
        "rimmx", "rkxwp", "rxmsq", "simpl", "skach", "skewr", "skrxp", "spcop", "stlmt", "thrsk", 
        "wkcti", "wkna8", "wknck", "wkovl", "wkpos", "wtoeg"
    ]

    try:
        with open(data_file, 'r') as f_data, open(csv_file, 'r') as f_csv:
            data_reader = f_data
            csv_reader = csv.reader(f_csv)

            print(f"{'--- VALIDATION START ---':^60}")
            
            for i in range(num_lines):
                # Read line from .data (e.g., f,f,f...,won)
                data_line = next(data_reader).strip().split(',')
                # Read line from .csv (e.g., RESULT:won,bkblk:f,...)
                csv_line = next(csv_reader)

                if not data_line or not csv_line:
                    continue

                # 1. Check Result Move
                data_result = f"RESULT:{data_line[-1]}" # 'won' -> 'RESULT:won'
                csv_result = csv_line[0]                 # First element in CSV
                
                # 2. Check a few features (Spot Check)
                # Let's check Attribute 13 (dwipd) which is index 12 in .data 
                # and index 13 in .csv (because result is index 0)
                data_dwipd = data_line[12] 
                csv_dwipd = csv_line[13]

                print(f"\nLine {i+1} Comparison:")
                print(f"  [Result]  Data: {data_result:15} | CSV: {csv_result:15} | Match: {data_result == csv_result}")
                print(f"  [dwipd]   Data: {data_dwipd:15} | CSV: {csv_dwipd:15} | Match: {data_dwipd in csv_dwipd}")
                
                if data_result != csv_result:
                    print(f"  !! WARNING: Result mismatch on line {i+1} !!")

            print(f"\n{'--- VALIDATION END ---':^60}")

    except StopIteration:
        print("End of file reached.")
    except FileNotFoundError as e:
        print(f"Error: Could not find file - {e}")

# Run the check
# Ensure 'kr-vs-kp.data' and 'chess_readable_final.csv' exist in your folder
# verify_files('kr-vs-kp.data', 'chess_readable_final.csv')


import csv

def verify_all_columns(data_file, csv_file):
    """
    Performs a 1:1 audit of every attribute and the result label.
    .data format: [attr0, attr1, ..., attr35, RESULT]
    .csv format:  [RESULT, attr0, attr1, ..., attr35]
    """
    
    total_lines = 0
    total_checks = 0
    mismatches = 0
    
    try:
        with open(data_file, 'r') as f_data, open(csv_file, 'r') as f_csv:
            data_reader = f_data
            csv_reader = csv.reader(f_csv)

            print("🔍 Starting full audit of all columns...")

            for line_idx, data_raw in enumerate(data_reader):
                data_line = data_raw.strip().split(',')
                try:
                    csv_line = next(csv_reader)
                except StopIteration:
                    print(f"⚠️ CSV file ended early at line {line_idx}")
                    break

                if not data_line or not csv_line:
                    continue
                
                total_lines += 1

                # --- 1. Verify Result (End of .data vs Start of .csv) ---
                total_checks += 1
                data_res = f"RESULT:{data_line[-1]}"
                csv_res = csv_line[0]
                if data_res != csv_res:
                    mismatches += 1
                    # print(f"Mismatch Line {line_idx+1} [RESULT]: {data_res} != {csv_res}")

                # --- 2. Verify All 36 Attributes ---
                # .data indices 0-35 map to .csv indices 1-36
                for attr_idx in range(36):
                    total_checks += 1
                    d_val = data_line[attr_idx]
                    c_val = csv_line[attr_idx + 1]

                    # Check if the simple label (f, t, l, n, etc.) exists in the mapped string
                    # e.g., is 'l' in 'dwipd:low(l)'?
                    if d_val not in c_val:
                        mismatches += 1
                        # print(f"Mismatch Line {line_idx+1} [Col {attr_idx}]: {d_val} not in {c_val}")

            print("\n" + "="*40)
            print(f"📊 FINAL AUDIT REPORT")
            print("="*40)
            print(f"Total Lines Processed:  {total_lines}")
            print(f"Total Individual Checks: {total_checks}")
            print(f"Correct Matches:        {total_checks - mismatches}")
            print(f"Mismatches Found:       {mismatches}")
            print("="*40)
            
            if mismatches == 0:
                print("✅ VERIFICATION PASSED: The files are perfectly synced!")
            else:
                print(f"❌ VERIFICATION FAILED: Found {mismatches} errors.")

    except FileNotFoundError as e:
        print(f"❌ Error: File not found - {e}")

# Run the audit
verify_all_columns('kr-vs-kp.data', 'chess_readable_final.csv')

import csv
from collections import defaultdict

def verify_column_errors(data_file, csv_file):
    """
    Identifies which specific columns are causing mismatches.
    """
    total_lines = 0
    # Dictionary to store error counts for each column index
    # Key: Column Index, Value: Count of mismatches
    column_errors = defaultdict(int)
    
    # We will use this to name the columns in the report
    attributes = [
        "bkblk", "bknwy", "bkon8", "bkona", "bkspr", "bkxbq", "bkxcr", "bkxwp", "blxwp", "bxqsq", 
        "cntxt", "dsopp", "dwipd", "hdchk", "katri", "mulch", "qxmsq", "r2ar8", "reskd", "reskr", 
        "rimmx", "rkxwp", "rxmsq", "simpl", "skach", "skewr", "skrxp", "spcop", "stlmt", "thrsk", 
        "wkcti", "wkna8", "wknck", "wkovl", "wkpos", "wtoeg"
    ]

    try:
        with open(data_file, 'r') as f_data, open(csv_file, 'r') as f_csv:
            data_reader = f_data
            csv_reader = csv.reader(f_csv)

            for line_idx, data_raw in enumerate(data_reader):
                data_line = data_raw.strip().split(',')
                try:
                    csv_line = next(csv_reader)
                except StopIteration:
                    break

                if not data_line or not csv_line:
                    continue
                
                total_lines += 1

                # 1. Check Result (CSV[0] vs DATA[-1])
                if data_line[-1] not in csv_line[0]:
                    column_errors["RESULT"] += 1

                # 2. Check Attributes (CSV[1:37] vs DATA[0:36])
                for i in range(36):
                    d_val = data_line[i]
                    c_val = csv_line[i + 1] # +1 because CSV starts with Result

                    if d_val not in c_val:
                        col_name = attributes[i]
                        column_errors[f"Col {i} ({col_name})"] += 1

            # --- REPORTING ---
            print("\n" + "="*50)
            print(f"{'COLUMN ERROR BREAKDOWN':^50}")
            print("="*50)
            print(f"{'Column Name':<25} | {'Error Count':<15}")
            print("-" * 50)
            
            has_errors = False
            for col, count in column_errors.items():
                if count > 0:
                    print(f"{col:<25} | {count:<15}")
                    has_errors = True
            
            if not has_errors:
                print("No mismatches found in any column!")
            
            print("="*50)
            print(f"Total Lines Scanned: {total_lines}")

    except Exception as e:
        print(f"❌ Error during audit: {e}")

# Run the audit
verify_column_errors('kr-vs-kp.data', 'chess_readable_final.csv')