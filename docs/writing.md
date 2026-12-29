# The writing standard

This file is the standard for the text of Math 3.0. Each writer, human or agent, reads it before a chapter. `mhb check` enforces the parts that a program can check; the second reading ([quality.md](quality.md)) checks the rest. Codes such as D9 name the decisions in [plan/00_README.md](plan/00_README.md); E1 to E7 are in [plan/17_execution.md](plan/17_execution.md).

## 1. The voice

- **Plain English in the style of ASD-STE100.** Short sentences: at most 25 words in a procedure, at most 30 in a description. One idea for each sentence. One meaning for each word. The active voice where a person or a thing acts.
- **The reader is "you"; the author is "we".** "We prove the theorem by induction." "You can check that $A^2 = I$." Never "the reader" in the text.
- **Present tense** for mathematics. "The kernel is a subspace", not "the kernel will be a subspace".
- **No hype and no apology.** No "beautiful", "elegant", "powerful", "simply", "clearly", "obviously", "trivially", "it is easy to see". If a step is short, show it; if it is long, say "this takes some work" and do it.
- **No dashes.** No em dash (U+2014) and no en dash (U+2013). Ranges use "to": "pages 3 to 7", "$i = 1$ to $n$". A pause uses a comma, a colon, a full stop or brackets. The hyphen of compound words is allowed ("row-reduced" is still better as "reduced").
- **No line break inside a paragraph.** One paragraph is one line in the source. No page breaks.
- **Names of theorems are plain.** "The rank theorem" or "rank-nullity" is not a title for a whole section; the section title says what the section does: "Rank and nullity".

## 2. The banned list

`mhb check` fails on these words and phrases in content/ (case-insensitive, whole words); a word banned only in one sense, marked "(as ...)" below, is a warning (W006) for the second reading. The list lives in `style/banned.yaml`, with a reason and a replacement for each entry.

| Group | Words and phrases |
| --- | --- |
| Hype | beautiful, elegant, powerful, remarkable, striking, stunning, profound, deep (as praise; a deep leaf of a tree is allowed), magic, magical, amazing, crucial, vital, pivotal (a pivotal category, a pivotal structure and a pivotal coordinate are allowed), key idea, key step, key point, key fact, key insight, key result, key observation, key property, key role, key lemma, key tool, key ingredient, key concept, key feature (and their plurals; a key of a dictionary, a sort or a cipher is allowed), robust (outside its technical sense; the relatively robust representations of numerical linear algebra are allowed), seamless |
| False ease | clearly, obviously, trivially, simply, just (as "only easy"), of course, it is easy to see, it is straightforward, the reader can easily verify, needless to say |
| AI style | delve, dive into, deep dive, unpack, unlock, leverage, harness, journey, landscape, realm, tapestry, navigate (outside graphs), embark, foster, underscore, showcase, intricate, nuanced, multifaceted, holistic, synergy, testament, in today's world, it is worth noting, it is important to note, let us explore, in this section we will explore |
| Filler | basically, essentially, actually, really, very (a very ample divisor is allowed), quite, in order to (use "to"), due to the fact that (use "because"), at this point in time, a number of (use "some" or the number) |
| Vague time | currently, recently, nowadays (use a year: "in 2024") |
| Audience | alone, without a teacher, no teacher (the reader learns with others) |
| Forbidden marks | em dash, en dash, the ellipsis character (use `\dots` in math or three full stops in quotes) |

The list can grow by a pull request that changes `style/banned.yaml` and this table together.

## 3. The chapter

Each chapter has the same anatomy. The toolchain checks the order of the parts and the presence of each.

1. **Opening figure.** A figure that shows the main idea of the chapter, with a caption of two or three sentences.
2. **Goals.** Three to six things that the reader can do after the chapter, each starting with a verb: "compute", "prove", "decide", "explain".
3. **Prerequisites.** The concepts from earlier chapters and volumes, as references to their homes. Generated from the concept graph and checked against it; the writer may add a sentence.
4. **Sections.** Each section builds one idea, in this order where it applies:
   1. a motivating example or picture, computed by hand;
   2. the definition, with the term in bold at its home;
   3. more examples and one non-example;
   4. properties: statements with proofs;
   5. the method or algorithm, with a worked example;
   6. the Lean statement of the main results (the box of section 6);
   7. pitfalls: the errors that learners make, each with a short example;
   8. check yourself: two to four short questions that test the idea of the section, with answers at the end of the chapter.
5. **Notes.** History with sources, where the subject goes now, and other books for other points of view.
6. **Summary.** The main ideas in a list of at most ten items.
7. **Symbols.** The table of the symbols that the chapter introduces, from the notation registry.
8. **Exercises.** The ladder of section 5.
9. **Works cited.** Generated from the citations in the chapter.

This anatomy is for the undergraduate level. [plan/roadmap/levels.md](plan/roadmap/levels.md) gives what changes at the other levels: at school, a chapter opens with a story or a puzzle, has check-yourself questions on each page spread and a note for parents and teachers; at the research level, a chapter opens with the open question and has no check-yourself questions. An undergraduate chapter is 25 to 50 pages; a school chapter is 10 to 30 pages. A chapter longer than its budget by 25 percent fails the check (D14); a chapter that needs more is split.

## 4. Statements and proofs

- **Kinds.** Definition, theorem, proposition, lemma, corollary, example, remark, exercise. A theorem is a main result of the chapter (at most five for each chapter); a proposition is a result of normal weight; a lemma serves a proof; a corollary follows in a few lines.
- **Labels.** Each statement has a label: `def:`, `thm:`, `prop:`, `lem:`, `cor:`, `ex:`, `rem:`, `exr:`, then a slug of words with hyphens, unique in the book: `thm:rank-nullity`. The label is the key of the link to Lean (D9). A label never changes after a release; a renamed label keeps the old one as an alias.
- **Names.** A statement with a common name has it in brackets: "Theorem 4.2 (Rank and nullity)".
- **Hypotheses first.** "Let $V$ be a vector space of finite dimension over a field $F$, and let $T \colon V \to W$ be linear. Then ...". All hypotheses are in the statement, never in the text before it.
- **Proofs.** A proof starts with its plan in one sentence when it is longer than half a page. Each step that is not a direct computation names its reason: a reference to a statement, a definition, or a hypothesis. A proof ends with the end mark that the toolchain adds. A proof left as an exercise says so and has a label of the exercise.
- **Proof by picture.** A figure can guide a proof but never replaces it.
- **Where the proof is elsewhere.** "We prove this in [N4, Theorem 3.1]" with a reference, or "The proof is beyond this book; see [Lang 2002, Chapter XIV]". In school and undergraduate volumes this is allowed only for a forward reference to a later volume, never for a result that the volume uses.

## 5. Exercises

The ladder:

| Mark | Meaning | Solutions |
| --- | --- | --- |
| ★ | A check of a definition or a direct computation, a few minutes | Full solution in the appendix |
| ★★ | A short proof or a computation with a choice, up to half an hour | Full solution in the appendix |
| ★★★ | A proof that needs an idea, or a small project | Hint in the appendix |
| ★★★★ | A hard problem or a result from the literature, with a source | Source or a hint |

- Each chapter has at least 15 exercises, at least 3 at each of the first three levels.
- Some exercises are marked **(Lean)**: the reader can do them in math3-lean, where the library `Exercises` states them with `sorry` in place of the proof. Their solutions are in the library `Solutions` ([lean.md](lean.md)).
- Some exercises are marked **(Compute)**: they need a short program; the solution has Go code or a table of results.
- No answer in the text of an exercise. The check fails on "(Answer:" and similar forms.
- An exercise that the text uses later is labelled and referenced from the place of use.

## 6. The Lean box

After each main result, the text can show the Lean statement in a box with the Lean name. The box is generated from `book.json`; the writer writes only the reference:

```
::: lean thm:rank-nullity
:::
```

The box prints the Lean name, the statement as Lean prints it, and a line that says whether the proof is complete ([lean.md](lean.md), section 8). The text never copies a Lean statement by hand.

Rules for the box:

- At most one box for each section in school and undergraduate volumes, so that the text stays a text for humans. The other ties are not printed.
- The box is optional for the reader: the text never depends on it.
- The front page "How to use this book" says in one sentence what a Lean box is, and that the reader can skip it. It names F1, which teaches how to read Lean from Section 1.6 on. Name F1, Chapter 12 only for proofs in Lean, tactics and the search for lemmas. It gives no number of boxes or proofs, because such a number changes with each new tie.

## 7. Notation

- `notation/registry.yaml` lists each symbol: its LaTeX, its meaning, the concept it belongs to, and the volume that introduces it. A symbol has one meaning in the whole book, except where the registry lists a local meaning with its scope (for example $\pi$ for a permutation inside D1, Chapter 3).
- Vectors in bold upright ($\mathbf{v}$) in the school volumes, A1, N1 and N2; plain italic in A2 and in every later volume, with a remark at the switch in A2. Matrices in capital italic.
- Sets of numbers in blackboard bold: $\mathbb{N}$ (with 0), $\mathbb{Z}$, $\mathbb{Q}$, $\mathbb{R}$, $\mathbb{C}$. The book says once, in F1, that $\mathbb{N}$ contains 0, as Lean does.
- Functions: $f \colon X \to Y$. Composition $g \circ f$. Inverse image $f^{-1}(B)$.
- Macros for symbols come from the notation registry; the toolchain writes them into the LaTeX of the book and into its MathML table; a symbol without a macro in the registry is a warning.

## 8. Figures

- Each figure has a caption that says what to see, not only what it is: "The columns of $A$ span a plane; $\mathbf{b}$ lies off the plane, so $A\mathbf{x} = \mathbf{b}$ has no solution."
- Each figure is referenced from the text before it appears.
- Labels in the figure use the notation of the text and the fonts of the book.
- Colour is never the only carrier of meaning; each figure must read in grey.

## 9. Cross references and promises

- A reference to a statement, a section, a figure or an exercise uses its label; the toolchain prints the number.
- A reference to another volume prints its code and number: "A1, Theorem 4.2".
- A promise to cover something later is a reference to a concept in the registry. If the concept has no home yet, the check lists it as an open promise.

## 10. History and names

- Each name of a person has a year and a source in the notes: "Gauss (1809) [Gauss 1809]".
- No stories without a source.
- Theorems named after people keep the name the literature uses, and the notes say where the name is not accurate.

## 11. Writing for translation

English is the source of all translations ([languages.md](languages.md)). No idioms, no word play, no meaning carried by English sentence shape. Fixed words such as "Theorem" come from the toolchain, never typed in templates or figures.

## 12. The self-learner who shares

Every volume is complete enough to learn from by yourself, and it is written for a learner who also learns with others: a friend, a study group, an online forum, or the people they teach. Mathematics is a social subject: we understand an idea best when we explain it, and we find our errors when another reader checks our proof. The ten points of self-study in [plan/roadmap/levels.md](plan/roadmap/levels.md) are rules of the text, and the second reading checks them ([quality.md](quality.md), items 11 to 16). In practice:

- **Give a reason first.** Each chapter opens with a question that the reader wants answered: a puzzle, a problem from science or daily life, or a gap that the last chapter left open. The chapter answers it, and the summary says so.
- **One step at a time.** One new idea in a section. Each definition comes after an example that needs it. Each proof says its plan before its steps when it is longer than half a page.
- **Let the reader act.** Worked examples have steps that the reader can cover and redo. The check-yourself questions come where a learner tests their understanding, with answers in the book. The exercise ladder starts with exercises that every reader of the section can do.
- **Mark the hard parts.** A section or proof that most readers find hard says so, and says what a first reading can skip and where to come back. Never pretend that a hard step is easy.
- **Remind, do not assume.** When a chapter uses an idea from far back, it recalls it in one sentence with a reference to its home.
- **Show where it goes.** Each chapter ends its notes with one paragraph on where its ideas lead: a later volume, a use in science, or an open question. Each volume ends with "Where to go next".
- **Invite sharing.** Each chapter ends with "Talk about it": two to four prompts to discuss with a partner or a group, as "Explain to a friend why a system with more unknowns than equations never has exactly one solution", one prompt to teach the main idea in your own words, and one small project whose result the reader can show to others (a picture, a program, a short write-up). Proofs in the exercises are for a reader to write and for another reader to check, and the solutions say what a careful checker looks for.
- **Make the page inviting.** Short paragraphs, a figure where a picture says more than words, boxes of one design for each kind of block, and white space. The design of the page belongs to the toolchain, not to the writer; the writer gives it the right blocks.

## 13. Briefs for writers

Each chapter is written from a brief. The brief template is in `agents/brief.md` of math3-agent and has:

- the chapter plan from the volume plan ([plan/04_pilot_linear_algebra.md](plan/04_pilot_linear_algebra.md) or [plan/05_year_one.md](plan/05_year_one.md)), with sections and budgets;
- the concepts of the chapter from the registry, with their homes and prerequisites;
- the notation that the chapter introduces and the notation it may use;
- the Lean names of the main results, from math3-lean or to create;
- the sources to use ([refs/README.md](../refs/README.md));
- the rules: this file and [content-format.md](content-format.md);
- what to report: the files written, the counts, the doubts.
