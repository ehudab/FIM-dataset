import csv

def convert_bayardo_chess(input_file, output_file):
    attributes = [
        "bkblk", "bknwy", "bkon8", "bkona", "bkspr", "bkxbq", "bkxcr", "bkxwp", "blxwp", "bxqsq", 
        "cntxt", "dsopp", "dwipd", "hdchk", "katri", "mulch", "qxmsq", "r2ar8", "reskd", "reskr", 
        "rimmx", "rkxwp", "rxmsq", "simpl", "skach", "skewr", "skrxp", "spcop", "stlmt", "thrsk", 
        "wkcti", "wkna8", "wknck", "wkovl", "wkpos", "wtoeg"
    ]

    # Item 1 (1669) = won, Item 2 (1527) = nowin
    mapping = {1: "RESULT:won", 2: "RESULT:nowin"}
    
    # 1. Map first 12 attributes (3 through 26)
    curr = 3
    for i in range(12):
        mapping[curr] = f"{attributes[i]}:f"
        mapping[curr+1] = f"{attributes[i]}:t"
        curr += 2

    # 2. Specific labels for dwipd (Attribute 13) - IDs 27, 28
    mapping[27] = "dwipd:low(l)"
    mapping[28] = "dwipd:greater(g)"
    
    # 3. Specific labels for hdchk (Attribute 14) - IDs 29, 30
    mapping[29] = "hdchk:f"
    mapping[30] = "hdchk:t"

    # 4. Specific labels for katri (Attribute 15) - IDs 31, 32
    # Note: Based on your counts, 31 (2526) and 32 (446) are the main ones
    mapping[31] = "katri:n"
    mapping[32] = "katri:w"

    # 5. The Mulch "Ternary" (Attribute 16) - IDs 33, 34, 35
    # Your counts: 33 (224), 34 (3040), 35 (156)
    mapping[33] = "mulch:extra" 
    mapping[34] = "mulch:f"
    mapping[35] = "mulch:t"

    # 6. Map the rest from qxmsq (Attribute 17) to wkpos (Attribute 35)
    # This covers IDs 36 through 73
    curr = 36
    for i in range(16, 35):
        mapping[curr] = f"{attributes[i]}:f"
        mapping[curr+1] = f"{attributes[i]}:t"
        curr += 2

    # 7. Final Attribute: wtoeg (Attribute 36) - IDs 74, 75
    # Your counts: 74 (2407) and 75 (789)
    mapping[74] = "wtoeg:n"
    mapping[75] = "wtoeg:t"

    with open(input_file, 'r') as f_in, open(output_file, 'w', newline='') as f_out:
        writer = csv.writer(f_out)
        for line in f_in:
            nums = line.strip().split()
            if not nums: continue
            translated = [mapping.get(int(n), f"ID_{n}") for n in nums]
            writer.writerow(translated)

    print("Done!")

convert_bayardo_chess('chess.dat', 'chess_readable_final.csv')