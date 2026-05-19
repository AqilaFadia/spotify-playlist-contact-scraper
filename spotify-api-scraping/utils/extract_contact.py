import re


def extract_contact_info(text: str):
    if not text:
        return None

    # EMAIL REGEX
    email_pattern = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"
    emails = re.findall(email_pattern, text)

    # remove emails first to avoid capturing email usernames as IG handles
    text_cleaned = re.sub(email_pattern, " ", text)

    # INSTAGRAM HANDLE REGEX
    ig_raw_pattern = r"(?<!\w)@([a-zA-Z0-9_]{2,30})"
    ig_raw_matches = re.findall(ig_raw_pattern, text_cleaned)

    bad_keywords = {"email", "contact", "gmail", "yahoo", "hotmail", "emai", "dm"}

    instagrams = []
    for handle in ig_raw_matches:
        h = handle.lower()

        # reject handles containing suspicious keywords
        if any(bad in h for bad in bad_keywords):
            continue

        instagrams.append(f"@{handle}")

    # also detect instagram profile links
    ig_link_pattern = r"(?:https?:\/\/)?(?:www\.)?instagram\.com\/([a-zA-Z0-9_.]{2,30})"
    ig_links = re.findall(ig_link_pattern, text_cleaned)

    for username in ig_links:
        if username.lower() not in {"p", "reel", "explore"}:
            instagrams.append(f"@{username}")

    # remove duplicates
    emails = sorted(set(emails))
    instagrams = sorted(set(instagrams))

    # return None if nothing found
    if not emails and not instagrams:
        return None

    return {
        "emails": emails,
        "instagrams": instagrams
    }

