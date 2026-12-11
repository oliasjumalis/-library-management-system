from flask import Flask, render_template, request, redirect
from models import db, Book

app = Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///library.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)

with app.app_context():
    db.create_all()

@app.route("/")
def home():

    total_books = Book.query.count()

    borrowed_books = Book.query.filter_by(
        status="Borrowed"
    ).count()

    available_books = Book.query.filter_by(
        status="Available"
    ).count()

    return render_template(
        "index.html",
        total_books=total_books,
        borrowed_books=borrowed_books,
        available_books=available_books
    )

@app.route("/books")
def view_books():

    search = request.args.get("search")
    category = request.args.get("category")

    query = Book.query

    if search:
        query = query.filter(
            Book.title.contains(search)
        )

    if category:
        query = query.filter_by(
            category=category
        )

    books = query.all()

    return render_template(
        "books.html",
        books=books
    )

@app.route("/add-book", methods=["GET", "POST"])
def add_book():

    if request.method == "POST":

        new_book = Book(
            title=request.form["title"],
            author=request.form["author"],
            isbn=request.form["isbn"],
            status=request.form["status"],
            category=request.form["category"]
        )

        db.session.add(new_book)
        db.session.commit()

        return redirect("/books")

    return render_template("add_book.html")

@app.route("/edit-book/<int:id>", methods=["GET", "POST"])
def edit_book(id):

    book = Book.query.get_or_404(id)

    if request.method == "POST":

        book.title = request.form["title"]
        book.author = request.form["author"]
        book.isbn = request.form["isbn"]
        book.status = request.form["status"]
        book.category = request.form["category"]

        db.session.commit()

        return redirect("/books")

    return render_template(
        "edit_book.html",
        book=book
    )

@app.route("/delete-book/<int:id>")
def delete_book(id):

    book = Book.query.get_or_404(id)

    db.session.delete(book)
    db.session.commit()

    return redirect("/books")
import os

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
