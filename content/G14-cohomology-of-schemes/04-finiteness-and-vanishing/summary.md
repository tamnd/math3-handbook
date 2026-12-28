---
title: Summary
---

- Let $X$ be projective over a Noetherian ring $A$ and $\mathcal{F}$ coherent. Then all $H^i(X, \mathcal{F})$ are finite $A$-modules, and $H^i(X, \mathcal{F}(m)) = 0$ for $i > 0$ and all large $m$ (@thm:sfin-serre). The proof goes down from $i = n + 1$.
- For $n \geq 2$ and a closed subscheme $X \subseteq \mathbb{P}^n_k$ the group $H^1(\mathcal{I}_X(m))$ is the space of the sections of $\mathcal{O}_X(m)$ modulo the restrictions of forms (@eq:sfin-gap).
- Coherent sheaves on $\mathbb{P}^n_A$ are finite graded modules up to finitely many degrees (@thm:sfin-gamma-star).
- An integral normal $X \subseteq \mathbb{P}^n_k$ of positive dimension is projectively normal exactly if $H^1(\mathcal{I}_X(m)) = 0$ for all $m$ (@prop:sfin-projectively-normal).
- On a proper scheme over a Noetherian ring $\mathcal{L}$ is ample exactly if $H^i(\mathcal{F} \otimes \mathcal{L}^m) = 0$ for each coherent $\mathcal{F}$, $i > 0$ and large $m$ (@thm:sfin-ample). The components with their reduced structure decide (@cor:sfin-ample-reduced).
- Dévissage: a class of coherent sheaves with the rule of two out of three contains all of them, if it has one sheaf of rank $1$ on each integral closed subscheme (@lem:sfin-devissage).
- For $f$ proper and $Y$ locally Noetherian the sheaves $R^if_\ast\mathcal{F}$ are coherent (@thm:sfin-proper).
- $\chi$ is additive in exact sequences, multiplicative for products, and stable under field extensions (@prop:sfin-euler). The arithmetic genus is $p_a = (-1)^n(\chi(\mathcal{O}_X) - 1)$, and a plane curve of degree $d$ has $p_a = \binom{d-1}{2}$.
- If $H^i(\mathcal{F}(m - i)) = 0$ for all $i > 0$, then the same holds for all larger $m$. Moreover $\mathcal{F}(m)$ is globally generated, and forms of degree $1$ produce all sections in higher degrees (@thm:sfin-mumford).
- The regularity of $\mathcal{I}_X$ bounds the degrees of the equations of $X$ and the last gap (@cor:sfin-equations). For the curve $C_d$ of Section 4.1 it is $d - 1$.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $S_m$ | the space of the forms of degree $m$ in $x_0, \dots, x_n$ | @sec:sfin-opening |
| $h^i(\mathcal{F})$ | the dimension of $H^i(X, \mathcal{F})$ over the field $k$ | @sec:sfin-opening |
| $\mathcal{F}(m)$ | the twist $\mathcal{F} \otimes \mathcal{O}_X(m)$ | @sec:sfin-serre |
| $M_{\geq e}$ | the part of a graded module in the degrees $m \geq e$ | @sec:sfin-graded |
| $\Gamma_{\geq e}(\mathcal{F})$ | the sum of all $H^0(P, \mathcal{F}(m))$ with $m \geq e$, a graded module | @sec:sfin-graded |
| $\chi(X, \mathcal{F})$ | the Euler characteristic $\sum_i (-1)^ih^i(X, \mathcal{F})$ | @sec:sfin-euler |
| $p_a(X)$ | the arithmetic genus $(-1)^n(\chi(X, \mathcal{O}_X) - 1)$, $n = \dim X$ | @sec:sfin-euler |
| $\operatorname{reg}\mathcal{F}$ | the Castelnuovo-Mumford regularity of a sheaf on $\mathbb{P}^n_k$ | @sec:sfin-regularity |
