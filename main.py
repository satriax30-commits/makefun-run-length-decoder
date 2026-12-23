import os

# One-byte runs for every byte value, and a translate table that turns
# a-z into spaces (digits stay), so the counts split out in C and the
# letters come out by deleting the digits, also in C.
_ONE = [bytes((i,)) for i in range(256)]
_SPACES = bytes(32 if 97 <= i <= 122 else i for i in range(256))
_DIGITS = b"0123456789"


def _main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = os.listdir(in_dir)[0]
    data = open(os.path.join(in_dir, name), "rb").read()
    if data.endswith(b"\n"):
        data = data[:-1]
    counts = data.translate(_SPACES).split()
    letters = data.translate(None, _DIGITS)
    out = bytearray()
    for letter, count in zip(letters, map(int, counts)):
        out += _ONE[letter] * count
    out += b"\n"
    open(os.path.join(out_dir, os.path.splitext(name)[0] + ".out"), "wb").write(out)


_main()
