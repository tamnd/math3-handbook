---
title: Summary
---

- A combinatorial class is a set of objects with a size, with finitely many objects of each size. Its generating function is the sum of $x^{\lvert \alpha \rvert}$ over its objects.
- An admissible construction turns the counting sequences of its parts into the counting sequence of the result. The sum and the product of classes become the sum and the product of their series.
- The sequences of objects of $\mathcal{B}$, with no object of size 0, have the series $1/(1 - B(x))$. The compositions of $n$ with parts in $S$ have the series $1/(1 - \sum_{s \in S} x^s)$, and $n \ge 1$ has $2^{n-1}$ compositions.
- The multisets have the series $\prod_n (1 - x^n)^{-b_n}$, which is the Pólya exponential $\exp \sum_k B(x^k)/k$. Its coefficients satisfy the recurrence $n a_n = \sum_k c_k a_{n-k}$ with $c_k = \sum_{d \mid k} d \, b_d$.
- The sets of different objects have the series $\prod_n (1 + x^n)^{b_n}$, and the cycles have the series $\sum_k \frac{\varphi(k)}{k} \log \frac{1}{1 - B(x^k)}$, which counts the necklaces.
- A recursive description gives an equation for the series, with exactly one solution that is a power series. The Motzkin numbers satisfy $M = 1 + xM + x^2 M^2$, and the large Schröder numbers satisfy $R = 1 + xR + xR^2$.
- A bivariate generating function records a parameter with a second variable $u$. Its derivatives in $u$ at $u = 1$ give the mean and the variance of the parameter on the objects of size $n$.
- The Narayana numbers $\frac{1}{n} \binom{n}{k} \binom{n}{k-1}$ count the plane trees with $n$ edges and $k$ leaves, and the Dyck paths with $k$ peaks.
- The unlabelled rooted trees satisfy $H(x) = x \prod_n (1 - x^n)^{-h_n}$, as Cayley found, and Otter's formula $F = H - \frac12 (H^2 - H(x^2))$ counts the free trees.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\operatorname{SEQ}(\mathcal{B})$ | the class $\operatorname{SEQ}(\mathcal{B})$ of the finite sequences of objects of a class $\mathcal{B}$ | @sec:smb-sequence |
| $\operatorname{MSET}(\mathcal{B})$ | the class $\operatorname{MSET}(\mathcal{B})$ of the finite multisets of objects of a class $\mathcal{B}$ | @sec:smb-multiset |
| $\operatorname{PSET}(\mathcal{B})$ | the class $\operatorname{PSET}(\mathcal{B})$ of the finite sets of objects of a class $\mathcal{B}$ | @sec:smb-multiset |
| $\operatorname{CYC}(\mathcal{B})$ | the class $\operatorname{CYC}(\mathcal{B})$ of the nonempty sequences of objects of a class $\mathcal{B}$ up to rotation | @sec:smb-multiset |
