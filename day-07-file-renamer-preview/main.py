# Day 07: File Renamer Preview
import argparse
from pathlib import Path


def plan(folder, prefix):
    root = Path(folder)
    files = sorted(item for item in root.iterdir() if item.is_file())
    return [
        (item, root / ("%s_%02d%s" % (prefix, index, item.suffix.lower())))
        for index, item in enumerate(files, 1)
    ]


def preview(folder, prefix):
    return [(old.name, new.name) for old, new in plan(folder, prefix)]


def apply(folder, prefix):
    done = []
    for old, new in plan(folder, prefix):
        old.rename(new)
        done.append((old.name, new.name))
    return done


def demo():
    import tempfile

    with tempfile.TemporaryDirectory() as folder:
        for name in ("b.TXT", "a.txt"):
            (Path(folder) / name).write_text("x", encoding="utf-8")
        for old, new in preview(folder, "photo"):
            print(old, "->", new)


def main(argv=None):
    parser = argparse.ArgumentParser(description="Preview or apply file renames")
    parser.add_argument("--demo", action="store_true")
    parser.add_argument("--folder", default=".")
    parser.add_argument("--prefix", default="item")
    parser.add_argument("--apply", action="store_true")
    args = parser.parse_args(argv)

    if args.demo:
        demo()
        return 0
    changed = apply(args.folder, args.prefix) if args.apply else preview(args.folder, args.prefix)
    for old, new in changed:
        print(old, "->", new)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
