import sqlite3
import time

FILE = '../1task/corpus1.txt'
LIMIT = 0
ALPH = set('абвгдеёжзийклмнопрстуфхцчшщъыьэюя' + ' .,!?')

db = sqlite3.connect('chastoti.db')
db.execute('drop table if exists frequency')
db.execute('create table frequency (k integer, context text, letter text, count integer, probability real, primary key (k, context, letter))')

f = open(FILE, encoding='utf-8')
if LIMIT > 0:
    text = f.read(LIMIT)
else:
    text = f.read()
f.close()

text = text.lower()
text = text.replace('\n', ' ')
letters = []
for char in text:
    if char in ALPH:
        letters.append(char)
new_text = ''.join(letters)
while '  ' in new_text:
    new_text = new_text.replace('  ', ' ')
del text, letters

n = len(new_text)
for k in range(0, 14):
    rows_total = 0
    start_time = time.time()
    for first in sorted(set(new_text)):
        count = {}
        i = new_text.find(first)
        while i != -1:
            if i + k >= n:
                break
            part = new_text[i:i + k + 1]
            if part in count:
                count[part] += 1
            else:
                count[part] = 1
            i = new_text.find(first, i + 1)
        all_count = {}
        for part in count:
            context = part[:-1]
            if context in all_count:
                all_count[context] += count[part]
            else:
                all_count[context] = count[part]
        rows = []
        for part in sorted(count):
            if k == 0:
                total = n
            else:
                total = all_count[part[:-1]]
            rows.append((k, part[:-1], part[-1], count[part], count[part] / total))
        db.executemany('insert into frequency values (?, ?, ?, ?, ?)', rows)
        rows_total += len(rows)
        del count, rows
    db.commit()
db.close()
print('готово')