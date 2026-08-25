
import requests
import csv

url = "https://anapioficeandfire.com/api/books"

books = []
page = 1

while True:
    response = requests.get(
        url,
        params={"page": page, "pageSize": 50}
    )

    data = response.json()

    if not data:
        break

    books.extend(data)
    page += 1


book_dictionary = {}

for book in books:
    book_name = book["name"]

    book_dictionary[book_name] = {
        "pages": book["numberOfPages"],
        "date_of_release": book["released"][:10],
        "ISBN": book["isbn"],
        "publisher": book["publisher"]
    }


with open("books.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)

    writer.writerow([
        "book_name",
        "pages",
        "date_of_release",
        "ISBN",
        "publisher"
    ])

    for book_name, details in book_dictionary.items():
        writer.writerow([
            book_name,
            details["pages"],
            details["date_of_release"],
            details["ISBN"],
            details["publisher"]
        ])


print(f"Successfully fetched {len(books)} books.")
print("Data saved to books.csv")

