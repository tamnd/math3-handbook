---
title: Summary
---

- A code is $0$ or a finite sum of powers of $\omega$ whose exponents are codes that do not go up (@def:onot-code). Two codes are compared at the first place where their exponents differ (@alg:onot-compare). The order of the codes has the type $\varepsilon_0$, and each ordinal below $\varepsilon_0$ has exactly one code (@thm:onot-order-type).
- The natural sum keeps all terms of both codes. It is commutative and associative, it grows strictly in each argument, and the ordinals below $\omega^\gamma$ are closed under it (@prop:onot-natural-sum). To compare two codes, look at the largest exponent that occurs a different number of times (@lem:onot-count).
- The norm counts the signs $\omega$. Codes of norm $n$ are the rooted trees with $n + 1$ vertices, so there are finitely many (@prop:onot-trees).
- Each limit $\lambda$ has a fundamental sequence $\lambda[n]$ (@def:onot-fundamental-sequence). A walk from $\alpha$ with the number $n$ is finite, and it meets each $\beta < \alpha$ with $N(\beta) \le n$ (@lem:onot-norm-step).
- $\mathsf{PRA}$ can compute with codes and proves the laws of the order and of the operations (@prop:onot-arithmetization). It does not prove that the codes are well-ordered.
- A theory can say this in two ways: by the schema of transfinite induction (@def:onot-ti-schema) and by the descent principle for sequences with a function sign (@def:onot-descent). The first implies the second (@lem:onot-ti-descent).
- If $\mathsf{PA}$ is consistent, there is a primitive recursive order of the type $\omega$ whose descent principle implies $\mathrm{Con}_{\mathsf{PA}}$ over $\mathsf{PRA}$ (@prop:onot-pathological). So the type of an order says nothing about a theory if we do not say how the order is given.
- If a relation is well-founded, then so is its multiset order (@thm:onot-multiset). Over an ordinal $\alpha$ the type is $\omega^\alpha$ (@prop:onot-multiset-type). A program that replaces a waiting call by finitely many simpler calls stops.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $a < b$ | the order of expressions and codes | @sec:onot-codes |
| $o(a)$ | the ordinal that is the value of the expression $a$ | @sec:onot-codes |
| $\alpha \oplus \beta$ | the natural sum of the codes $\alpha$ and $\beta$ | @sec:onot-natural-sum |
| $m_\alpha(\xi)$ | the number of terms $\omega^\xi$ in the code $\alpha$ | @sec:onot-natural-sum |
| $N(\alpha)$ | the norm of $\alpha$, the number of its signs $\omega$ | @sec:onot-norm |
| $\lambda[n]$ | the member at the place $n$ of the fundamental sequence of $\lambda$ | @sec:onot-fundamental |
| $\# a$ | the number of the expression $a$ | @sec:onot-arithmetic |
| $x \prec y$ | the order of the codes with the numbers $x$ and $y$ | @sec:onot-arithmetic |
| $\mathrm{Prog}(A)$ | the formula that says that $A$ is progressive | @sec:onot-arithmetic |
| $\mathrm{TI}(\alpha, A)$ | transfinite induction up to $\alpha$ for the formula $A$ | @sec:onot-arithmetic |
| $<_{\mathrm{m}}$ | the multiset order: one or more moves lead from the right side to the left side | @sec:onot-multisets |
