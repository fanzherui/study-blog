import unittest
from tempfile import TemporaryDirectory
from pathlib import Path
from check_content import check

class Rules(unittest.TestCase):
    def sample(self, title="Test", date="2026-12-14", tags="[Git]", body=""):
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root/"pic.png").touch()
            (root/"note.md").write_text(
                f"---\ntitle: {title}\ndate: {date}\ntags: {tags}\n---\n{body}",
                encoding="utf8")
            return "\n".join(check(root)[1])

    def test_title(self):
        self.assertIn("title",self.sample(title=""))

    def test_date(self):
        self.assertIn("date",self.sample(date="2026-02-30"))

    def test_tags(self):
        self.assertIn("tags",self.sample(tags="[]"))

    def test_yaml(self):
        self.assertIn("YAML",self.sample(title='"Test'))

    def test_links(self):
        for link in ["[[missing|文章]]","[文章](missing.md)","[[../drafts/missing]]"]:
            self.assertIn("找不到",self.sample(body=link))

    def test_attachments(self):
        for link in ["![[missing.png]]","![](missing.png)"]:
            self.assertIn("找不到",self.sample(body=link))

    def test_valid(self):
        self.assertEqual("",self.sample(body="[[note|筆記]] ![[pic.png]] ![](pic.png) "
            "[網站](https://example.org) \x60[[example]]\x60\n~~~\n[[example]]\n~~~"))

    def test_duplicate_names(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            text = "---\ntitle: T\ndate: 2026-12-14\ntags: [Git]\n---\n"
            for f in ["index.md", "a/index.md", "a/note.md"]:
                (root/f).parent.mkdir(exist_ok=True)
                (root/f).write_text(text, encoding="utf8")
            self.assertEqual([], check(root)[1])
            (root/"note.md").write_text(text, encoding="utf8")
            self.assertIn("檔名重複", "\n".join(check(root)[1]))

if __name__ == "__main__":
    unittest.main()
