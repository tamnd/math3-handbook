---
title: Summary
---

- A word is a bracketed expression in letters and $I$. Its plain word is the sequence of its letters (@def:mlch-word). The free monoidal category $\mathcal{F}(S)$ has the words as objects and the formal composites of $\alpha$, $\lambda$ and $\rho$ as morphisms (@def:mlch-free). A choice of objects $X_s$ in a monoidal category gives exactly one strict monoidal functor from $\mathcal{F}(S)$ (@prop:mlch-free).
- In a strict monoidal category $\alpha$, $\lambda$ and $\rho$ are identities (@def:mlch-strict).
- A module endofunctor is a functor $F$ with isomorphisms $\gamma \colon F(X) \otimes Y \to F(X \otimes Y)$ and two rules (@def:mlch-module-endofunctor). A morphism between two of them is fixed by its value at $I$ (@lem:mlch-value). They form a strict monoidal category $\mathcal{E}(\mathcal{C})$ under composition (@prop:mlch-endofunctors-strict).
- The functor $A \mapsto A \otimes -$ is a monoidal equivalence from $\mathcal{C}$ to $\mathcal{E}(\mathcal{C})$, so each monoidal category is equivalent to a strict one (@thm:mlch-strictification). This is Cayley's theorem for monoidal categories.
- There is exactly one formal morphism between two words with the same plain word, and none between words with different plain words (@thm:mlch-coherence). So each formal diagram commutes in each monoidal category (@cor:mlch-diagrams).
- The theorem says nothing about diagrams in which two words have the same value by accident, or in which other maps occur (@ex:mlch-not-formal). For no choice of products is a skeleton of the countable sets strict (@prop:mlch-isbell). Some monoidal categories are not equivalent to one that is strict and skeletal (@prop:mlch-skeletal).
- For a lax monoidal functor all ways to go from the factors $F(X_1), \dots, F(X_n)$ to $F$ of their product agree (@thm:mlch-iterated). Each strong monoidal functor becomes a strict one after a strictification of both categories (@prop:mlch-strict-functor).
- For $n$ factors a route from all brackets on the left to all brackets on the right has between $n - 2$ and $(n - 1)(n - 2)/2$ steps (@prop:mlch-routes). The bracketings are the points of the associahedron.
- The coherence theorem has two other proofs. One closes the faces of the graph of bracketings by the pentagon and by squares. The other one brings each word to its normal form, and Mathlib uses it for the tactic `monoidal`.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\bar v$ | the plain word of a word $v$, the sequence of its letters | @sec:mlch-formal |
| $r(p)$ | the normal form of a sequence $p$, with all brackets on the right | @sec:mlch-formal |
| $\mathcal{F}(S)$ | the free monoidal category on the set $S$ | @sec:mlch-formal |
| $\operatorname{ev}_X$ | the strict functor from $\mathcal{F}(S)$ that sends each letter $s$ to $X_s$ | @sec:mlch-formal |
| $v(X)$ | the object $\operatorname{ev}_X(v)$, a product of the objects $X_s$ | @sec:mlch-formal |
| $(F, \gamma)$ | a module endofunctor with its structure maps | @sec:mlch-cayley |
| $\mathcal{E}(\mathcal{C})$ | the strict monoidal category of the module endofunctors of $\mathcal{C}$ | @sec:mlch-cayley |
| $\Lambda$ | the equivalence $A \mapsto A \otimes -$ from $\mathcal{C}$ to $\mathcal{E}(\mathcal{C})$ | @sec:mlch-strictification |
| $\varphi_v$ | the standard map of a monoidal functor for the word $v$ | @sec:mlch-functors |
| $[\mathbf{X}]$ | the product of a sequence $\mathbf{X}$ of objects, with all brackets on the right | @sec:mlch-functors |
| $m(w)$ | the measure of a word $w$, which each step lowers | @sec:mlch-rewriting |
