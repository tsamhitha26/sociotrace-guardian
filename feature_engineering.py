import re

def extract_features(github_data, platforms_found=1):
    email_exposed = 1 if github_data.get("email") else 0
    location_exposed = 1 if github_data.get("location") else 0
    employer_exposed = 1 if github_data.get("company") else 0

    bio = github_data.get("bio") or ""

    sensitivity_keywords = ["gmail", "contact", "call", "dm", "phone", "whatsapp"]
    bio_sensitivity_score = sum(
        1 for word in sensitivity_keywords if word in bio.lower()
    )

    # Username reuse score (simulated)
    username_reuse_score = min(platforms_found / 5, 1)

    # Account density score
    account_density = github_data.get("followers", 0) / 100

    return {
        "num_platforms_found": platforms_found,
        "email_exposed": email_exposed,
        "location_exposed": location_exposed,
        "employer_exposed": employer_exposed,
        "bio_sensitivity_score": bio_sensitivity_score,
        "username_reuse_score": username_reuse_score,
        "account_density": account_density
    }