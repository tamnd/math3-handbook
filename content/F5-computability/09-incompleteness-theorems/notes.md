---
title: Notes
---

## History

Gödel proved the first theorem in 1931 for $\omega$-consistent theories, with the $\beta$ function and the sentence that denies its own provability, and he announced the second [@godel1931]. Rosser replaced $\omega$-consistency by consistency in 1936 [@rosser1936]. Hilbert and Bernays gave the first full proof of the second theorem in 1939 [@hilbertbernays1939], and Löb simplified their conditions in 1955 to answer Henkin's question [@lob1955]. Kleene derived incompleteness from the theory of computable functions and from recursively inseparable sets [@kleene1952]. Tarski, Mostowski and Robinson introduced essential undecidability, the finite theory $\mathsf{Q}$ and the method of interpretations in 1953 [@tarski1953]. Julia Robinson defined $\mathbb{Z}$ in the field $\mathbb{Q}$ in 1949 [@robinson1949], and Tarski decided the real field [@tarski1951]. Tennenbaum announced his theorem in an abstract of 1959 [@tennenbaum1959].

## Where it goes

Chapter 10 counts the quantifiers in front of a bounded formula and builds the arithmetical hierarchy on the $\Sigma_1$ sets of this chapter. Chapter 12 proves Chaitin's incompleteness theorem, which draws incompleteness from information instead of the halting problem. Chapter 13 strengthens @thm:ginc-ce-sigma-one: every c.e. set is defined by a polynomial equation, with no bounded quantifiers at all. F13 proves the consistency of $\mathsf{PA}$ by induction along an ordinal, a proof that the second theorem forces outside $\mathsf{PA}$.

## Other books

[@smith2013] proves the incompleteness theorems both ways, by the diagonal lemma and by computability, and proves the derivability conditions in detail. [@kaye1991] treats models of $\mathsf{PA}$, with Tennenbaum's theorem for multiplication. [@mathlib2026] has the $\beta$ function as `Nat.beta`, with `Nat.unbeta` and `Nat.beta_unbeta_coe`.
