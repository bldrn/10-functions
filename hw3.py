
def words_in_sentence(sentence):
    sentence = sentence.lower()
    for mark in ",.;:?!":
        sentence = sentence.replace(mark, "")
    words = sentence.split()
    dicts = {}
    for word in words:
        if word in dicts:
             dicts += 1
            else:
             dicts = 1
    return dicts
user_sentence = input("შეიყვანეთ რაიმე წინადადება: ")
print(words_in_sentence(user_sentence))
            