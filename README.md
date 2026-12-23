# sentence-boundary-detector

Split text into sentences with rules for what a plain `. ` split gets wrong: abbreviations, initials, decimals and ellipses, plus the check that a boundary is only real when what follows starts a new sentence.

## Layout

```
sentences/splitter.py   split, ABBREVIATIONS
tests/test_splitter.py  11 tests
demo.py                 the run below
```

## Run it

```
pip install -r requirements.txt
python demo.py
python -m pytest -q
```

## Real output

`python demo.py`:

```
paragraph: 272 characters
rule-based split: 8 sentences
naive split on '. ': 11 pieces

 1. Dr. Smith joined the team in 2019.
 2. She measured latency at 12.5 ms, which was fine.
 3. The report, e.g. the one from March, said otherwise!
 4. Why?
 5. Nobody knew...
 6. Then someone asked: "Is 3.14 the right constant?"
 7. Nobody answered.
 8. J. R. Tolkien would have written it differently.

pieces a naive split produces that are not sentences here:
  'Dr.'
  'Smith joined the team in 2019.'
  'The report, e.g.'
  'the one from March, said otherwise.'
  'Why.'
  'Then someone asked: "Is 3.14 the right constant." Nobody answered.'
  'J.'
  'R.'
  'Tolkien would have written it differently..'

edge cases:
  'Pi is 3.14 exactly.'        -> ['Pi is 3.14 exactly.']
  'Wait... what happened?'     -> ['Wait... what happened?']
  'One line only'              -> ['One line only']
  ''                           -> []
```

`python -m pytest -q`:

```
...........                                                              [100%]
11 passed in 0.01s
```

## What the numbers say

- A 272-character paragraph becomes 8 sentences. A naive split on `. ` produces 11 pieces, including `Dr.`, `e.g.`, `J.` and `R.`, and it merges `Nobody answered.` into the previous sentence.
- Decimals survive: `Pi is 3.14 exactly.` stays one sentence.
- An ellipsis only ends a sentence when a capital follows: `Wait... what happened?` stays together, while `Nobody knew... Then someone asked` splits.
- Text with no terminator comes back as a single sentence, and empty or whitespace-only input returns an empty list.

## Limits

- Rule-based, English. The abbreviation list is hand-written, so `Assoc.` or `Fig.` variants not on it will split a sentence in the wrong place.
- A real boundary followed by a lowercase word is treated as no boundary, so `Version 2.0 is out. see the notes.` stays one sentence. That is the price of not splitting on `e.g. the`.
- Line breaks alone do not split anything; only punctuation does.
- Quoted speech is kept with its sentence through trailing quote characters, but nested quotes and dialogue with attribution are beyond it.
- No model and no language support beyond Latin script.
