import json
import os
import random
from tabulate import tabulate

DATA_FILE = "movies.json"


def main():
    items = read_data(DATA_FILE)

    while True:
        print("\nMy Movie & Series List")
        print("1 - Add new")
        print("2 - Show list")
        print("3 - Search")
        print("4 - Rate / mark as watched")
        print("5 - Stats & random pick")
        print("6 - Remove")
        print("7 - Quit")

        cmd = input("\nSelect: ").strip()

        if cmd == "1":
            title = input("Title: ").strip()
            if title == "":
                print("Title is required.")
                continue

            kind = input("Movie or Series? (m/s): ").strip().lower()
            if kind == "m" or kind == "movie":
                kind = "Movie"
            elif kind == "s" or kind == "series":
                kind = "Series"
            else:
                print("Type 'm' for movie or 's' for series.")
                continue

            genre = input("Genre: ").strip()
            if genre == "":
                genre = "-"

            seen = input("Already watched? (y/n): ").strip().lower()
            if seen == "y" or seen == "yes":
                done = True
                raw_score = input("Your score (1-10): ").strip()
                try:
                    score = check_score(raw_score)
                except ValueError as err:
                    print(err)
                    continue
            else:
                done = False
                score = None

            items.append({
                "title": title,
                "kind": kind,
                "genre": genre,
                "done": done,
                "score": score,
            })
            write_data(DATA_FILE, items)
            print("Saved.")

        elif cmd == "2":
            show_list(items)

        elif cmd == "3":
            q = input("Search title or genre: ")
            hits = search_list(items, q)
            show_list(hits)

        elif cmd == "4":
            name = input("Which title do you want to rate? ").strip().lower()
            updated = False
            for m in items:
                if m["title"].lower() == name:
                    raw_score = input("Score (1-10): ").strip()
                    try:
                        m["score"] = check_score(raw_score)
                    except ValueError as err:
                        print(err)
                        updated = True
                        break
                    m["done"] = True
                    write_data(DATA_FILE, items)
                    print(f"Updated {m['title']}.")
                    updated = True
                    break
            if not updated:
                print("Couldn't find that title.")

        elif cmd == "5":
            info = get_summary(items)
            print(f"\nTotal: {info['total']} (Watched: {info['watched']}, To watch: {info['unwatched']})")
            print(f"Average score: {info['avg']}")
            if info["best"]:
                print(f"Highest rated: {info['best']}")

            pick = suggest_movie(items)
            if pick:
                print(f"Random unwatched pick: {pick['title']} ({pick['kind']})")
            else:
                print("Nothing left on your unwatched list.")

        elif cmd == "6":
            name = input("Title to remove: ").strip().lower()
            kept = []
            removed = False
            for m in items:
                if m["title"].lower() == name and not removed:
                    removed = True
                else:
                    kept.append(m)
            if removed:
                items = kept
                write_data(DATA_FILE, items)
                print("Removed.")
            else:
                print("Not found.")

        elif cmd == "7":
            break
        else:
            print("Pick a number from 1 to 7.")


def check_score(raw):
    val = float(raw)
    if val < 1 or val > 10:
        raise ValueError("Score must be between 1 and 10.")
    return round(val, 1)


def search_list(items, query):
    q = query.strip().lower()
    if q == "":
        return []

    found = []
    for m in items:
        if q in m["title"].lower() or q in m["genre"].lower():
            found.append(m)
    return found


def get_summary(items):
    watched = 0
    unwatched = 0
    score_sum = 0.0
    rated_count = 0
    best_title = None
    best_score = -1

    for m in items:
        if m["done"]:
            watched += 1
            # skip items that don't have a score yet
            if m["score"] is not None:
                score_sum += m["score"]
                rated_count += 1
                if m["score"] > best_score:
                    best_score = m["score"]
                    best_title = m["title"]
        else:
            unwatched += 1

    if rated_count > 0:
        avg = round(score_sum / rated_count, 2)
    else:
        avg = 0.0

    return {
        "total": len(items),
        "watched": watched,
        "unwatched": unwatched,
        "avg": avg,
        "best": best_title,
    }


def suggest_movie(items):
    pool = []
    for m in items:
        if not m["done"]:
            pool.append(m)
    if len(pool) == 0:
        return None
    return random.choice(pool)


def read_data(path):
    if not os.path.exists(path):
        return []
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def write_data(path, items):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(items, f, indent=2)


def show_list(items):
    if len(items) == 0:
        print("\nList is empty.")
        return

    rows = []
    for m in items:
        status = "Watched" if m["done"] else "Plan to watch"
        score_text = str(m["score"]) if m["score"] is not None else "-"
        rows.append([m["title"], m["kind"], m["genre"], status, score_text])

    print()
    print(tabulate(rows, headers=["Title", "Type", "Genre", "Status", "Score"], tablefmt="simple"))


if __name__ == "__main__":
    main()
