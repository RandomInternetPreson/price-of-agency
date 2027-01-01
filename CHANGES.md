# What changed between drafts

Each published draft stays on Zenodo under its own number. This file says what the next one changed and why.

## After v0.51 was published, 31 December 2026

The credit for the short videos, in the README, the web edition and `design/videos.py`, now reads: Directed by Aaron Alai. Scripts: Claude (Anthropic), adapted from the book. Animation and narration: ChatGPT (OpenAI), with a synthetic voice. Nothing else changed, and the draft number is the same. The files in the Zenodo record of v0.51 keep the earlier wording until the next draft.

1 January 2027: a short video for Chapter 5, “She took every driving lesson. Why can't you tell?”, is linked from the README, the web edition and `design/videos.py`. The text of the book is the same, and so is the draft number.

## Draft v0.51, December 2026 (from v0.50, November 2026)

Three corrections, four passages reworded so that they read one way only, one check made independent of the machine it
runs on, and links to the short videos made from the book's stories. No theorem, proof or tag changed.

### Corrections

**1. The store experiment (Chapter 13 §2 and §2D).** v0.50 said that one national retailer "assigned twenty-eight stores
by lot". Twenty-five of the twenty-eight were assigned by lot. Three stores had run the pretest and stayed on the steadier
schedules, so sixteen of the nineteen steadier stores were drawn at random (Williams, Lambert, Kesavan and colleagues 2018,
p. 13; the report's own summary, p. 6, says nineteen were randomly assigned, and v0.50 followed the summary). Both sentences
now say twenty-five, and say *median* sales, which is the quantity the report gives as 7 percent. The results are as
printed before: median sales up 7 percent over thirty-five weeks, sales per hour of labor up 5 percent, 2.9 million dollars
of added revenue against about 31,000 of out-of-pocket cost.

**2. The wildcard (Chapter 11 §2, lesson five).** v0.50 said that in the shared-tutor town "each wildcard cuts the risk of
total failure about six-fold". The first wildcard cuts it about three-fold, and each one after it six- to seven-fold:

| Wildcards | Famine seasons in 100 | Cut from one fewer |
|---|---|---|
| 0 | 83.3 | |
| 1 | 25.4 | 3.3-fold |
| 2 | 4.47 | 5.7-fold |
| 3 | 0.69 | 6.5-fold |
| 4 | 0.10 | 6.7-fold |
| 5 | 0.015 | 6.8-fold |

Each wildcard multiplies the chance of an empty day by 0.525, and famine is three empty days running, so the cut tends to
1/0.525³ = 6.9 as the risk gets small. The first cut is smaller because a famine rate of 83 in 100 is near its ceiling.
The numbers are the ones `code/fishing_town_T13.py` has always printed; the sentence summarized them loosely.
`reproduce.py` now checks the sentence.

**3. The mistake-budget gate at two options (Chapter 5 §3).** v0.50 printed 0.936. The formula gives 0.93548, which prints
as 0.935. The check passed 0.936 because the script printed four places (0.9355) and the check rounded that a second time.
The script now prints five places.

### Reworded, with no change of claim

- **Chapter 2.** The three assumptions are numbered, and so are the three exits, and the second exit (many worlds) does
  not give up the second assumption as written: it gives up the single outcome that determinism takes for granted, and
  is itself deterministic. The sentence now says so.
- **Chapter 9, the caption of Figure 9.1.** The picture shows Vera in every district under both wirings; the model
  section says the flips "select only within the habit's cell". Both are right, and the caption now carries the sentence
  that joins them: all eight districts are open to her under both wirings, and under the first it is habit, not the
  flips, that settles which one she rides on a given morning.
- **Part V, the opening paragraph.** "Where nobody can check an answer" stood two sentences before "a ruler in
  everyone's hands". It now reads "where nobody can yet check an answer".
- **Chapter 13, the manager's defense.** "It was not priced in … It was not even paying" now names its subject:
  "The instability was not priced in … The instability was not even paying."

### The check

**The certified floors of Chapter 6 §5 are now checked without a search.** `code/frontier_polytope_attack.py` finds its
points with a local optimizer, and which optimum each start reaches depends on the machine and on the version of the
numerical library. Run with SciPy 1.16, 1.17 or 1.18, four of its seven floors come out differently in the second decimal
from the run the book was printed from (0.850 where the book prints 0.86, 0.707 for 0.70, 0.364 for 0.37, 0.305 for 0.29),
and `python reproduce.py --all` reported four mismatches. Each of those points is a floor and none contradicts the book,
but a check whose answer depends on the machine is not a check. `code/frontier_certified_policies.py` now keeps one
strategy for each printed point (`code/results/frontier_certified_policies.npy`) and measures it by arithmetic alone, so
it prints the same numbers everywhere: 1.0000, 0.8583, 0.7070, 0.5273, 0.3723, 0.3453, 0.2939 against the book's
"at least" 1.00, 0.86, 0.70, 0.53, 0.37, 0.35, 0.29. `reproduce.py` checks the sentence against those in its default
mode; `--all` still repeats the search and reports whether it lands within 0.02 of each floor. The book's sentence is
unchanged, and Chapter 6 §6 lists the new script. The report's first line now records the versions of numpy and scipy.

### Around the book

- The web edition names the short videos made from a chapter's story under the chapter's title (`design/videos.py` is
  the list), and the README has the same list as a table. The page still loads nothing from the network; a link is
  followed only when the reader chooses it.
- The DOI printed in the book, the README and the citation file is now the one for every draft
  (10.5281/zenodo.24599087), which always opens the newest. v0.50 alone remains at 10.5281/zenodo.24599088.
- `design/build_web.py` copies each drawing beside its wrapper before compiling it, because some TeX installations
  refuse to read a file by its full path. The pictures are unchanged, byte for byte.
- `docs/THEOREMS_v1.md` carries the two corrections above in its own entries, dated.
