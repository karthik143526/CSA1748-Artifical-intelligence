punctuations="!()-[]{};:'"
text=input("enter a string: ")
cleaned=""
for x in text:
    if x not in punctuations:
        cleaned+=x
print("\nstring without punctuation:")
print(cleaned)