from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel


class Book(BaseModel):
    id: int
    title: str
    author: str
    price: float


app = FastAPI(title="Book Inventory System")
books: list[Book] = []


def find_book_index(book_id: int) -> int:
    for index, book in enumerate(books):
        if book.id == book_id:
            return index
    raise HTTPException(status_code=404, detail="Book not found")


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post(
    "/books",
    response_model=Book,
    status_code=status.HTTP_201_CREATED,
    responses={409: {"description": "Book ID already exists"}},
)
def create_book(book: Book):
    if any(existing.id == book.id for existing in books):
        raise HTTPException(status_code=409, detail="Book ID already exists")
    books.append(book)
    return book


@app.get("/books", response_model=list[Book])
def get_books():
    return books


@app.get(
    "/books/{book_id}",
    response_model=Book,
    responses={404: {"description": "Book not found"}},
)
def get_book(book_id: int):
    return books[find_book_index(book_id)]


@app.put(
    "/books/{book_id}",
    response_model=Book,
    responses={404: {"description": "Book not found"}},
)
def update_book(book_id: int, book: Book):
    index = find_book_index(book_id)
    books[index] = book.model_copy(update={"id": book_id})
    return books[index]


@app.delete(
    "/books/{book_id}",
    response_model=Book,
    responses={404: {"description": "Book not found"}},
)
def delete_book(book_id: int):
    return books.pop(find_book_index(book_id))
