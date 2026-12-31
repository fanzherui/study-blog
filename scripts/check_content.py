from datetime import date
from pathlib import Path, PurePosixPath
import posixpath
import re
import sys
from urllib.parse import unquote
import yaml
from markdown_it import MarkdownIt

md = MarkdownIt()

# Preserve date strings so even impossible dates reach our field validator.
class FrontMatterLoader(yaml.SafeLoader):
    pass

FrontMatterLoader.add_constructor("tag:yaml.org,2002:timestamp",
                                  yaml.SafeLoader.construct_scalar)

def check(root):
    files = {p.relative_to(root).as_posix() for p in root.rglob("*")
             if p.is_file() and p.resolve().is_relative_to(root.resolve())}
    pages = sorted(f for f in files if f.endswith(".md"))
    errors = []
    if not pages:
        errors.append("content 未找到 Markdown")
    names = {}
    for f in pages:
        name = PurePosixPath(f).stem.casefold()
        if name == "index":  # each folder may have its own landing page
            name = f.casefold()
        if name in names:
            errors.append(f"{f} 和 {names[name]} 文章檔名重複")
        names[name] = f
    for f in pages:
        def fail(msg):
            errors.append(f"{f}  {msg}")

        def link(raw, wiki=False):
            path = unquote(re.split(r"[?#]", raw, maxsplit=1)[0])
            if not path or re.match(r"^(?:[a-zA-Z][\w+.-]*:|//)", path):
                return
            rel = posixpath.normpath(posixpath.join(posixpath.dirname(f), path)).lstrip("/")
            if rel == "tags" and path.endswith("/"):
                return
            candidates = {rel}
            if wiki and not path.startswith("."):
                candidates.add(posixpath.normpath(path.lstrip("/")))
                if "/" not in path:
                    candidates.update(x for x in files if posixpath.basename(x) in (path, path+".md"))
            hits = {x for c in candidates for x in (c, c+".md", c+"/index.md") if x in files}
            if not hits:
                fail("找不到文章或附件  " + path)
            elif len(hits)>1:
                fail("連結不唯一  " + path)

        text = (root/f).read_text(encoding="utf-8-sig")
        front = re.match(r"^---[ \t]*\n(.*?)^---[ \t]*(?:\n|$)", text, re.S|re.M)
        if not front:
            fail("缺少 YAML 或分隔線")
            continue
        try:
            data = yaml.load(front[1], Loader=FrontMatterLoader)
        except yaml.YAMLError as e:
            fail("YAML 解析失敗  " + str(e).splitlines()[0])
            continue
        if not isinstance(data, dict):
            fail("YAML 必須是欄位對照表")
            continue
        def valid(s):
            return isinstance(s, str) and bool(s.strip())
        if not valid(data.get("title")):
            fail("title 需要非空白標題")
        try:
            d = str(data.get("date"))
            if date.fromisoformat(d).isoformat() != d:
                raise ValueError
        except ValueError:
            fail("date 需要有效日期 YYYY-MM-DD")
        tags = data.get("tags")
        if not isinstance(tags,list) or not tags or not all(map(valid,tags)):
            fail("tags 需要至少一個非空白文字標籤")
        for block in md.parse(text[front.end():]):
            for token in block.children or []:
                if token.type == "text":
                    for target in re.findall(r"\[\[([^\]\n]+)\]\]", token.content):
                        link(target.split("|")[0].strip(), True)
                elif token.type in ("link_open", "image"):
                    link(token.attrGet("href" if token.type=="link_open" else "src"))
    return pages, errors

if __name__ == "__main__":
    pages, errors = check(Path("content"))
    print("檢查 content/  •  YAML / title / date / tags / 內部連結 / 附件")
    for line in errors or pages:
        print(("FAIL  " if errors else "PASS  ") + line)
    print(f"共 {len(pages)} 份 Markdown，{len(errors)} 個問題")
    sys.exit(int(bool(errors)))
