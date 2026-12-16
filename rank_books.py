# Each book is a dict with title, rating (a float or None)
# and reviews (an int). rank_books(books) returns (rank,
# title) pairs: rating high to low, then reviews high to
# low, then title A to Z ignoring case. Books with the
# same rating and reviews share a rank and the next rank
# skips (1, 2, 2, 4). Unrated books come last with rank
# None, ordered by reviews then title. Return a new list;
# the input must not change. Watch out: a rating of 0.0 is
#  a real rating, None and numbers cannot be compared, and
#  reverse=True would also reverse the titles.
# TASKS
# •  Write sort_key(book) returning a tuple that starts with rating is None.
# •  Negate the numbers you want high to low; casefold() the title.
# •  Walk the sorted list with enumerate(start=1) and keep the previous (rating, reviews).
# •  Test ties, a 0.0 rating, the case-insensitive tie-break and an unchanged input.

books = [
    {"title": "Ubik", "rating": 4.5, "reviews": 120},
    {"title": "dune", "rating": 4.8, "reviews": 300},
    {"title": "Emma", "rating": 4.5, "reviews": 120},
    {"title": "Solaris", "rating": None, "reviews": 50},
    {"title": "Beloved", "rating": 4.5, "reviews": 90},
]


def sort_key(book):
    rating = book["rating"]
    return (
        rating is None,
        0 if rating is None else -rating,
        -book["reviews"],
        book["title"].casefold(),
    )  # add the other three items from the hint


def rank_books(books):
    result = []
    rank = 0
    previous = None
    for position, book in enumerate(sorted(books, key=sort_key), start=1):
        if book["rating"] is None:
            result.append((None, book["title"]))
        else:
            current = (book["rating"], book["reviews"])
            if current != previous:
                rank = position
                previous = current
            result.append((rank, book["title"]))

    return result


print(rank_books(books))

# Tests a 0.0 rating, the case-insensitive tie-break and an unchanged input
tests = [
    {"title": "b", "rating": 0.0, "reviews": 5},
    {"title": "A", "rating": 0.0, "reviews": 5},
    {"title": "C", "rating": None, "reviews": 5},
]
original = tests.copy()

print(rank_books(tests))  # expect [(1, 'A'), (1, 'b'), (None, 'C')]
print(tests == original)  # expect True
