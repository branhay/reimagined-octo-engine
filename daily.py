import json, os, datetime, urllib.request

SOL = "solutions"
QUERY = ("query { activeDailyCodingChallengeQuestion { date link "
         "question { questionFrontendId title difficulty topicTags { name } } } }")

def fetch():
    req = urllib.request.Request(
        "https://leetcode.com/graphql",
        data=json.dumps({"query": QUERY}).encode(),
        headers={"Content-Type": "application/json",
                 "User-Agent": "Mozilla/5.0",
                 "Referer": "https://leetcode.com"})
    with urllib.request.urlopen(req, timeout=20) as r:
        return json.load(r)["data"]["activeDailyCodingChallengeQuestion"]

def add_today():
    d = fetch()
    q = d["question"]
    link = "https://leetcode.com" + d["link"]
    slug = d["link"].strip("/").split("/")[-1]
    path = f"{SOL}/{d['date']}-{q['questionFrontendId']}-{slug}.py"
    if os.path.exists(path):
        return
    tags = ", ".join(t["name"] for t in q["topicTags"])
    with open(path, "w") as f:
        f.write(f'"""\nTitle: {q["questionFrontendId"]}. {q["title"]}\n'
                f'Difficulty: {q["difficulty"]}\nTopics: {tags}\n'
                f'Link: {link}\nStatus: TODO\n"""\n\n\n'
                'class Solution(object):\n    pass\n')

def build_readme():
    rows, solved = [], 0
    files = sorted(os.listdir(SOL), reverse=True)
    for name in files:
        meta = {}
        with open(os.path.join(SOL, name)) as f:
            for line in f:
                k, sep, v = line.partition(":")
                if sep and k in ("Title", "Difficulty", "Link", "Status"):
                    meta[k] = v.strip()
        solved += meta.get("Status") == "Solved"
        rows.append(f"| {name[:10]} | [{meta.get('Title', '?')}]({meta.get('Link', '')}) "
                    f"| {meta.get('Difficulty', '')} | {meta.get('Status', 'TODO')} "
                    f"| [code]({SOL}/{name}) |")
    with open("README.md", "w") as f:
        f.write("# LeetCode Daily\n\nDaily problem log in Python. "
                f"Solved: **{solved}/{len(files)}**\n\n"
                "| Date | Problem | Difficulty | Status | Code |\n"
                "|---|---|---|---|---|\n" + "\n".join(rows) + "\n")

if __name__ == "__main__":
    os.makedirs(SOL, exist_ok=True)
    try:
        add_today()
    except Exception as e:
        print("fetch failed:", e)
        with open("run.log", "a") as f:
            now = datetime.datetime.now(datetime.timezone.utc)
            f.write(f"{now:%F %T} fetch failed\n")
    build_readme()
