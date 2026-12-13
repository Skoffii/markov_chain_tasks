from datasets import load_dataset

LIMIT = 64 * 1024 * 1024

dataset = load_dataset("d0rj/ilibrary", split="train")
books_file = open('books.txt', 'w', encoding='utf-8')
corpus_file = open('corpus1.txt', 'w', encoding='utf-8')

total = 0
count = 0
for i in dataset:
    if total >= LIMIT:
        break
    author = i['author']
    title = i['title']
    text = ''
    for part in i['texts']:
        text = text + part + '\n'
    
    text = ' '.join(text.split())
    if len(text) < 100:
        continue
    if title.strip() == '* * *':
        title = text[:50] + '...'
    size = len(text.encode('utf-8'))
    corpus_file.write(text + '\n')
    count += 1
    books_file.write(str(count) + ')' + author + ' : ' + title + '\n')
    total += size
    
books_file.close()
corpus_file.close()
