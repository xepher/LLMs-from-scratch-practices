import tiktoken

text = "Akwirw ier"
tokenizer = tiktoken.get_encoding("gpt2")

integers = tokenizer.encode(text)
print(integers)


strings = tokenizer.decode(integers)
print(strings)
