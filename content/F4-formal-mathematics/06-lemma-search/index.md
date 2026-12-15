---
title: Finding lemmas
---

Most steps of a proof in Lean use a lemma that Mathlib already has. The hard part is often to find it. Chapter 5 gave the rules that make a name from a statement, so you can guess many names. This chapter gives the other ways: tactics that search the library for a lemma that closes the goal, a search by the form of a statement, and a search in words. It also says what to do when the search fails because the lemma is not there. @fig:srch-opening shows the order in which to try them.

::: figure fig:srch-opening {fig=f4-srch-opening width=1.0}
The order of the searches of this chapter. Each step costs more time than the one before it, and each failure sends you one step down. A guess of the name costs a few seconds, and `exact?` costs from seconds to a minute. Loogle and the search in words need a web browser. At the end, you prove the fact yourself.
:::

Section 6.1 guesses a name and checks the guess. Section 6.2 explains the tactics `exact?`, `apply?` and `rw?`: what they search, what they print and what they cost. Section 6.3 searches by a pattern, with Loogle and the command `#find`. Section 6.4 searches in words, with LeanSearch, the documentation and the source. Section 6.5 says what to do when the lemma is not in Mathlib. Section 6.6 follows one search from the first guess to the final proof, for an inequality of the logarithm from N1.

## Goals

After this chapter you can:

- guess the name of a lemma, and check the guess with `#check`, the hover and autocompletion;
- use `exact?`, `apply?` and `rw?`, read their output, and say what they search;
- explain why a proof that `exact?` found is as safe as a proof that you wrote;
- write Loogle queries by constant, by name, by pattern and by conclusion;
- search in words, and check the answer in the documentation and the source;
- prove a missing fact, give it the general form and the name that Mathlib would give it.

## Prerequisites

You need Chapters 1 to 5 of this book, mostly the naming conventions of Section 5.5 and the layout of Section 5.2. F1, @sec:finding-lemmas met `exact?` and the documentation for the first time, and Section 3.4 used `exact?` and `apply?`; this chapter goes further. The worked example of Section 6.6 comes from N1: the inequality $\ln(1 + x) < x$ of @exr:elem-exp-inequalities.
