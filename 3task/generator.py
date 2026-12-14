import sqlite3
import random
import argparse


db = sqlite3.connect('../2task/chastoti.db')

ALPH = set('абвгдеёжзийклмнопрстуфхцчшщъыьэюя' + ' .,!?')
MAX_CONTEXT = 13

def nex_letter(text):
    k = min(MAX_CONTEXT, len(text))
    while k >= 0:
        if k == 0:
            context = ''
        else:
            context = text[-k:]
        rows = db.execute('select letter, probability from frequency where k = ? and context = ?', (k, context)).fetchall()
        if len(rows) > 0:
            letters = []
            weigths = []
            for letter, probability in rows:
                letters.append(letter)
                weigths.append(probability)
            return random.choices(letters, weights=weigths)[0]
        k -= 1
    return ' '

parser = argparse.ArgumentParser(description='Text generator')
parser.add_argument('--t', type=str, nargs='+', required=True, help='first part of text')
parser.add_argument('--l', type=int, required=True, help='length of generating text')
args = parser.parse_args()

text, length = ' '.join(args.t), args.l

start = text.lower()
start = start.replace('\n', ' ')
new_text = ''
for char in start:
    if char in ALPH:
        new_text += char
while '  ' in new_text:
    new_text = new_text.replace('  ', ' ')

result = new_text
for i in range(length):
    result += nex_letter(result)

print()
print(result)