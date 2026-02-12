from collections import Counter

with open('chess.dat', 'r') as f:
    all_nums = []
    for line in f:
        all_nums.extend(line.split())

counts = Counter(all_nums)
# Sort by frequency to see which IDs match the UCI stats
for item, freq in counts.most_common():
    print(f"Item {item}: {freq} occurrences")