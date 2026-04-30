import tkinter as tk
from tkinter import ttk, messagebox
import json
import os

DATA_FILE = "movies.json"

class MovieLibrary:
    def __init__(self, root):
        self.root = root
        self.root.title("Movie Library")

        self.movies = []

        # Form
        tk.Label(root, text="Название").grid(row=0, column=0)
        tk.Label(root, text="Жанр").grid(row=1, column=0)
        tk.Label(root, text="Год").grid(row=2, column=0)
        tk.Label(root, text="Рейтинг").grid(row=3, column=0)

        self.title_entry = tk.Entry(root)
        self.genre_entry = tk.Entry(root)
        self.year_entry = tk.Entry(root)
        self.rating_entry = tk.Entry(root)

        self.title_entry.grid(row=0, column=1)
        self.genre_entry.grid(row=1, column=1)
        self.year_entry.grid(row=2, column=1)
        self.rating_entry.grid(row=3, column=1)

        tk.Button(root, text="Добавить фильм", command=self.add_movie).grid(row=4, column=0, columnspan=2)

        # Filters
        tk.Label(root, text="Фильтр по жанру").grid(row=5, column=0)
        tk.Label(root, text="Фильтр по году").grid(row=6, column=0)

        self.filter_genre = tk.Entry(root)
        self.filter_year = tk.Entry(root)

        self.filter_genre.grid(row=5, column=1)
        self.filter_year.grid(row=6, column=1)

        tk.Button(root, text="Применить фильтр", command=self.apply_filter).grid(row=7, column=0, columnspan=2)

        # Table
        self.tree = ttk.Treeview(root, columns=("Title", "Genre", "Year", "Rating"), show="headings")
        for col in ("Title", "Genre", "Year", "Rating"):
            self.tree.heading(col, text=col)

        self.tree.grid(row=8, column=0, columnspan=2)

        # Buttons
        tk.Button(root, text="Сохранить", command=self.save_data).grid(row=9, column=0)
        tk.Button(root, text="Загрузить", command=self.load_data).grid(row=9, column=1)

    def validate(self, year, rating):
        if not year.isdigit():
            messagebox.showerror("Ошибка", "Год должен быть числом")
            return False
        try:
            rating = float(rating)
            if rating < 0 or rating > 10:
                raise ValueError
        except:
            messagebox.showerror("Ошибка", "Рейтинг должен быть от 0 до 10")
            return False
        return True

    def add_movie(self):
        title = self.title_entry.get()
        genre = self.genre_entry.get()
        year = self.year_entry.get()
        rating = self.rating_entry.get()

        if not self.validate(year, rating):
            return

        movie = {
            "title": title,
            "genre": genre,
            "year": int(year),
            "rating": float(rating)
        }

        self.movies.append(movie)
        self.update_table(self.movies)

    def update_table(self, movies):
        for row in self.tree.get_children():
            self.tree.delete(row)
        for m in movies:
            self.tree.insert("", "end", values=(m["title"], m["genre"], m["year"], m["rating"]))

    def apply_filter(self):
        genre = self.filter_genre.get().lower()
        year = self.filter_year.get()

        filtered = self.movies
        if genre:
            filtered = [m for m in filtered if genre in m["genre"].lower()]
        if year.isdigit():
            filtered = [m for m in filtered if m["year"] == int(year)]

        self.update_table(filtered)

    def save_data(self):
        with open(DATA_FILE, "w", encoding="utf-8") as f:
            json.dump(self.movies, f, ensure_ascii=False, indent=4)

    def load_data(self):
        if os.path.exists(DATA_FILE):
            with open(DATA_FILE, "r", encoding="utf-8") as f:
                self.movies = json.load(f)
                self.update_table(self.movies)

if __name__ == "__main__":
    root = tk.Tk()
    app = MovieLibrary(root)
    root.mainloop()
