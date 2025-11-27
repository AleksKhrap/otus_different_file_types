import csv
import json
from config import USERS_JSON_PATH, BOOKS_CSV_PATH, RESULT_JSON_PATH


def load_users():
    users_with_books = []

    with open(USERS_JSON_PATH, 'r') as f:
        users = json.loads(f.read())
        for user in users:
            users_with_books.append({"name": user['name'],
                                     'gender': user['gender'],
                                     'address': user['address'],
                                     'age': user['age'],
                                     'books': []})

    return users_with_books


def load_books():
    books = []

    with open(BOOKS_CSV_PATH, 'r') as f:
        reader = csv.DictReader(f)
        for row in reader:
            book = {
                "title": row['Title'],
                "author": row['Author'],
                "pages": int(row['Pages']),
                "genre": row['Genre']
            }
            books.append(book)

    return books

def compute_books_per_user(books, users_with_books):
    num_users = len(users_with_books)
    num_books = len(books)

    books_per_user = num_books // num_users
    extra_books = num_books % num_users

    return books_per_user, extra_books, books, users_with_books


def create_result_json(books_per_user, extra_books, books, users_with_books):
    book_index = 0
    for i, user in enumerate(users_with_books):
        if i < extra_books:
            num_books_for_user = books_per_user + 1
        else:
            num_books_for_user = books_per_user

        for j in range(num_books_for_user):
            if book_index < len(books):
                user['books'].append(books[book_index])
                book_index += 1

    with open(RESULT_JSON_PATH, 'w') as f:
        json.dump(users_with_books, f, indent=4)


if __name__ == "__main__":
    books_template = load_books()
    users_template = load_users()
    create_result_json(*compute_books_per_user(books_template, users_template))
