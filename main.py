import os

# Small counts are the common case; cache their decimal strings.
SMALL = [str(i) for i in range(11)]


def encode(s):
    out = []
    append = out.append
    n = len(s)
    i = 0
    while i < n:
        c = s[i]
        j = i + 1
        while j < n and s[j] == c:
            j += 1
        run = j - i
        append(c)
        append(SMALL[run] if run < 11 else str(run))
        i = j
    return "".join(out)


def main():
    name = os.listdir("/input")[0]
    ident = name[:-3] if name.endswith(".in") else name
    with open("/input/" + name, "r", encoding="utf-8") as fh:
        text = fh.read()
    # Strip any line end (LF, CRLF or none) so it is never counted as a run.
    text = text.rstrip("\r\n")
    os.makedirs("/output", exist_ok=True)
    with open("/output/" + ident + ".out", "w", encoding="utf-8", newline="") as fh:
        fh.write(encode(text))
        fh.write("\n")


if __name__ == "__main__":
    main()
