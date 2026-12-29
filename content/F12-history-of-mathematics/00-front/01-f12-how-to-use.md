---
title: How to use this book
---

Here are three problems and three answers. Each problem asks for a number that solves an equation, and each answer is the number that its source gives.

| Source | The problem in modern form | The answer of the source |
| --- | --- | --- |
| BM 13901, problem 1, an Old Babylonian tablet in the British Museum | $x^2 + x = \frac{3}{4}$ | $\frac{1}{2}$ |
| al-Khwarizmi, the book on al-jabr and al-muqabala, Baghdad, ninth century | $x^2 + 10x = 39$ | $3$ |
| Cardano, Ars Magna, Nuremberg, 1545, chapter 11 | $x^3 + 6x = 20$ | $\sqrt[3]{\sqrt{108} + 10} - \sqrt[3]{\sqrt{108} - 10}$ |

Check the three answers. The first two take a minute. The third looks like an irrational number, but a calculator gives $2.0000000000$, and Chapter 7 shows why it is exactly 2. None of the three sources writes an equation. The tablet tells a student what to do with the numbers, step by step. Al-Khwarizmi writes in words and proves his rule with a figure. Cardano writes in Latin words and gives each rule with a worked case. The modern column is our translation, and a translation loses something. This book reads each source in an edition that you can open, and then says what the modern form keeps and what it loses.

The three rows are three of the six steps of the milestone of this book: the solution of polynomial equations across four thousand years. The thread starts on Old Babylonian tablets, passes through al-Khwarizmi, Khayyam and Cardano, and ends with Abel and Galois, who showed that the general equation of degree five has no formula of this kind. Section 1.9 draws the whole thread on one time line, and @fig:f12-chapter-graph shows the twelve chapters and how they depend on each other.

::: figure fig:f12-chapter-graph {fig=f12-front-chapter-graph width=0.95}
The twelve chapters of this book, with short titles. The boxes of each part share a color, and a thick frame marks the four chapters that hold the steps of the milestone (2, 6, 7 and 11). An arrow from one chapter to another says that the second chapter uses the first. A chapter can also use a chapter from which a path of arrows leads to it, and no arrow is drawn for such a use.
:::

## Why read it

You know the theorems of Galois theory, complex analysis and classical geometry in their modern form. The people who found them did not have the modern definitions. They often had other reasons for their questions than the ones that a textbook gives. Euclid had no real numbers, so he built a theory of ratios. Cardano did not let a negative number stand as a coefficient. So he treated each kind of cubic in a chapter of its own, such as a cube and some things equal to a number ($x^3 + px = q$). Euler summed $\sum 1/n^2$ before anyone could say what convergence means. When you see how a field took its shape, you see which parts of it are forced by the mathematics and which parts are choices.

History also asks a question of its own: how do we know? A claim about the past rests on a source, and a source is an object with a date, a place and a copyist. This book shows you how a historian reads a tablet, a manuscript or a printed book, how a date is measured, and how to tell a claim that a source supports from a legend.

When you finish the book, you can:

- read a mathematical source in translation, and restate it in modern terms with a proof and with a list of what the restatement loses;
- solve the problems of the milestone with the methods of their sources, and prove each method correct;
- recompute the numbers of an old table with a short program, and say what its errors show about how it was made;
- compute a radiocarbon age and a weighted mean of several dates, and test whether the dates agree;
- give both sides of a contested question, such as the purpose of the tablet Plimpton 322 or the priority of Newton and Leibniz, with the sources of each side;
- tell a legend from a claim that a source supports, and give the oldest source of a story and its distance in years from the events.

## Who this book is for

The book is for graduate students in mathematics who have finished A5 Galois Theory, N5 Complex Analysis and G2 Classical Geometry. It suits students who will teach, since many topics of a first degree have their history here. It suits readers who want to know where the definitions of their courses came from. Adults who study at home can use it too, since every exercise has a solution. You do not need to read Latin, Greek, Arabic, Akkadian, Sanskrit or Chinese. Every source is read in an English translation that you can open, and the text gives a word of the original only when it is a technical term.

You need these parts of earlier books.

- From A5: constructions with ruler and compass in Chapter 3, the fundamental theorem in Chapter 6 and the cyclotomic fields in Chapter 7. Also the formulas of Cardano and Ferrari in Chapter 8, the theorem of Abel and Ruffini in Chapter 9, and the algebraic numbers in Chapter 11. Chapters 7 and 11 of this book use them, and Chapters 3 and 12 use Chapters 3 and 11 of A5.
- From A3: solvable groups in Chapter 10, with the fact that $S_5$ is not solvable. Chapter 11 uses it.
- From N1: the real numbers by cuts in Section 1.8, series in Chapter 4, uniform convergence in Chapter 14 and power series in Chapter 15. Chapters 8 to 10 use them.
- From N5: the sine product in Section 11.2 and the Euler product in Section 12.6. Chapter 9 uses them.
- From G2: the axioms of Hilbert in Chapter 1, spherical geometry in Chapter 7, and the models of the hyperbolic plane in Chapters 10 to 12. Chapter 12 uses them.
- From F1: Euclid's algorithm in Section 8.4, and countable sets and the diagonal argument in Chapter 10. Chapters 3 and 12 use them.

Chapters 1 to 6 need school mathematics, F1, and the natural logarithm with its derivative from N1, which Chapter 1 uses. Take the test @sec:f12-are-you-ready first. It takes about 60 minutes. Each answer names the section that teaches the skill, so a wrong answer tells you what to read before you reach the chapter that needs it.

## How a chapter goes

Each chapter has the same parts.

1. A question from a source, with small numbers. You can check the numbers by hand or with a few lines of a program. The chapter explains the answer.
2. Goals: what you can do after the chapter.
3. The sections. A source comes first, in a short quotation or in a summary with its place. Then comes its restatement in three parts: what the source says, a modern statement with a proof, and what the restatement loses. Section 1.5 explains these three parts.
4. "Check yourself" at the end of each section: short questions, with answers at the end of the chapter.
5. Programs. They are written in the language Go, in the folder `examples/F12` of the source of the book, with tests that check the numbers of the text. The numbers that the text computes, and the numbers of the sources that it checks, come from such programs. Where a source has an error, the program shows the error.
6. Lean. Lean is a computer program that checks every step of a proof. Its library Mathlib has many of the modern forms of the theorems in this book, such as the classification of Pythagorean triples, the irrationality of $\sqrt{2}$ and bounds on $\pi$. It does not have the old methods. A tie to Lean is always to the modern form of a statement, never to the source.
7. Notes: the sources of the chapter, opened and not opened, the debates of historians, and other books.
8. A summary.
9. About 15 exercises on a ladder of four steps. One star (★) is a direct use of a section. Two stars (★★) need a choice of method or two sections together. Three stars (★★★) need an idea, and some of them have a hint. Four stars (★★★★) mark a longer problem, often an open question about a source, where your answer is a short report with its sources. Every exercise has a solution.

## Sources, legends and claims

A history book is only as good as its sources, so this book follows fixed rules, and Section 1.8 states them in full.

- A source is "opened" when we read the place that the text cites, in an edition or a scan that the notes name, with the page or folio. You can open it too.
- A source is "not opened" when we know it only through another work. The text then cites it through the work that we opened, and the notes say "not opened".
- Quotations are short and exact, and give their place. They come from translations in the public domain, from texts with an open licence, or, for a text under copyright, at most a short phrase.
- A "preprint" is a paper that no journal has refereed. The text marks it so at each use, with its date, and no proof uses it.
- A "legend" is a story about a person whose oldest source was written long after the person lived. The text tells it as a legend, names the oldest source, and gives the gap in years.
- Where historians disagree, the text gives each side with its sources, in neutral words, and says what would decide the question.

No figure of this book is a photograph, a scan or a portrait. A figure that shows a tablet or a page is a schematic drawing that a program makes from the numbers of a named edition. Its caption says "schematic drawing after" the edition, "not to scale". A schematic drawing shows what the text needs and claims no more. It also has no copyright of its own, so the book stays free to share.

## Notation

The book writes old numbers and old words in modern signs, and the table says how.

| Notation | Meaning |
| --- | --- |
| $1;24,51,10$ | the sexagesimal number $1 + \frac{24}{60} + \frac{51}{60^2} + \frac{10}{60^3}$; the semicolon separates the whole part, and the commas separate the places |
| $1\,24\,51\,10$ | a sexagesimal number as a tablet writes it, with no mark of its size; used only in transcriptions |
| $1/n$ | a unit fraction; the Egyptian sign is described in words |
| $a : b$ | the ratio of two magnitudes; in Euclid a ratio is not a number |
| $x$, $x^2$, $x^3$ | the unknown, its square and its cube; the text gives each time the word of the translation, such as "thing", "square" or "cube" |
| $\dot{x}$, $dx$ | the fluxion of Newton and the differential of Leibniz, only in Chapter 8 |
| $\pi$ | the ratio of the circumference of a circle to its diameter; the letter dates from the eighteenth century, and before that the text says "the ratio" |
| BCE, CE | before the common era, common era; a year with no mark is CE |
| I.47, X.2 | book and proposition of Euclid's Elements, in Heath's numbering |

A tablet or a papyrus is named by its museum number, such as Plimpton 322, BM 13901 or YBC 7289, and by the edition that the text uses. A proposition of Euclid, Archimedes or Apollonius is named by its book and number in Heath's translation. A reference such as "A5, Section 8.1" points to a section of A5.

## The five parts

Part I, Chapter 1, has the methods. It shows the kinds of source, editions and translations, dating by radiocarbon with a weighted mean, the rule for legends, and how to recompute the numbers of a source.

Part II, Chapters 2 to 4, has the ancient world. Chapter 2 reads the tablets of Mesopotamia, with base sixty, tables of reciprocals and Plimpton 322, and the papyri of Egypt. Chapter 3 has Greek mathematics: Euclid's Elements, the incommensurable and the method of exhaustion. Chapter 4 has Archimedes and Apollonius: the area of the parabola, the sphere, $\pi$ and the conic sections.

Part III, Chapters 5 and 6, has Asia and the Arabic tradition. Chapter 5 reads the Nine Chapters, Aryabhata, Brahmagupta and the series of Madhava and the Kerala school. Chapter 6 reads al-Khwarizmi, Khayyam's cubics and al-Kashi.

Part IV, Chapters 7 to 9, has early modern Europe. Chapter 7 goes from Fibonacci to the cubic and the quartic of Cardano and Ferrari. Chapter 8 has analytic geometry and the calculus of Descartes, Fermat, Newton and Leibniz. Chapter 9 has Euler.

Part V, Chapters 10 to 12, has the nineteenth century. Chapter 10 has rigor in analysis, from Cauchy to Weierstrass and Dedekind. Chapter 11 follows algebra from Lagrange and Gauss to Abel and Galois, and ends the milestone. Chapter 12 has non-Euclidean geometry, Riemann, Cantor and the problems that Hilbert posed in 1900.

## Reading paths

You can read the book in order. The paths below are shorter. Each path holds every section of another chapter that its sections use, and the program of @fig:f12-chapter-graph checks this. Inside a chapter, a section may use the sections before it, and the start of each chapter says which. Read also the first section of each chapter that a path enters: it has the question of the chapter and needs nothing.

- The milestone: Sections 1.5, 1.9, 2.1, 2.2 and 2.4, then 3.6, 3.9, 4.7 and 4.8. Then Sections 6.1, 6.3 to 6.6, 7.1 and 7.3 to 7.7. Last, Sections 11.1, 11.2, 11.4 to 11.6 and 11.9.
- Cultures: Chapters 1, 2, 5 and 6, with Sections 3.6, 3.9, 4.3, 4.7, 4.8 and 4.9.
- Analysis: Section 1.6, Sections 3.3 to 3.5, 3.7 and 3.9, Chapter 4, Sections 5.9 and 7.8, and Chapters 8, 9 and 10.
- Geometry: Section 1.6, Chapters 3 and 4, Sections 6.5, 6.6, 7.8, 8.2, 9.6 and 9.7, and Sections 12.2 to 12.5 and 12.8.
- Foundations and the infinite: Section 1.6, Sections 3.3 to 3.5, 3.7, 4.5, 8.6 and 9.3, then Chapter 10 and Sections 12.6 to 12.9.
- A course of one semester of thirteen weeks: Chapter 1 in the first week. Then Sections 2.2 to 2.6, 3.3 to 3.7, 3.9, 4.3 to 4.5, 4.7 and 4.8. Then Sections 5.3, 5.6 to 5.9, 6.3 to 6.6 and 7.3 to 7.8. Then Sections 8.2 to 8.7, 9.2 to 9.5 and 10.3 to 10.7. Last, Sections 11.2 to 11.5, 12.3, 12.4 and 12.6. The other sections are for reading at home.
