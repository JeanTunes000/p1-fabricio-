from repositories.book_repository import *
from bson import ObjectId

def format_book(book):
    book["_id"] = str(book["_id"])
    return book

def create_book_service(book):
    result = create_book(book.model_dump())
    return {"message": "Livro cadastrado", "id": str(result.inserted_id)}

def get_all_books_service():
    books = get_all_books()
    return [format_book(book) for book in books]

def get_book_by_id_service(book_id):
    try:
        book = get_book_by_id(book_id)
        if not book: return {"error": "Livro não encontrado"}
        return format_book(book)
    except:
        return {"error": "ID inválido"}

def update_book_service(book_id, book):
    try:
        result = update_book(book_id, book.model_dump())
        if result.matched_count == 0: return {"error": "Livro não encontrado"}
        return {"message": "Livro atualizado com sucesso"}
    except:
        return {"error": "ID inválido"}

def delete_book_service(book_id):
    try:
        result = delete_book(book_id)
        if result.deleted_count == 0: return {"error": "Livro não encontrado"}
        return {"message": "Livro removido"}
    except:
        return {"error": "ID inválido"}