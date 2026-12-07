from flask import Flask, render_template, request, redirect

app = Flask(__name__)

books = [
    {"title": "Clean Code", "author": "Robert Martin", "isbn": "1001"},
    {"title": "Python Crash Course", "author": "Eric Matthes", "isbn": "1002"}
]

@app.route("/")
def home():
    total_books = len(books)
    return render_template("index.html", total_books=total_books)

@app.route("/books")
def view_books():
    return render_template("books.html", books=books)

@app.route("/add-book", methods=["GET", "POST"])
def add_book():
    if request.method == "POST":
        books.append({
            "title": request.form["title"],
            "author": request.form["author"],
            "isbn": request.form["isbn"]
        })
        return redirect("/books")
    return render_template("add_book.html")

@app.route("/edit-book/<int:index>", methods=["GET", "POST"])
def edit_book(index):

    if request.method == "POST":
        books[index]["title"] = request.form["title"]
        books[index]["author"] = request.form["author"]
        books[index]["isbn"] = request.form["isbn"]

        return redirect("/books")

    return render_template("edit_book.html", book=books[index])

@app.route("/delete-book/<int:index>")
def delete_book(index):
    if 0 <= index < len(books):
        books.pop(index)
    return redirect("/books")

if __name__ == "__main__":
    app.run(debug=True)