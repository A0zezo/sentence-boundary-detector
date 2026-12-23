"""Split a paragraph with the rules, and compare against a naive split on '. '."""
from sentences import split

paragraph = (
    "Dr. Smith joined the team in 2019. She measured latency at 12.5 ms, which was fine. "
    "The report, e.g. the one from March, said otherwise! Why? Nobody knew... "
    "Then someone asked: \"Is 3.14 the right constant?\" Nobody answered. "
    "J. R. Tolkien would have written it differently."
)

sentences = split(paragraph)
naive = [part.strip() + "." for part in paragraph.replace("!", ".").replace("?", ".").split(". ") if part.strip()]

print(f"paragraph: {len(paragraph)} characters")
print(f"rule-based split: {len(sentences)} sentences")
print(f"naive split on '. ': {len(naive)} pieces")
print()
for index, sentence in enumerate(sentences, start=1):
    print(f"{index:2}. {sentence}")

print()
print("pieces a naive split produces that are not sentences here:")
known = {sentence.strip('"\'. ') for sentence in sentences}
for piece in naive:
    if piece.strip('"\'. ') not in known:
        print(f"  {piece!r}")

print()
print("edge cases:")
for text in ("Pi is 3.14 exactly.", "Wait... what happened?", "One line only", ""):
    print(f"  {text!r:28} -> {split(text)}")
