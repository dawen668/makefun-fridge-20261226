import os

LINE = "I ate nothing; I just watched you rescue leftovers at 2 AM again."


def main():
    os.makedirs('/output', exist_ok=True)
    open('/output/entry.txt', 'w', encoding='utf-8').write(LINE + '\n')


if __name__ == '__main__':
    main()
