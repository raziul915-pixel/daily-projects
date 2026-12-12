# Day 11: Contact Book
import argparse
import json
from pathlib import Path


class ContactBook:
    def __init__(self, path="contacts.json"):
        self.path = Path(path)
        self.data = self._load()

    def _load(self):
        if not self.path.exists():
            return {}
        return json.loads(self.path.read_text(encoding="utf-8"))

    def save(self):
        self.path.write_text(
            json.dumps(self.data, indent=2, sort_keys=True), encoding="utf-8"
        )

    def add(self, name, phone):
        self.data[name] = phone
        self.save()

    def find(self, name):
        return self.data.get(name)

    def remove(self, name):
        if name not in self.data:
            return False
        del self.data[name]
        self.save()
        return True

    def all(self):
        return sorted(self.data.items())


def demo():
    import tempfile

    with tempfile.TemporaryDirectory() as folder:
        book = ContactBook(Path(folder) / "contacts.json")
        book.add("Ada", "111")
        book.add("Bob", "222")
        print(book.all())
        print("found:", book.find("Ada"))
        print("removed:", book.remove("Bob"))


def main(argv=None):
    parser = argparse.ArgumentParser(description="A tiny contact book")
    parser.add_argument("--demo", action="store_true")
    args = parser.parse_args(argv)

    if args.demo:
        demo()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
