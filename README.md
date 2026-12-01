# My Movie & Series List

A small command-line app for keeping track of movies and series I've watched or want to watch, with my own ratings from 1 to 10.

Built as my final project for **Harvard's CS50P: Introduction to Programming with Python**.

## Why

Friends keep recommending shows and I keep forgetting the names. I wanted something I could open straight from the terminal, with no browser and no spreadsheet.

## Features

- Add movies and series with type, genre, watched status and score
- Show the whole list as a formatted table
- Search by title or genre (case-insensitive, partial match)
- Mark a title as watched and rate it
- Remove a title
- Stats: total, watched / unwatched counts, average score and highest-rated title
- Random pick from the unwatched list for nights when I can't decide
- Data is saved to a local JSON file, so the list persists between runs

## Getting started

Requires Python 3.

```bash
git clone https://github.com/Mersbyte/movie-series-list.git
cd movie-series-list
pip install -r requirements.txt
python project.py
```

If `movies.json` doesn't exist yet, the app starts with an empty list and creates the file when you add your first title.

## Running the tests

```bash
pip install pytest
pytest test_project.py
```

## Project structure

| File | Purpose |
|------|---------|
| `project.py` | Main menu loop and all program logic |
| `test_project.py` | Unit tests written with pytest |
| `movies.json` | Sample data file |
| `requirements.txt` | External dependency (`tabulate`) |

The core logic lives in plain top-level functions so they are easy to test:

- `check_score` validates that a rating is a number between 1 and 10 and rounds it to one decimal
- `search_list` does a case-insensitive partial match on titles and genres
- `get_summary` counts watched and unwatched titles, calculates the average rating and finds the highest-rated title
- `suggest_movie` returns a random unwatched title, or `None` if everything has been watched

The tests cover normal inputs as well as edge cases: empty lists, blank search queries, out-of-range or non-numeric scores, and a list where everything is already watched.

## Design decisions

**JSON instead of CSV.** I first planned to use CSV, like in some of the CS50P problem sets, but dropped it quickly. CSV turns everything into strings, so every load meant converting watched/unwatched back to booleans and deciding whether a missing score meant `None` or `0`. JSON keeps booleans, floats and `None` as they are, which made `get_summary` much cleaner.

**No external API.** I considered using the OMDb API to fill in genres automatically, but skipped it so the program works offline and doesn't need an API key.

## Possible improvements

- Fetch genres and release years automatically from an online movie database (optional, with an API key)
- Sort and filter the list by score, genre or watched status
- Rebuild it as a REST API with a database backend

## Tech

Python · pytest · tabulate · JSON
