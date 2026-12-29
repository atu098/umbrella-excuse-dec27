"""Umbrella excuse entry: one sentence, 200 characters or fewer.

Draft notes:
1. The brief wants the umbrella speaking for itself, shamelessly.
2. A generic storm joke loses; the excuse needs an everyday grievance.
3. Hundreds of drizzles survived is the setup the title hands me.
4. Drying upside-down in a bathtub is specific and faintly humiliating.
5. That detail makes the umbrella sound like an unpaid household worker.
6. A strike premise turns breakage into a deliberate, petty decision.
7. Ribs voting gives the mechanism a tiny committee, which is funny.
8. The gust must arrive at a bad moment, not in an empty street.
9. Outside a 9am meeting raises the stakes for the owner, not the umbrella.
10. The umbrella should sound almost reasonable for half a second.
11. Labour language (strike, voted, walk out) supplies that false logic.
12. Ending on the walkout keeps the punchline last, with nothing after it.
13. Avoid abbreviations with full stops so it reads as one sentence.
14. No title, no list, no explanation after the sentence itself.
15. Keep well under 200 characters so the gate never becomes the story.
16. First person keeps the excuse shameless rather than narrated.
17. Cut any second detail; bathtub plus gust plus meeting is enough.
"""

import os

ENTRY = (
    "I'm not broken, I'm on strike: after a hundred drizzles drying "
    "upside-down in your bathtub, that gust outside your 9am meeting "
    "was when my ribs finally voted to walk out without notice."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY.strip()
    assert 1 <= len(text) <= 200, len(text)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
