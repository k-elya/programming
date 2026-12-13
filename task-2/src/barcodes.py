"""Задание 2. Распределение прочтений манула по образцам."""

import sys


def read_barcodes(path):
    samples = {}
    with open(path, encoding="utf-8") as file:
        for line in file:
            if not line.strip():
                continue
            barcode, sample = line.split()
            samples[barcode] = sample
    return samples


def count_reads(path, samples):
    # Даже образец без прочтений должен попасть в результат.
    counts = {}
    lengths = {}
    for sample in samples.values():
        counts[sample] = 0
        lengths[sample] = 0
    unknown = 0

    with open(path, encoding="utf-8") as file:
        for line in file:
            if not line.strip():
                continue
            barcode, sequence = line.split()
            if barcode not in samples:
                unknown += 1
                continue

            sample = samples[barcode]
            counts[sample] += 1
            # Баркод уже отделён и в длину прочтения не входит.
            lengths[sample] += len(sequence)

    return counts, lengths, unknown


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(f"Запуск: python3 {sys.argv[0]} БАРКОДЫ.tsv ПРОЧТЕНИЯ.txt")

    barcodes_path = sys.argv[1]
    reads_path = sys.argv[2]

    samples = read_barcodes(barcodes_path)
    counts, lengths, unknown = count_reads(reads_path, samples)

    print("Образец       Прочтений   Суммарная длина (нт)")
    for sample in counts:
        print(f"{sample:<12} {counts[sample]:>10} {lengths[sample]:>22}")
    print("Прочтений с неизвестным баркодом:", unknown)
