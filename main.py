import csv

def convert_bayardo_targeted_swap(input_file, output_file):
    attributes = [
        "bkblk", "bknwy", "bkon8", "bkona", "bkspr", "bkxbq", "bkxcr", "bkxwp", "blxwp", "bxqsq", 
        "cntxt", "dsopp", "dwipd", "hdchk", "katri", "mulch", "qxmsq", "r2ar8", "reskd", "reskr", 
        "rimmx", "rkxwp", "rxmsq", "simpl", "skach", "skewr", "skrxp", "spcop", "stlmt", "thrsk", 
        "wkcti", "wkna8", "wknck", "wkovl", "wkpos", "wtoeg"
    ]

    mapping = {1: "RESULT:won", 2: "RESULT:nowin"}
    
    # --- SECTION 1: Standard Parity (Odd=False, Even=True) ---
    curr = 3
    for i in range(12):
        mapping[curr] = f"{attributes[i]}:f"
        mapping[curr+1] = f"{attributes[i]}:t"
        curr += 2

    mapping[27] = "dwipd:low(l)"
    mapping[28] = "dwipd:greater(g)"
    mapping[29] = "hdchk:f"
    mapping[30] = "hdchk:t"

    # --- SECTION 2: The Parity Flipper (katri) ---
    mapping[31] = "katri:n"
    mapping[32] = "katri:w"
    mapping[33] = "katri:b"
    
    # --- SECTION 3: Flipped Parity + Targeted Swaps ---
    # mulch (Attr index 15)
    mapping[34] = "mulch:f"
    mapping[35] = "mulch:t"

    curr_id = 36
    # Attributes 17-35 (index 16 to 34)
    # Target columns to swap: r2ar8 (index 17), skewr (index 25), wkovl (index 33), wkpos (index 34)
    swap_indices = [17, 25, 33, 34]

    for i in range(16, 35):
        if i in swap_indices:
            # SWAPPED: Odd is False, Even is True
            mapping[curr_id] = f"{attributes[i]}:t"
            mapping[curr_id + 1] = f"{attributes[i]}:f"
        else:
            # Standard Parity Flip: Even is False, Odd is True
            mapping[curr_id] = f"{attributes[i]}:f"
            mapping[curr_id + 1] = f"{attributes[i]}:t"
        curr_id += 2

    # Final attribute (Attr index 35)
    mapping[74] = "wtoeg:no(n)"
    mapping[75] = "wtoeg:towards(t)"

    with open(input_file, 'r') as f_in, open(output_file, 'w', newline='') as f_out:
        writer = csv.writer(f_out)
        for line in f_in:
            nums = line.strip().split()
            if not nums: continue
            translated = [mapping.get(int(n), f"ID_{n}") for n in nums]
            writer.writerow(translated)

    print("Success! Targeted swap applied to r2ar8, skewr, wkovl, and wkpos.")

convert_bayardo_targeted_swap('chess.dat', 'chess_readable_final.csv')