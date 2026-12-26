print("RUNNING FILE")
from flask import Flask, render_template, request, redirect

app = Flask(__name__)

books = [
    {
        "title": "Python Basics",
        "author": "David Amos",
        "genre": "Computer Science",
        "location": "Shelf A1",
        "status": "Available",
        "borrower": ""
    },
    {
        "title": "Introduction to business system",
        "author": "Dr. B Rasina Begum",
        "genre": "MBA",
        "location": "Shelf B2",
        "status": "Borrowed",
        "borrower": "Smith"
    }
]

@app.route('/')
def home():
    search = request.args.get('search', '').strip().lower()
    genre = request.args.get('genre', 'all')

    filtered_books = books
    if search:
        filtered_books = [
            book for book in filtered_books
            if search in book['title'].lower()
            or search in book['author'].lower()
            or search in book['genre'].lower()
            or search in book['location'].lower()
        ]
    if genre and genre != 'all':
        filtered_books = [book for book in filtered_books if book['genre'] == genre]

    return render_template("index.html", books=filtered_books, search=search, genre=genre)

@app.route('/add', methods=['POST'])
def add():
    books.append({
        "title": request.form['title'],
        "author": request.form['author'],
        "genre": request.form['genre'],
        "location": request.form['location'],
        "status": "Available",
        "borrower": ""
    })
    return redirect('/')

@app.route('/borrow_book/<int:index>', methods=['POST'])
def borrow_book(index):
    if 0 <= index < len(books):
        book = books[index]
        if book['status'] == 'Available':
            borrower_name = request.form.get('borrower', '').strip()
            book['status'] = 'Borrowed'
            book['borrower'] = borrower_name if borrower_name else 'Unknown Borrower'
    return redirect('/')

@app.route('/return_book/<int:index>')
def return_book(index):
    if 0 <= index < len(books):
        book = books[index]
        book['status'] = 'Available'
        book['borrower'] = ''
    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True)

    