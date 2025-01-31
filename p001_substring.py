import utils.session
def find_review(reviews, keyword):
    for review in reviews:
        if keyword in review:  # Checking for substring
            return review
    return "Not found"

# Test Cases
reviews1 = [
    "The product is amazing!",
    "I had a terrible experience.",
    "Super fast delivery and great packaging!",
    "Not worth the money."
]
print(find_review(reviews1, "fast"))  # Output: "Super fast delivery and great packaging!"
