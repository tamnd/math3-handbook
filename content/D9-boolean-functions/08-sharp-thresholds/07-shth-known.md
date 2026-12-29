---
title: What is proved and what is open
---

Two questions sit next to the width of a window: where the window is, and what a function with small total influence looks like. This section collects what is proved and what is open. Claims that can change carry dates, and we checked them on 29 December 2026.

## Where the window is

The theorem of Park and Pham places $p_c$: $p_c \le 16 \, q \, (\lfloor \log_2 \ell \rfloor + 1)$, where $q$ is the expectation threshold of @def:kkc-cover and $\ell$ is the largest size of a minimal element (@thm:kkc-park-pham). It says nothing on the width of the window. The two kinds of result answer different questions, and a property can need both.

Hamilton cycles show this. From Park and Pham, D4 gets $p_c \le 32 e (\lfloor \log_2 n \rfloor + 1)/(n - 1)$ (@thm:kkc-hamilton). D4 also states the exact limit, without proof: at $p = (\ln n + \ln \ln n + d)/n$, the probability of a Hamilton cycle tends to $e^{-e^{-d}}$ (@prop:gnp-hamilton). As for connectivity in @sec:shth-coarse, this gives $W(\varepsilon) \ln n/p_c \to d_{1 - \varepsilon} - d_\varepsilon$, a sharp threshold. @thm:shth-friedgut-kalai cannot show this, since $\ln(1/p_c)/\ln N \to \frac{1}{2}$.

Small graphs hide the effect. On $6$ vertices, $10078$ of the $2^{15}$ graphs have a Hamilton cycle. An exact count gives $p_c = 0.5756$ and $W(0.1) = 0.3697$, so $W(0.1)/\lambda_c = 0.87$ (@exr:shth-hamilton-six). A window that shrinks like $1/\ln n$ needs a large $n$ before you see it.

D4 reports a preprint of OpenAI, dated 23 September 2026 [@openai2026]. It claims a proof of a conjecture of Talagrand on a fractional form of $q$, with a formal proof in Lean. D4 notes that it is not refereed, and this chapter does not use it (@sec:kkc-open).

## Global functions

For small $p$ the proof of @thm:shth-kkl loses strength. The cause is the hypercontractive inequality: @prop:hypc-biased-noise needs $\rho \le \lambda^{1/4}/2$, and $\lambda = p$ is small. This loss cannot be avoided for all functions. For the dictator $F(x) = x_1$, $\lVert F \rVert_2 = \sqrt{p}$ and $T_\rho F \ge \rho x_1$, so $\lVert T_\rho F \rVert_4 \ge \rho \, p^{1/4}$. Thus $\lVert T_\rho F \rVert_4 \le \lVert F \rVert_2$ forces $\rho \le p^{1/4}$ [@keevashlifshitzlongminzer2023].

Keevash, Lifshitz, Long and Minzer avoid the loss for functions that no small set of coordinates controls. For $f \colon \{0, 1\}^n \to \mathbb{R}$ and $S \subseteq [n]$, let $f_{S \to x}$ be $f$ with the coordinates in $S$ fixed to $x \in \{0, 1\}^S$. Their *generalised influence* is
$$ I_S(f) = \mathbb{E}_{\mu_p}\Big[\Big(\sum_{x \in \{0, 1\}^S} (-1)^{|S| - |x|} f_{S \to x}\Big)^2\Big] . $$
For $S = \{i\}$ and $f = 1_A$ this is $\operatorname{Inf}_i^{(p)}[A]$. The function has *$\beta$-small generalised influences* if $I_S(f) \le \beta \, \mathbb{E}[f^2]$ for all $S \subseteq [n]$. The set $S = \emptyset$ is included and $I_\emptyset(f) = \mathbb{E}[f^2]$, so $\beta \ge 1$ unless $f = 0$. *Small* means that $\beta$ does not grow when $p \to 0$. Their Theorem 1.3 says: if $0 < p \le \frac{1}{2}$ and $f$ has $\beta$-small generalised influences, then $\lVert T_{1/5} f \rVert_4 \le \beta^{1/4} \lVert f \rVert_2$ [@keevashlifshitzlongminzer2023]. Their $T_\rho$ is the noise operator of Chapter 6, and the value $\rho = \frac{1}{5}$ does not depend on $p$.

From this they also get an upper bound on $p_c$ for up-sets that no small set of coordinates controls (their Theorem 1.6). We do not state its exact form, and we do not prove these results.

## Friedgut's conjecture

Friedgut conjectured that @thm:shth-friedgut holds for every monotone function, not only for graph properties. The book of O'Donnell states the conjecture in this form and shows that the monotone condition cannot be dropped [@odonnell2014, Section 10.5 and Exercise 10.38].

Liu and Meng posted a preprint, arXiv:2609.00240, that claims a proof; version 2 is dated 6 November 2026 [@liumeng2026]. Their Theorem 1.2 says this. There is an absolute constant $C$ with this property. Let $n \ge 1$, $K > 0$, $0 < p \le \frac{1}{2}$ and $0 < \varepsilon < 1$, and let $A$ be an up-set with $2p(1 - p) \, \mathbf{I}^{(p)}[A] \le K$. Then some monotone DNF formula $g$ of width at most $\exp(C(K + 1)^2/\varepsilon^2)$ has $\mu_p(A \mathbin{\triangle} \{g = 1\}) \le \varepsilon$. They write that a reduction for large $p$ then gives the conjecture for all $p$. They also report a Lean formalization of Theorem 1.2 and of the conjecture. At the check date the preprint is not refereed, and we checked neither its proof nor the Lean code.

This chapter used influences one coordinate at a time, and their sum. Chapter 9 asks what a function looks like when all its influences are small at once.

::: check chk:shth-known

1. Why does @thm:shth-friedgut-kalai not decide whether Hamilton cycles have a sharp threshold?
2. Let $F(x) = x_1$ on $\{0, 1\}^n$ under $\mu_p$. Find $T_\rho F$ exactly, and show that $\lVert T_\rho F \rVert_4 > \lVert F \rVert_2$ when $\rho > p^{1/4}$.
3. Liu and Meng assume $2p(1 - p) \, \mathbf{I}^{(p)}[A] \le K$. Write this condition with the total influence of O'Donnell.
:::
