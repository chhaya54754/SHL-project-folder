import json

with open("catalog.json", "r", encoding="utf-8") as f:
    assessments = json.load(f)


def search_assessments(query, top_k=5):

    query = query.lower()

    scored = []

    for item in assessments:

        text = (
            item["name"] + " " +
            item["description"]
        ).lower()

        score = 0

        for word in query.split():
            if word in text:
                score += 1

        scored.append((score, item))

    scored.sort(reverse=True, key=lambda x: x[0])

    return [item for score, item in scored[:top_k]]
