import hashlib


def generate_hash(text, algorithm="sha256"):
    algorithms = {
        "sha256": hashlib.sha256,
        "sha512": hashlib.sha512
    }

    if algorithm not in algorithms:
        raise ValueError("Unsupported hashing algorithm")

    return algorithms[algorithm](
        text.encode("utf-8")
    ).hexdigest()
