import os

LINE = (
    "Nine years soaking up your drool, sweat and 3 a.m. punches, and my "
    "thank-you was the cat having five kittens on me while you filmed it "
    "for the family chat."
)


def main():
    # Gate: one UTF-8 line of 1-160 characters, not only whitespace.
    if not 1 <= len(LINE) <= 160 or not LINE.strip() or "\n" in LINE:
        raise ValueError("entry line outside the 1-160 character gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Explicit 0644: the default mode follows the umask (seen 0660 here),
    # and a judge-unreadable output file can be rejected unjudged.
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        os.fchmod(fd, 0o644)
        os.write(fd, (LINE + "\n").encode("utf-8"))
    finally:
        os.close(fd)


if __name__ == "__main__":
    main()
