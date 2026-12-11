# Конвертер конфигураций — вариант 9

Программа разбирает файл на учебном конфигурационном языке с помощью
pyparsing и печатает результат разбора.

## Запуск

Нужен Python 3.9. Отдельная сборка не требуется.

    python3 -m pip install -r requirements.txt
    printf '%s\n' 'var Limit = 0xA' 'begin count := ^(Limit); end' \
      > /tmp/kotin-hw-check.cfg
    ./run.sh --input /tmp/kotin-hw-check.cfg
    python3 -m unittest discover -s tests -v

Параметр `--input` задаёт путь к исходному файлу.

## Функции

- `grammar.build_grammar` описывает синтаксис варианта.
- `_number` преобразует число, `_pair` связывает имя со значением.
- `_reference` и `_mapping` формируют узлы ссылки и словаря.
- `parser.parse_config` разбирает весь текст и сообщает место ошибки.
- `main.main` читает входной файл и печатает результат разбора.