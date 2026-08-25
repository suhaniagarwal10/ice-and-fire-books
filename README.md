# Assignment 2 - Books

## About

For this assignment, I worked with the Books API from An API of Ice and Fire.

I fetched the books from the API and created a dictionary containing the book name, number of pages, release date, ISBN and publisher. I then saved this information in a CSV file.

## API Used

Books API:

https://anapioficeandfire.com/api/books

## What I did

* Fetched the books using Python and the API.
* Used pagination to get all the available books.
* Created a dictionary using the book name as the key.
* Added pages, release date, ISBN and publisher for each book.
* Stored the final data in `books.csv`.

## Files

* `books.py` - Python program used for the assignment.
* `books.csv` - CSV file containing the book details.
* `requirements.txt` - Contains the required Python library.
* `screenshots` - Contains screenshots of the code and output.

## How to run

Install the required library:

```bash
pip install -r requirements.txt
```

Run the program:

```bash
python books.py
```

This will create the `books.csv` file.

## Result

The program fetched 12 books from the API and stored their details in the CSV file.
