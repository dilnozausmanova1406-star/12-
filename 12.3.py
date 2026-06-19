with open('en-ru.txt', 'r', encoding='utf-8') as f:
    lines = f.readlines()

ru_en = {}

for line in lines:
    line = line.strip()
    if not line:
        continue

    en_word, ru_words = line.split(' - ')
    translations = [word.strip() for word in ru_words.split(',')]

    for ru_word in translations:
        if ru_word not in ru_en:
            ru_en[ru_word] = []
        ru_en[ru_word].append(en_word)

with open('ru-en.txt', 'w', encoding='utf-8') as f:
    for ru_word in sorted(ru_en):
        f.write(f"{ru_word} - {', '.join(sorted(ru_en[ru_word]))}\n")