"""Задание 1. Консенсус COX1 и число полиморфных позиций."""

import sys


def read_fasta(path):
    sequences = []
    with open(path, encoding="utf-8") as file:
        for line in file:
            line = line.strip()
            if not line:
                continue
            if line.startswith(">"):
                # Новый заголовок открывает новую запись.
                sequences.append("")
            else:
                sequences[-1] += line.upper()

    return sequences


def make_consensus(sequences):
    consensus = ""
    polymorphic = 0
    for i in range(len(sequences[0])):
        # Для каждого столбца начинаем подсчёт заново.
        counts = {}
        for sequence in sequences:
            letter = sequence[i]
            if letter != "-":
                counts[letter] = counts.get(letter, 0) + 1

        if len(counts) > 1:
            polymorphic += 1

        # Если весь столбец состоит из гэпов, сохраняем его место.
        best_letter = "-"
        best_count = 0
        for letter in sorted(counts):
            # При равенстве сохраняется первая по алфавиту буква.
            if counts[letter] > best_count:
                best_letter = letter
                best_count = counts[letter]
        consensus += best_letter

    return consensus, polymorphic


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(f"Запуск: python3 {sys.argv[0]} ФАЙЛ_FASTA")

    fasta_path = sys.argv[1]
    sequences = read_fasta(fasta_path)
    consensus, polymorphic = make_consensus(sequences)

    print("Консенсус:")
    print(consensus)
    print("Полиморфных позиций:", polymorphic)
