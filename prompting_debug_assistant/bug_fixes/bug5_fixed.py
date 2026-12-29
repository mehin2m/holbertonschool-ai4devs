def highest_score(scores_text):
    """Return the highest score from a comma-separated string."""
    scores = [int(s) for s in scores_text.split(",")]
    best = scores[0]
    for score in scores:
        if score > best:
            best = score
    return best

if __name__ == "__main__":
    print(highest_score("3,7,5"))
    print(highest_score("9,10,2"))
