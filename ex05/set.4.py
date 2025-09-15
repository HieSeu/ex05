words = ["apple", "banana", "apple", "orange", "banana", "apple"]

unique_words = set(words)
print("Tu duy nhat:", unique_words)

for w in unique_words:
    print(w, "xuat hien", words.count(w), "lan")
