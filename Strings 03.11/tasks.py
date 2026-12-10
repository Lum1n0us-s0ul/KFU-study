sentence = input()
sentence = sentence.strip()
if sentence:
    sentence = sentence[0].upper() + sentence[1:]
if not sentence.endswith('.'):
    sentence += '.'
print(sentence)
lower_sentence = sentence.lower()
num_words = len(sentence.split())
num_vowels = lower_sentence.count('a') + lower_sentence.count('e') + lower_sentence.count('i') + lower_sentence.count('o') + lower_sentence.count('u')
text_pos = sentence.find('text')
print(f"Words: {num_words} · Vowels: {num_vowels} · 'text' at: {text_pos}")

sentence2 = input()
words = sentence2.split()
longest_word = ""
for w in words:
    if len(w) > len(longest_word):
        longest_word = w
print(longest_word, len(longest_word))
print("-".join(words))
capitalised_words = ""
for w in words:
    capitalised_words += w[0].upper() + w[1:] + " "
print(capitalised_words.strip())

word = input()
k = int(input())
alphabet = "abcdefghijklmnopqrstuvwxyz"
result = ""
for ch in word:
    i = alphabet.find(ch)
    if i != -1:
        result += alphabet[(i + k) % 26]
    else:
        result += ch
print(result)