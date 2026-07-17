CREATE TABLE books (
    id INTEGER PRIMARY KEY,
    title TEXT NOT NULL,
    year INTEGER NOT NULL,
    available INTEGER NOT NULL
);

INSERT INTO books (title, year, available) VALUES
    ('Algorithms', 2022, 1),
    ('Networks', 2020, 0),
    ('Databases', 2019, 1);

SELECT title FROM books
WHERE available = 1
ORDER BY year DESC;
