# Levels

This file defines the six levels of Math 3.0. A level says who the reader is at the start of a volume, what the volume promises at the end, how the volume speaks and looks, how large it is, and what Lean checks. It is an attribute of the volume, separate from its code. The levels are ordered: elementary, middle, high, undergraduate, graduate, research.

## Summary

| Level | Usual age or stage | Reader at the start | Pages | Chapters | Lean target (D6) |
| --- | --- | --- | --- | --- | --- |
| elementary | 5 to 11, school years 1 to 5 | Can speak and listen; reads with an adult at first | 120 to 250 | 8 to 12 short | The rules the volume states, proved in a hidden layer; the reader does not see Lean |
| middle | 11 to 14, school years 6 to 8 | The elementary volumes | 200 to 320 | 8 to 12 | The rules and the facts with proofs; a few Lean boxes as "a computer checked this" |
| high | 14 to 18, school years 9 to 12 | The middle volumes | 250 to 400 | 8 to 12 | Every statement with a proof; Lean boxes from the volume with Euclidean proofs on |
| undergraduate | University years 1 to 4 (field `year`) | The high volumes, or the prerequisites named | 300 to 550 | 8 to 14 | Every statement with a full proof |
| graduate | Master's and the first years of a PhD | The undergraduate volumes in the area | 350 to 550 | 8 to 14 | Every statement stated; proofs where Mathlib has the tools |
| research | A PhD student entering a field, or a researcher from another field | The graduate volumes in the area | 300 to 500 | 8 to 12 | What Mathlib can state; the rest with a written reason |

The year field of an undergraduate volume says when a student usually reads it: 1 for the first year core (A1, A2, F1, N1, N2, D1, P1), 2 for the core of every degree (groups and rings, real analysis, complex analysis, topology, ODE), 3 and 4 for the subjects of the later years (measure, manifolds, Galois theory, algebraic topology, commutative algebra). Inside the undergraduate level, a prerequisite may not have a larger year than the volume.

## Design for each level

The writing standard ([writing.md](../../writing.md)) holds for every level. This table adds what changes.

| Part | elementary | middle | high | undergraduate | graduate | research |
| --- | --- | --- | --- | --- | --- | --- |
| Voice | Very short sentences, about 10 words; "you" and "we"; one new word on a page | Short sentences; the reason for each rule | Plain English of D13; proofs in words and symbols | D13 | D13, with the terms of the field | D13, with the terms of the field and the literature |
| Opening of a chapter | A story or a puzzle from daily life, with a large picture | A puzzle or a question from daily life | A question that the chapter answers | A motivating problem | The question of the field that the chapter serves | The open question and why it matters now |
| Figures | On almost every page; objects to count and to move; colour with a pattern too | One for each page or two | One for each 1000 words or more | One for each 1000 words | As the subject needs | As the subject needs |
| Worked examples | Many, step by step, with pictures | Many, with each step named | Several in each section | Several in each section | One or two in each section | Model cases |
| Check yourself | After each page spread: two or three questions, answers upside down on the same page | After each section, answers at the end of the chapter | After each section | Short questions after each section, answers at the end of the chapter | At the end of a section | None; exercises only |
| Exercises | 10 to 20 for each chapter, with all answers; games and hands-on tasks | 15 to 25, all answers | 15 to 25, solutions to ★ and ★★, hints to ★★★ | At least 15, as [writing.md](../../writing.md) | At least 12, with hints | Problems and projects from the literature, with sources |
| Proof | No formal proof; "why it works" with pictures | First proofs in words ("why is the sum of two even numbers even?") | Two-column and prose proofs, induction, contradiction | Full proofs | Full proofs or exact citations | Proofs, or the structure of a proof with its sources |
| Notes | "Did you know?" boxes with history and the world | The same | History and where the subject goes | History, where it goes, other books | The literature | The literature, open problems, and the state date |
| Lean | Not shown | "A computer checked this" boxes, rare | Lean boxes for a few theorems, with a reading guide | Lean boxes ([writing.md](../../writing.md), section 6) | Lean boxes where they help | Lean statements of the main theorems where they exist |
| For adults | A note for parents and teachers at the start of each chapter: the goal, the common errors, how to help | A note for teachers | A note for teachers | None | None | None |

## What makes a volume good for self-study

These hold at every level and are checked by the second reading ([quality.md](../../quality.md)).

1. **A reason to read.** Each volume starts with "Why read it", and each chapter with a question that the reader wants answered. The answer comes in the chapter.
2. **Clear goals and a clear end.** Goals at the start of each chapter, a summary at the end, and a milestone for the volume. The reader always knows how far they have come.
3. **Small steps.** One new idea at a time, each with an example first. No step that needs a teacher to explain it.
4. **Active learning.** Check-yourself questions with answers, worked examples to cover and redo, exercises on a ladder from easy to hard, and solutions to check the work.
5. **Spaced review.** Each chapter has a short review of the earlier ideas that it uses; each part of a volume ends with mixed exercises from all its chapters.
6. **Pictures that teach.** Each figure shows an idea, computed from the same numbers as the text (D11), and reads in grey.
7. **An attractive page.** A clean layout with room to breathe, colour with a purpose, a consistent design for definitions, theorems, examples, check-yourself questions and pitfalls, so that the reader finds each kind at a glance. The look of each level is set by sample pages before its first volume (15_first_milestones.md).
8. **The human side.** Short notes on the people who found the ideas and on where the ideas are used today.
9. **A path forward.** Each volume ends with "Where to go next": the volumes that it opens, with one sentence on each.
10. **Honest difficulty.** Hard parts are marked as hard, with a suggestion for a first reading ("on a first reading, skip the proof and come back after Chapter 6").
