import secrets
import string


def generate_secure_code(min_len=3, max_len=5):
    # Pool of uppercase, lowercase, and digits (62 characters)
    alphabet = string.ascii_letters

    # Cryptographically random length between 3 and 5
    length = min_len + secrets.randbelow(max_len - min_len + 1)

    # return "".join(secrets.choice(alphabet) for _ in range(length))

    code = ""
    for c in range(length):
        code = code + (secrets.choice(alphabet))
    return code
