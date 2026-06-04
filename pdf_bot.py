from PyPDF2 import PdfReader

reader = PdfReader("sample_ai_notes.pdf")

text = "" 

for page in reader.pages:
    text += page.extract_text()

question = input("Ask a question: ").lower()

question = question.replace("?", "")

stop_words = [
    "what",
    "is",
    "the",
    "a",
    "an",
    "tell",
    "me",
    "about",
    "explain"
]
words = []
for word in question.split():
    if word not in stop_words:
        words.append(word)

sentences = text.split(".")



best_sentence = ""
best_score = 0
for sentence in sentences:
    score = 0
    for word in words:
        if word in sentence.lower():
            score+=1
    if score > best_score:
        best_score = score
        best_sentence = sentence

if best_score > 0:
    print("\nAnswer: ")
    print(best_sentence.strip())
else:
    print("\nSorry, I could not find an answer. ")
    



  