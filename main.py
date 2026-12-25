import argparse


def sort_groups(chisla):
    start = 0
    for i in range(len(chisla)):
        if chisla[i] == 0:
            start = i + 1
            continue

        j = i
        while j > start and chisla[j] < chisla[j - 1]:
            chisla[j], chisla[j - 1] = chisla[j - 1], chisla[j]
            j -= 1


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--values", type=int, nargs="+", required=True)
    args = parser.parse_args()
    sort_groups(args.values)
    print(*args.values)


if __name__ == "__main__":
    main()
