"""Check an Urdu horror script. Usage: check_urdu.py script-urdu.md --minutes 15 --stories 2 [--wpm 170]"""
import argparse, re, sys

MARKS = re.compile(r"[\u064B-\u0652\u0670\u0610-\u061A]")
FEAR = re.compile(r"خوفناک|خوف|بھیانک|ڈراؤن|ڈر(?=\s|۔|،|$)|دہشت|لاش|خون|موت|بھوت|جن(?=\s|۔|،|$)|چڑیل|آسیب|چیخ|وحشت")
BOOKISH = ["بعد ازاں", "چنانچہ", "تاہم", "درحقیقت", "کے عالم میں", "ایک عجیب نظر دی", "ہوا پایا", "معنی نہیں رکھتا",
           "لہٰذا", "لہذا", "مزید برآں", "نتیجتاً", "بذات خود"]
WORN = ["رونگٹے کھڑے", "دل دہل", "خون جم", "پیروں تلے زمین", "پاؤں تلے زمین"]
INTRO = ["سبسکرائب", "لائک", "بیل آئیکون", "خوش آمدید", "اس ویڈیو میں"]


def words(t):
    return re.findall(r"[^\W_]+", MARKS.sub("", t).replace("\u200c", " "))


def sentences(t):
    return [s for s in re.split(r"[۔؟!\n]+", t) if words(s)]


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser()
    ap.add_argument("file")
    ap.add_argument("--minutes", type=float, required=True)
    ap.add_argument("--stories", type=int, required=True)
    ap.add_argument("--wpm", type=float, default=170)
    a = ap.parse_args()
    text = open(a.file, encoding="utf-8-sig").read()
    sec = re.findall(r"(?ms)^##\s*(Story\s*\d+|Closing)[^\n]*\n(.*?)(?=^##\s|\Z)", text)
    stories = [b for h, b in sec if h.startswith("Story")]
    closing = " ".join(b for h, b in sec if h == "Closing")
    warn, total = [], len(words(closing))
    if len(stories) != a.stories:
        warn.append(f"found {len(stories)} stories, need {a.stories}")
    for i, p in enumerate(stories, 1):
        w, s = words(p), sentences(p)
        if not w:
            warn.append(f"story {i} is empty")
            continue
        n, plain = len(w), MARKS.sub("", p)
        total += n
        size = [len(words(x)) for x in s]
        avg, long = n / len(s), sum(x > 24 for x in size)
        main_ = [words(x)[0] for x in s]
        me = sum(x == "میں" for x in main_) / len(s) * 100
        run = best = 0
        for x in s:
            run = run + 1 if words(x)[-1] in ("تھا", "تھی", "تھے") else 0
            best = max(best, run)
        fear = len(FEAR.findall(plain)) / n * 1000
        print(f"Story {i}: {n} words, {n / a.wpm:.1f} min | sentence {avg:.1f} | over 24 words: {long} | "
              f"starts with میں {me:.0f}% | longest run of تھا/تھی {best} | fear per 1000 {fear:.0f}")
        if not 6 <= avg <= 16:
            warn.append(f"story {i}: average sentence {avg:.1f} words (guide 6-16)")
        if long > len(s) * 0.05:
            warn.append(f"story {i}: {long} sentences over 24 words, hard to say in one breath")
        if me > 25:
            warn.append(f"story {i}: too many sentences start with میں")
        if best > 4:
            warn.append(f"story {i}: {best} sentences in a row end in تھا/تھی/تھے")
        if fear > 12:
            warn.append(f"story {i}: too many fear words, show the event instead")
        for b in BOOKISH:
            if b in plain:
                warn.append(f"story {i}: bookish or translated: {b}")
        for b in INTRO:
            if b in plain:
                warn.append(f"story {i}: channel talk inside the story: {b}")
    body = " ".join(stories) + closing
    worn = [b for b in WORN if b in MARKS.sub("", body)]
    if len(worn) > 1 or any(MARKS.sub("", body).count(b) > 1 for b in worn):
        warn.append("worn phrases used more than once: " + "، ".join(worn))
    for name, rx in (("Hindi letters", r"[\u0900-\u097F]+"), ("Latin letters", r"[A-Za-z]+"),
                     ("digits, write them as words", r"[0-9۰-۹٠-٩]+"), ("Arabic letters ي ك, use ی ک", r"[يك]")):
        hit = re.findall(rx, body)
        if hit:
            warn.append(f"{name}: {len(hit)} times, e.g. {hit[0]}")
    c = len(words(closing))
    if not c:
        warn.append("no '## Closing'")
    elif c > 75 or "ڈسکرپشن" not in closing:
        warn.append(f"closing: {c} words (guide 60), and it must point to the ڈسکرپشن")
    goal = a.minutes * a.wpm
    print(f"Closing: {c} words\nTotal: {total} words, {total / a.wpm:.1f} min, target {goal:.0f} words")
    if abs(total - goal) > goal * 0.1:
        warn.append(f"length is {(total - goal) / goal * 100:+.0f}% from target")
    print("\n".join("WARN " + x for x in warn) or "OK")
    return 1 if warn else 0


if __name__ == "__main__":
    sys.exit(main())
