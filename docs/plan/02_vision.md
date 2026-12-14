# Vision

## The promise

Math 3.0 is one handbook that a learner can follow from counting to the edge of current research, in one voice, with one notation, where each statement is checked by a machine and each idea has a picture where a picture helps.

A child who starts with the school shelf, with a parent, friends or by themselves, learns the mathematics of school as one connected story, with the reasons, and reaches precalculus ready for university. A learner who works through the first year volumes can read and write proofs, compute with matrices, derivatives, integrals, counts and probabilities, and knows why each method works. A learner who goes on through the core undergraduate shelf is ready for graduate study in any field of mathematics. A learner who goes on further reaches the subjects of current research, each with a clear path back to the first year.

## The reader

**The main reader** is a self-taught learner or a university student who wants more than the course gives. The reader has the end of school mathematics (or the school shelf), time and the will to do exercises. The reader learns by themselves, and also with others: a friend, a study group, a forum, the people they explain it to. The book gives them all they need to learn on their own, and the means to share what they learn. At the school levels, the main reader is a child with a parent at first, a teenager who studies by themselves or with friends, or an adult who wants to learn school mathematics again, properly; the placement guide of the school shelf tells each one where to start. Everything that the reader needs is in the book or in a volume that the book names.

**Other readers** that the book serves:

- A student who uses one volume as the text of a course, or as a second text beside the course.
- A parent who wants to teach their child at home, with a note for adults in each chapter.
- A teacher who wants exercises with solutions, figures to show in class, and a map of what comes before and after a subject.
- A mathematician from another field who wants the shortest path into a subject, with the prerequisites named.
- A user of Lean who wants to know what a Mathlib declaration means, with a human proof next to the formal one.
- A reader who uses a large language model and wants a source that is right, with exact statements that can be checked.

The book does not serve the reader who wants only formulas without reasons, or only a survey without proofs. It points such readers to the summaries at the end of each chapter.

## What Math 3.0 is not

- **Not a copy of Mathlib in prose.** Lean checks the book; it does not decide the order or the content. A chapter follows the order that teaches best, and the Lean source follows the chapter.
- **Not an encyclopedia.** Each volume is a course to read from start to end, with exercises. The index, the glossary and the concept graph give the reference functions.
- **Not a book on Lean.** The reader does not need to know Lean. Each volume has a short appendix that shows how to read a Lean statement; the formal statements are a help, not a prerequisite.
- **Not a history of mathematics.** Each chapter has short notes on who found what and when, with sources, but the history serves the mathematics.

## Principles

**P1. Examples first.** Each new idea starts with an example or a picture that the reader can compute by hand. The definition comes after the reader has seen why it is needed.

**P2. Complete proofs at the right level.** Each theorem in the text has a complete proof, or a reference to the volume and section where the proof is, or a clear statement that the proof is outside the book with a source. Levels 1 and 2 prove everything. Higher levels may cite a proof, but say so.

**P3. One concept, one home.** A concept is defined once, in its home, and recalled elsewhere with a reference (D5). The reader always knows where to look.

**P4. One notation.** The notation registry fixes one symbol for each idea across all volumes, and each volume prints its table of symbols. Where the literature has two conventions, the book uses one and names the other.

**P5. A machine checks what a machine can check.** Lean checks statements and proofs. The toolchain checks references, labels, prerequisites, notation, budgets and style. Humans read for meaning, flow and taste.

**P6. Pictures where they help.** Each figure is computed from the mathematics of the text. Linear algebra, calculus and geometry get many figures; logic and algebra get diagrams. Target: at least one figure for each 1000 words, with exceptions named in the volume plan.

**P7. Exercises are part of the text.** A volume is not done without its exercises on the ladder ★ to ★★★★, with solutions for ★ and ★★ and hints for ★★★. Some results of the text are left as exercises, and the text says so.

**P8. Modern and up to date.** Each volume ends its chapters with notes on where the subject goes now, with recent sources. The Frontiers shelf covers current research programs. The roadmap is reviewed each year.

**P9. Small steps, short volumes.** A volume aims at 300 to 550 pages (the budget of each volume is in the roadmap; roadmap/levels.md gives the range for each level, smaller at school). A subject that needs more becomes two volumes, as linear algebra does.

**P10. Built in public form from the start.** Each volume is a book in its own right from its first release: cover, front matter, chapters, apparatus, index, references. A reader can use a volume as soon as its milestone closes.

## The quality bar

A volume is ready to release when:

1. Each chapter follows the anatomy of [writing.md](../writing.md).
2. `mhb check` reports no faults: references, labels, concepts, notation, budgets, style, figures and the links to Lean.
3. Each formal statement at the school and undergraduate levels has a Lean declaration with a complete proof; at higher levels, each one has a declaration or a written reason.
4. Each chapter had a second reading against the checklist of [quality.md](../quality.md).
5. The exercises meet the counts of the volume plan, with solutions and hints.
6. The PDF and the EPUB build from a clean copy on a server, and the release notes list the measures of the volume.

The release v1.0.0 adds one more condition: a second reader, who did not write the volume, read each of the seven first year volumes and their issues are closed.

## How Math 3.0 compares

| Source | What it does well | What Math 3.0 adds |
| --- | --- | --- |
| Classic textbooks | Depth, tested order, exercises | One notation and one voice across all subjects, a machine check of statements, figures from computation, a map of all of mathematics |
| Lecture notes on the web | Free, current | Completeness, a fixed level, consistent prerequisites |
| Mathlib and its docs | Formal truth, very wide | A path to learn from, human proofs, examples and pictures |
| Encyclopedias (nLab, Wikipedia) | Breadth, fast look up | Order, proofs, exercises, a reader who is new to the subject |

## Success measures

- **Phase 1:** A1 and A2 released, each within its page budget, each formal statement in Lean with a proof, each chapter with at least 15 exercises.
- **Phase 2:** the seven first year volumes released, with one reading path from F1 that covers them all in an order that the concept graph accepts.
- **Phase 3:** v1.0.0, a public release with the second reading done.
- **After v1.0.0:** one undergraduate volume for each two to three months, the roadmap reviewed each year, and a count of open doubts that does not grow.
