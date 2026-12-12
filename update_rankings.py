from html import unescape
from pathlib import Path
import json
import re

root = Path(".")
groups = [
    ("education", "K12 教辅", r"小学|初[一二三中]|高[一二三中考]|中考|小升初|[一二三四五六七八九1-9]年级|班主任|期中.*家长会", r"考研|雅思|四六级|托福|教资|幼儿园|小升初.*简历"),
    ("jobs", "职场求职", r"求职|招聘|校招|实习|简历|面试|选岗|岗位|职场", r"幼儿园|小升初|幼升小|小学|初中|高中|学术圈|博士|申博|1V1|一年解答|咨询服务|陪跑|代写"),
]
items = []
timestamps = set()
for file, category, include, exclude in groups:
    html = (root / (file + ".html")).read_text(encoding="utf-8")
    timestamps.add(re.search(r"更新时间(?:\s|<[^>]+>)*(\d{4}-\d\d-\d\d \d\d:\d\d:\d\d)", html)[1])
    selected = []
    for row in re.findall(r"<tr\b[^>]*>(.*?)</tr>", html, flags=re.S):
        cells = re.findall(r"<td\b([^>]*)>(.*?)</td>", row, flags=re.S)
        if len(cells) != 10:
            continue
        values = [unescape(re.sub(r"<[^>]*>", "", value)).strip() for _, value in cells]
        _, title, price, display, *other = values
        counter = re.search(r"data-v=['\"](\d+)['\"]", cells[3][0])
        if not counter or not re.fullmatch(r"≈?[\d,.]+(?:万)?", display):
            continue
        if not re.search(include, title) or re.search(exclude, title) or not re.fullmatch(r"\d+(?:\.\d+)?", price):
            continue
        sales = int(counter[1])
        if sales <= 0:
            continue
        selected.append(dict(title=title,category=category,price=float(price),sales=sales,salesDisplay=display))
    selected.sort(key=lambda item: -item["sales"])
    assert selected
    print(category, len(selected), [i["salesDisplay"] for i in selected[:10]])
    items.extend(selected[:10])
assert len(timestamps) == 1
timestamp = timestamps.pop()
data = dict(mode="source",source="公开榜单样本 · 异常及缺失销量未参与排名",metric="昨日动销",updatedAt=timestamp.replace(" ","T")+"+08:00",items=items)
site = root

target = site / "rankings.json"
previous = json.loads(target.read_text(encoding="utf-8"))
if data["updatedAt"] < previous["updatedAt"]:
    raise SystemExit("Source snapshot is older than the current snapshot")
target.write_text(json.dumps(data, ensure_ascii=False, indent=2)+"\n", encoding="utf-8")
