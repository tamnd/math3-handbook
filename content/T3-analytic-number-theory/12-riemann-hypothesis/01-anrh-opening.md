---
title: The statement and the evidence
---

The first zeros in the critical strip have the heights 14.1347, 21.0220 and 25.0109, and all three have the real part $\frac12$. The [[riemann-hypothesis|Riemann hypothesis]] says that every nontrivial zero $\rho = \beta_\rho + i\gamma_\rho$ of $\zeta(s)$ has $\beta_\rho = \frac12$. The [[generalized-riemann-hypothesis|generalized Riemann hypothesis]] says the same for the functions $L(s, \chi)$ of all characters $\chi$ (@def:anzr-grh). Neither has a refereed proof or disproof as of December 2026. A preprint of OpenAI, dated December 11, 2026, claims both, and the same statement for the zeta function of every number field [@openai2026da]. It is not refereed at the time of writing, and this chapter does not use it.

## Four points or two

The zeros have two symmetries (@prop:anzf-zeros). With $\rho$ also $\bar\rho$ and $1 - \rho$ are zeros, and so is $1 - \bar\rho$. On the line $1 - \bar\rho = \rho$, and the zeros come in pairs. A zero off the line would come with three others, as in @fig:anrh-opening. Two of these four have the same height, at the same distance from the line on both sides.

A simple zero on the line cannot leave the line when we change the function a little and keep the symmetry. So a sign change of the real function $Z(t)$ of @eq:gz-hardy-z proves a zero *on* the line, not only near it.

## What a computation can show

In Chapter 7 we counted the 649 zeros with $0 < \gamma_\rho \le 1000$, and we found 649 sign changes of $Z$. So the hypothesis is true up to the height 1000. The same plan works for every height. In 2021 Platt and Trudgian published the current record: the hypothesis is true for all $|\gamma_\rho| \le 3 \cdot 10^{12}$ [@platttrudgian2021]. Such a computation is a proof for the zeros up to $T$. It could also disprove the hypothesis. But it cannot prove it, because there are infinitely many zeros (@cor:anzf-infinitely-many).

Are the known zeros good evidence? A failure is more likely where the function $S(T)$ of @def:anxf-argument is large. It grows slowly, so we have seen only its first values. The conjecture of Mertens in the next section was also true in all tables, and it is false.

## What this chapter proves

The table separates what we prove from what we only state. Each stated result has its source in the text.

| Result | Status | Section |
| --- | --- | --- |
| The hypothesis is equivalent to $M(x) = O_\varepsilon(x^{1/2 + \varepsilon})$ | proved | 12.2 |
| Forms for $\psi$, $\pi$ and the least common multiple | proved | 12.2 |
| Criteria of Robin and Lagarias, Mertens' conjecture is false | stated | 12.2 |
| Infinitely many zeros lie on the line (Hardy) | proved | 12.3 |
| A positive share of the zeros lies on the line (Selberg, Levinson, Conrey) | stated | 12.3 |
| $N(\sigma, T) = O(T^{4\sigma(1 - \sigma)} (\log T)^6)$ (Carlson) | proved | 12.4 |
| Bounds of Ingham, Huxley, Guth and Maynard | stated | 12.4 |
| Primes in $(x, x + x^\theta]$ for some $\theta < 1$ (Hoheisel) | proved | 12.5 |
| The same for each $\theta > \frac34$ | proved from a stated region | 12.5 |
| The hypothesis implies the Lindelöf hypothesis | proved | 12.6 |
| The Lindelöf hypothesis in terms of zeros (Backlund) | stated | 12.6 |
| Turing's method, with a bound for the integral of $S(t)$ | proved | 12.7 |
| The least nonresidue modulo $p$ is $O(\log^2 p)$ under the generalized hypothesis (Ankeny) | proved | 12.8 |
| Bach's constants, Miller's test, pair correlation, the constant of de Bruijn and Newman | stated | 12.8 |

::: check chk:anrh-opening
1. Suppose that $0.6 + 100i$ were a zero. Which other zeros would follow?
2. A program finds 28 sign changes of $Z(t)$ for $0 < t \le 100$, and $N(100) = 29$. What do you know about the zero that is missing?
:::
