# PDF Question Answering Bot

This is a simple Python project that allows users to ask questions about the contents of a PDF file.

The program reads the PDF, extracts the text, and searches for the most relevant sentence based on the user's question. It uses keyword matching and basic text processing techniques to find answers from the document.

## Features

* Read text from PDF files
* Ask questions in natural language
* Remove unnecessary words from questions
* Find relevant information from the PDF
* Return the best matching answer

## Technologies Used

* Python
* PyPDF2

## How to Run

Install the required package:

```bash
pip install PyPDF2
```

Run the program:

```bash
python pdf_bot.py
```

Make sure the PDF file is present in the same folder as the Python script.

## Example

Question:

What is deadlock?

Answer:

Deadlock is a situation where two or more processes wait indefinitely for resources held by each other.

## What I Learned

While building this project, I learned:

* How to read PDF files using Python
* How to extract text from documents
* Basic Natural Language Processing concepts
* Keyword extraction and stop words
* How search and retrieval systems work
* How to rank results based on relevance

## Future Improvements

* Support for multiple PDF files
* Better question understanding
* AI-generated answers using Gemini
* Web-based user interface

## Author

Adithya Prasad
