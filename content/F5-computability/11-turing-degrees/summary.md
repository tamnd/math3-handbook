---
title: Summary
---

- Sets that reduce to each other form a degree. The m-degrees are partially ordered, the join $A \oplus B$ gives the least upper bound, and $\deg_m(K)$ is the largest c.e. m-degree (@def:tdeg-m-degree, @prop:tdeg-m-order).
- A creative set is a c.e. set with a productive complement. $K$ and the theorems of a consistent c.e. theory that contains $\mathsf{Q}$ are creative (@def:tdeg-creative, @prop:tdeg-k-creative, @prop:tdeg-theory-creative).
- Myhill: creative sets are $1$-complete, and $1$-equivalent sets are computably isomorphic, by back and forth. So every creative set is a copy of $K$ (@thm:tdeg-myhill-creative, @thm:tdeg-myhill-isomorphism, @prop:tdeg-creative-iso).
- Post's simple set is c.e., undecidable and not creative (@alg:tdeg-simple, @thm:tdeg-post-simple, @prop:tdeg-simple-not-creative).
- The Turing degrees have a least element $\mathbf{0}$, joins and a jump. Each degree is countable, and there are uncountably many (@def:tdeg-turing-degree, @prop:tdeg-uncountable).
- Kleene and Post: finite extensions with the oracle $\emptyset'$ build incomparable degrees below $\mathbf{0}'$ (@thm:tdeg-kleene-post, @alg:tdeg-kleene-post).
- Friedberg and Muchnik: a priority construction with finite injury builds incomparable c.e. degrees, and this answers Post's problem (@thm:tdeg-friedberg-muchnik, @alg:tdeg-friedberg-muchnik, @prop:tdeg-finite-injury).
- The c.e. degrees are dense, every c.e. degree above $\mathbf{0}$ splits, and minimal pairs exist (@thm:tdeg-sacks, @thm:tdeg-minimal-pair).

| Symbol | Meaning | Section |
| --- | --- | --- |
| $A \equiv_m B$ | $A \le_m B$ and $B \le_m A$, m-equivalence | @sec:tdeg-m-degrees |
| $A \equiv_1 B$ | $A \le_1 B$ and $B \le_1 A$ | @sec:tdeg-m-degrees |
| $\deg_m(A)$ | the m-degree of $A$ | @sec:tdeg-m-degrees |
| $A \oplus B$ | the join, $\{ 2x : x \in A \} \cup \{ 2x + 1 : x \in B \}$ | @sec:tdeg-m-degrees |
| $\mathrm{Thm}_T$ | the codes of the theorems of $T$ | @sec:tdeg-creative |
| $W_{e, s}$ | the $x < s$ on which $P_e$ halts within $s$ steps | @sec:tdeg-simple |
| $\deg(A)$ | the Turing degree of $A$ | @sec:tdeg-degrees |
| $\mathbf{0}$, $\mathbf{0}'$ | the degrees of $\emptyset$ and of $\emptyset'$ | @sec:tdeg-degrees |
| $\mathbf{a} \vee \mathbf{b}$ | the join of two degrees | @sec:tdeg-degrees |
| $\varphi^\tau_e$ | the partial function of oracle program $e$ with the answers of the string $\tau$ | @sec:tdeg-degrees |
| $\varphi^Y_e(x)[s]$ | the run of oracle program $e$ on $x$ with the oracle $Y$ for at most $s$ steps | @sec:tdeg-friedberg-muchnik |
