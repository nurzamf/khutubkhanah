# Khutubkhanah

A minimal personal reading library. books.json is the data. Editing it on github.com rebuilds the page with build.py and template.html, and GitHub Pages publishes it.

Files: books.json, template.html, build.py, .github/workflows/build.yml

## Adding thoughts and quotes

Inside any book in books.json, add:

    "notes": [{"date": "2027-01-04", "text": "What I thought today."}],
    "quotes": [{"text": "A line I liked.", "page": 12}]

Notes show newest first with their date. Keep them when a book moves from "reading" to "read".
