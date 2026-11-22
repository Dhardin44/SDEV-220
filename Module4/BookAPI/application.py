from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///books.db"

db = SQLAlchemy(app)

class Book(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    book_name = db.Column(db.String(80), nullable=False)
    author = db.Column(db.String(80), nullable=False)
    publisher = db.Column(db.String(80), nullable=False)

@app.route("/books", methods=["GET"])
def get_books():
    books = Book.query.all()
    output = []

    for book in books:
        book_data = {
            "id": book.id,
            "book_name": book.book_name,
            "author": book.author,
            "publisher": book.publisher
        }
        output.append(book_data)

    return jsonify({"books": output})

@app.route("/books/<int:id>", methods=["GET"])
def get_book(id):
    book = db.get_or_404(Book, id)

    return jsonify({
        "id": book.id,
        "book_name": book.book_name,
        "author": book.author,
        "publisher": book.publisher
    })

@app.route("/books", methods=["POST"])
def add_book():
    book = Book(
        book_name=request.json["book_name"],
        author=request.json["author"],
        publisher=request.json["publisher"]
    )

    db.session.add(book)
    db.session.commit()

    return jsonify({"id": book.id})

@app.route("/books/<int:id>", methods=["DELETE"])
def delete_book(id):
    book = db.session.get(Book, id)

    if book is None:
        return jsonify({"error": "Book not found"}), 404

    db.session.delete(book)
    db.session.commit()

    return jsonify({"message": "Book deleted successfully"})

@app.route("/books/<int:id>", methods=["PUT"])
def update_book(id):
    book = db.get_or_404(Book, id)

    data = request.get_json()

    book.book_name = data["book_name"]
    book.author = data["author"]
    book.publisher = data["publisher"]

    db.session.commit()

    return jsonify({"message": "Book updated successfully"})
