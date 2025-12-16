"""
Base62 encoding utility for generating short codes from integer IDs.
We use ID-based encoding because it's deterministic, collision-free by design,
and produces short strings for small integers.
"""

ALPHABET = "0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"
BASE = len(ALPHABET)

def encode(num: int) -> str:
    """Encode a positive integer into a Base62 string."""
    if num == 0:
        return ALPHABET[0]
    
    arr = []
    while num:
        num, rem = divmod(num, BASE)
        arr.append(ALPHABET[rem])
    
    arr.reverse()
    return "".join(arr)

def decode(string: str) -> int:
    """Decode a Base62 string into an integer."""
    num = 0
    for char in string:
        num = num * BASE + ALPHABET.index(char)
    return num
