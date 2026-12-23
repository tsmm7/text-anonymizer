import re
from pathlib import Path

patterns = {
    'Ссылки': r'https?://[^\s<>]+[^\s<>.,!?;:)]|https?://[^\s<>]',
    'E-mail': r'[\w.+-]+@[\w.-]+\.[a-zA-Zа-яА-Я]{2,}',
    'Номера карт': r'(?<!\d)(?:\d{4}[ -]?){3}\d{4}(?!\d)',
    'Телефоны': r'(?<!\d)(?:\+7|8)[ -]?\(?\d{3}\)?[ -]?\d{3}[ -]?\d{2}[ -]?\d{2}(?!\d)',
    'Даты': r'\b(?:\d{2}[./-]\d{2}[./-]\d{4}|\d{4}-\d{2}-\d{2})\b'
}


def anonymize(text):
    stats = {}
    for name, pattern in patterns.items():
        def mask(match):
            value = match.group()
            if name == 'E-mail':
                return '***@' + value.split('@')[1]
            return '*' * len(value)

        text, count = re.subn(pattern, mask, text)
        stats[name] = count
    return text, stats


def main():
    path = Path(input('Введите имя текстового файла: ').strip())
    try:
        text = path.read_text(encoding='utf-8')
        result, stats = anonymize(text)
        output = path.with_name(path.stem + '_anonymous' + path.suffix)
        output.write_text(result, encoding='utf-8')
        for name, count in stats.items():
            print(f'{name}: {count}')
        print('Всего найдено:', sum(stats.values()))
        print('Результат сохранён:', output)
    except (OSError, UnicodeError) as error:
        print('Ошибка:', error)


if __name__ == '__main__':
    main()
