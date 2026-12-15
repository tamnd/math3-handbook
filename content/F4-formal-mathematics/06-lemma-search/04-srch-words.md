---
title: Search in words
---

A search by name or by pattern needs the symbols of the statement. Sometimes you know a theorem only by its name in a book, such as "the mean value theorem of Cauchy", and you do not know how Mathlib writes it. Then search in words.

## LeanSearch

LeanSearch is a search engine for Mathlib in words, built at Peking University [@gao2024leansearch]. Its authors translated each formal statement of Mathlib into an informal statement in English with a language model, and stored the pairs in a database. A query is first made longer and more precise, again by a language model, and then compared with the informal statements by the similarity of their meanings, not of their words. So the query "Cauchy mean value theorem" finds the lemma `exists_ratio_deriv_eq_ratio_slope`, whose name has none of these words. At the pin, its statement is this:

```text
exists_ratio_deriv_eq_ratio_slope (f : ℝ → ℝ) {a b : ℝ} (hab : a < b) (hfc : ContinuousOn f (Set.Icc a b))
  (hfd : DifferentiableOn ℝ f (Set.Ioo a b)) (g : ℝ → ℝ) (hgc : ContinuousOn g (Set.Icc a b))
  (hgd : DifferentiableOn ℝ g (Set.Ioo a b)) : ∃ c ∈ Set.Ioo a b, (g b - g a) * deriv f c = (f b - f a) * deriv g c
```

In words: if $f$ and $g$ are continuous on $[a, b]$ and differentiable on $(a, b)$, there is a $c$ in $(a, b)$ with $(g(b) - g(a))\, f'(c) = (f(b) - f(a))\, g'(c)$. This is the theorem of the books, in a form without division, so it needs no hypothesis $g'(c) \ne 0$.

The library `LeanSearchClient` of Section 6.3 sends a query in words from the file:

```text
#leansearch "Cauchy mean value theorem."
```

The answers come back as lines `#check` with the names, in the order of their score. A search in words gives a list of candidates that are probably right, not a proof. Check each answer with `#check` and read its statement. A model can rank a lemma high whose statement is close to the query in words but differs in a hypothesis.

## Services come and go

A web service depends on a server that someone pays for and keeps up. On the date of writing, the web page of LeanSearch opened, but each search failed with `Internal Server Error`, and the command `#leansearch` failed with `Could not parse response from LeanSearch server`. An earlier engine in words, Moogle, has closed. `LeanSearchClient` removed its support in October 2025. A third service, LeanStateSearch, takes the goal itself: the tactic `#search` with no words sends the current goal to it.

So learn the methods of Sections 6.1 to 6.3, which work on your own computer, and use the services as a help. The documentation and the source, which come next, are always there.

## The documentation

The documentation of Mathlib is a web site made from the source, with a page for each module [@mathlib2026]. The page lists each declaration with its statement and its docstring, in the order of the file. It has a search box for names, which finds a name from any part of it.

Each module begins with a docstring that describes the file. Here is the start of the module of the logarithm:

```text
# Real logarithm

In this file we define `Real.log` to be the logarithm of a real number. As usual, we extend it from
its domain `(0, +∞)` to a globally defined function. We choose to do it so that `log 0 = 0` and
`log (-x) = log x`.
```

This is the convention of Section 6.1, in the words of the authors: `Real.log` has a value at each real number. Many module docstrings have the headings "Main definitions" and "Main statements", which list the important names of the file. Read them first.

## The source

The source of Mathlib is in your project, in `.lake/packages/mathlib`. A search with `grep` there finds a word in each statement and each proof, with the file and the line. This search lists the theorems whose names contain `log` and then `sub_one`:

```text
$ cd .lake/packages/mathlib
$ grep -rnE "^theorem [a-z_]*log[a-z_]*sub_one" Mathlib | cut -d" " -f1-2
Mathlib/Analysis/SpecialFunctions/Log/Basic.lean:259:theorem log_lt_sub_one_of_pos
Mathlib/Analysis/SpecialFunctions/Log/Basic.lean:306:theorem log_le_sub_one_of_pos
Mathlib/RingTheory/PowerSeries/Log.lean:147:theorem subst_log_exp_sub_one
```

The source shows what the documentation does not: the proof of each lemma, the comments of the authors, and the lemmas that are near it. Note that the source writes `log x`, not `Real.log x`, since the file is in the namespace `Real`. A search for the full name in the source misses it.

## Asking people

When all searches fail, ask. The Lean community has a chat server, Zulip, with a channel for the question "is there code for X?". Give a short file that compiles, with the statement and `sorry`, so that a reader can paste it into the editor. The answer is often a name, or a reason why Mathlib states the fact in another form.

::: check chk:srch-words
1. Why can a search in words find a lemma whose name has none of the words of the query?
2. The source of Mathlib writes `log_le_sub_one_of_pos`, and the documentation writes `Real.log_le_sub_one_of_pos`. Why?
3. Name two places that help when no web service answers.
:::
