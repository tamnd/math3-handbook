---
title: The continuum hypothesis and the axiom of choice
---

The chapter has found two infinite sizes: the size of $\mathbb{N}$, and the larger size of $\mathbb{R}$ and $\mathcal{P}(\mathbb{N})$. Cantor's theorem gives larger and larger sizes above them. Two questions remain open in this chapter. Is there a size between the two? And can any two sets be compared at all? Both questions lead out of this volume, to the axioms of set theory. This section states them and tells what is known. The proofs belong to F3, the volume on set theory.

## Cardinal numbers

For finite sets, the number $\lvert A \rvert$ measures the size. Cantor gave infinite sets sizes too, and called them cardinal numbers. The size of $\mathbb{N}$ is written $\aleph_0$, read "aleph zero", after the first letter of the Hebrew alphabet. So a set has size $\aleph_0$ exactly when it is countably infinite. The size of $\mathbb{R}$ is called the size of the continuum, the old word for the line. F3 defines cardinal numbers as sets, so that each set has a cardinal number and two sets have the same cardinal number exactly when they are equinumerous. In this chapter we need only the relations $\approx$, $\preceq$ and $\prec$ between sets.

## The continuum hypothesis

::: remark rem:card-continuum-hypothesis (The continuum hypothesis)
Each infinite subset of $\mathbb{R}$ that Cantor could describe was either countable or equinumerous to $\mathbb{R}$. In 1878 he conjectured that this is always so [@cantor1878]. This is the continuum hypothesis: there is no set $S$ with $\mathbb{N} \prec S \prec \mathbb{R}$. Cantor tried to prove it for the rest of his life. In 1900 David Hilbert put it first in his list of 23 problems for the new century. In 1938 Kurt Gödel showed that the usual axioms of sets, the axioms of Zermelo and Fraenkel with the axiom of choice, cannot refute the hypothesis [@godel1938]. In 1963 Paul Cohen showed that they cannot prove it either [@cohen1963]. So the continuum hypothesis is independent of the usual axioms. Cohen's method, called forcing, has since shown many other statements to be independent.
:::

Independence is a statement about proofs from axioms, and Chapter 1 and Chapter 3 tell what a proof is. It means that some models of the axioms, worlds of sets in which all the axioms hold, have a set between $\mathbb{N}$ and $\mathbb{R}$, and others do not. Set theorists still study which new axioms would settle the question.

## The axiom of choice

The axiom of choice says that for each family of nonempty sets there is a function that picks one element from each set of the family. Chapter 5 used it to build right inverses of surjections, and @rem:card-countable-choice used a weak form of it.

::: remark rem:card-axiom-of-choice (The axiom of choice and the comparison of sizes)
Ernst Zermelo stated the axiom of choice in 1904, and used it to prove that each set can be well ordered [@zermelo1904]. This means that its elements can be arranged so that each nonempty subset has a least element, as in $\mathbb{N}$. The axiom was debated for years, since it claims that a function exists without a rule for it. Gödel's work of 1938 showed that it cannot be refuted from the other axioms, and Cohen's work of 1963 that it cannot be proved from them. With the axiom of choice one can prove that any two sets can be compared: for all sets $A$ and $B$, $A \preceq B$ or $B \preceq A$. In 1915 Friedrich Hartogs proved the converse: if any two sets can be compared, then the axiom of choice holds. So "sizes always compare" is one more form of the axiom.
:::

Mathematics today uses the axiom of choice freely, and so do this book and Lean's Mathlib. Lean names it `Classical.choice`. Some results, such as Cantor's theorem and the Schröder-Bernstein theorem, need no choice, and it is good practice to notice when a proof makes infinitely many choices without a rule. The axiom also has strange consequences. For example, it lets you cut a ball into five pieces and put the pieces together again, by rotations and moves, into two balls of the same size as the first. This is the Banach-Tarski paradox, and the pieces are sets with no volume. F3 proves the equivalence of the axiom of choice with the well-ordering theorem and with Zorn's lemma.

::: pitfall pit:card-ch-open
The continuum hypothesis is not an open problem in the usual sense, waiting for a clever proof. It is known that the usual axioms can neither prove nor refute it. A claimed proof from these axioms has a mistake.
:::

::: check chk:card-ch
1. Which two sizes does the continuum hypothesis concern?
2. Which result of this chapter used a weak form of the axiom of choice, and which needed none?
:::
