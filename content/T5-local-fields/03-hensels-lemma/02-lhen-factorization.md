---
title: Lifting a factorization
---

A root $a$ of a polynomial is a factor $x - a$. So a lemma on factors contains the lemma on roots. Let us try with a polynomial that has no roots modulo $5$.

::: example ex:lhen-quartic (A quartic modulo powers of 5)
Let $f(x) = x^4 + 1$ over $\mathbb{Z}_5$. The squares modulo $5$ are $0, 1, 4$, and $f(x) \equiv (x^2 + 2)(x^2 + 3)$. The factors are coprime. We look for a factorization modulo $25$ and put
$$ g = x^2 + 2 + 5s , \qquad h = x^2 + 3 + 5t . $$
Then $gh \equiv x^4 + 5(1 + s + t)x^2 + 6 + 5(3s + 2t) \pmod{25}$. This is $x^4 + 1$ exactly when $s + t \equiv -1$ and $3s + 2t \equiv -1 \pmod 5$. The solution is $s = 1$, $t = 3$, so
$$ x^4 + 1 \equiv (x^2 + 7)(x^2 + 18) \pmod{25} . $$
The two conditions are linear, and the determinant of the system is not $0$ modulo $5$. This is where the factors must be coprime. The next step uses the same system with another right side. Without end we get $x^4 + 1 = (x^2 + i)(x^2 - i)$ with the square root of $-1$
$$ i = 2 + 1 \cdot 5 + 2 \cdot 5^2 + 1 \cdot 5^3 + 3 \cdot 5^4 + \cdots \in \mathbb{Z}_5 . $$ {#eq:lhen-i}
The table in @fig:lhen-lift shows the digits after each step.
:::

::: figure fig:lhen-lift {fig=t5-lhen-lift width=0.9}
The constant terms of the two factors of $x^4 + 1$ over $\mathbb{Z}_5$, with their base $5$ digits after each step. A step fixes one more digit in each factor and does not touch the digits before it.
:::

If the value group of $K$ is dense, there is no uniformizer and no next digit. The proof below uses in place of $\pi$ a coefficient of the first error. This idea makes discrete value groups unnecessary.

::: theorem thm:lhen-factorization (Hensel's lemma for factorizations) {lean="none: Mathlib has Hensel's lemma for roots, but not for factorizations"}
Let $K$ be complete, and let $f \in \mathcal{O}[x]$ with $\bar f \neq 0$. Let $\bar f = g_1h_1$ in $k[x]$ with coprime polynomials $g_1, h_1$. Then there are $g, h \in \mathcal{O}[x]$ with
$$ f = gh , \qquad \bar g = g_1 , \qquad \bar h = h_1 , \qquad \deg g = \deg g_1 . $$ {#eq:lhen-factorization}
If $g_1$ is monic, then there is exactly one such pair with $g$ monic.
:::

This is **Hensel's lemma for factorizations**. The degree of $h$ is $\deg f - \deg g$, and it can be larger than $\deg h_1$. We cannot ask that both factors keep their degree, since $\bar f$ can have a smaller degree than $f$.

::: proof
*Plan.* We start with any lifts $g_0, h_0$, and call $c$ the largest coefficient of the two errors that we make. Then we improve the factors modulo $c^2, c^3, \dots$. Each step solves one linear equation modulo $c$. The uniqueness is @cor:lhen-unique-factors below.

*Start.* Let $m = \deg g_1$ and $d = \deg f$. We move the leading coefficient of $g_1$ to $h_1$ and assume that $g_1$ is monic. At the end a lift of it moves back. Then $\deg h_1 = \deg \bar f - m \leq d - m$. Choose $g_0, h_0 \in \mathcal{O}[x]$ with the reductions $g_1$ and $h_1$, with $g_0$ monic of degree $m$ and $\deg h_0 \leq d - m$. Since $g_1$ and $h_1$ are coprime, there are $a, b \in \mathcal{O}[x]$ with $\bar ag_1 + \bar bh_1 = 1$. The coefficients of
$$ f - g_0h_0 \qquad \text{and} \qquad ag_0 + bh_0 - 1 $$ {#eq:lhen-errors}
lie in $\mathfrak{m}$. Let $c$ be one with the largest absolute value. If $c = 0$, then $f = g_0h_0$ and we are done. Otherwise $0 < \lvert c \rvert < 1$. For polynomials, a congruence modulo $c^n$ means that all coefficients of the difference lie in $c^n\mathcal{O}$. So $f \equiv g_0h_0$ and $ag_0 + bh_0 \equiv 1 \pmod c$.

*One step.* Let $n \geq 1$, and let $g, h$ satisfy $f \equiv gh \pmod{c^n}$, $g \equiv g_0$ and $h \equiv h_0 \pmod c$, with $g$ monic of degree $m$ and $\deg h \leq d - m$. We look for $u, w \in \mathcal{O}[x]$ with $\deg u < m$ and $\deg w \leq d - m$ such that $g + c^nu$ and $h + c^nw$ are correct modulo $c^{n + 1}$. Write $f - gh = c^nr$ with $r \in \mathcal{O}[x]$ and $\deg r \leq d$. We have
$$ f - (g + c^nu)(h + c^nw) = c^n(r - gw - hu) - c^{2n}uw , $$
so it is enough that $g_0w + h_0u \equiv r \pmod c$.

We multiply $1 \equiv ag_0 + bh_0$ by $r$ and divide $br$ by the monic polynomial $g_0$. This gives $br = sg_0 + u$ with $\deg u < m$, and
$$ r \equiv arg_0 + brh_0 = (ar + sh_0)g_0 + uh_0 \pmod c . $$ {#eq:lhen-step}
Let $w$ be the polynomial $ar + sh_0$ without the terms whose coefficients lie in $c\mathcal{O}$. Then $g_0w + h_0u \equiv r \pmod c$. The polynomial $r - h_0u$ has degree at most $d$. Since $g_0$ is monic, $g_0w$ has the same leading coefficient as $w$, and this is not in $c\mathcal{O}$. So $\deg w \leq d - m$.

*Limit.* We start with $g_0, h_0$ and repeat the step for $n = 1, 2, \dots$. The factors after step $n$ differ from those before it by a multiple of $c^n$. The degrees are bounded, $\lvert c \rvert^n \to 0$ and $K$ is complete, so the coefficients converge. The ring $\mathcal{O}$ is closed in $K$. The limits $g, h \in \mathcal{O}[x]$ satisfy $f \equiv gh \pmod{c^n}$ for all $n$, so $f = gh$. They have the reductions $g_1, h_1$, and $g$ is monic of degree $m$.
:::

For a discrete value group we can also take $c = \pi$. For a dense value group there is no largest $\lvert c \rvert < 1$, but two polynomials have only finitely many coefficients, and this is enough.

## Coprime factors

The factors in the theorem are more than coprime over $K$. They generate the unit ideal of $\mathcal{O}[x]$. For this we need the [[resultant]]. If $g$ is monic of degree $m$ over a ring $A$, then $A[x]/(g)$ is a free $A$-module with the basis $1, x, \dots, x^{m - 1}$. We define
$$ \operatorname{Res}(g, h) = \det\bigl( A[x]/(g) \to A[x]/(g) , \; r \mapsto hr \bigr) . $$ {#eq:lhen-resultant}
For $A = K$ and $g = \prod(x - \alpha_i)$ over an algebraic closure this is $\prod h(\alpha_i)$, because the $h(\alpha_i)$ are the eigenvalues of the map with their multiplicities. So it agrees with @def:splf-resultant. The determinant is $1$ for $m = 0$.

::: lemma lem:lhen-coprime (Coprime reductions) {lean="none: Mathlib has the resultant, but not its link with coprime reductions over a local ring"}
Let $A$ be a commutative local ring with maximal ideal $\mathfrak{m}$ and residue field $k$. Let $g, h \in A[x]$, with $g$ monic. The reductions $\bar g, \bar h$ are coprime in $k[x]$ exactly when $\operatorname{Res}(g, h)$ is a unit of $A$. In this case there are $a, b \in A[x]$ with $ag + bh = 1$.
:::

::: proof
The reduction of $\operatorname{Res}(g, h)$ is $\operatorname{Res}(\bar g, \bar h)$. This is not $0$ exactly when multiplication by $\bar h$ is bijective on $k[x]/(\bar g)$, that is, when $\bar h$ is a unit modulo $\bar g$. An element of $A$ is a unit exactly when its reduction is not $0$. If the determinant is a unit, multiplication by $h$ on $A[x]/(g)$ is bijective, so $bh = 1$ in this ring for some $b$.
:::

::: corollary cor:lhen-unique-factors (Only one lift) {lean="none: the proof needs the lemma on coprime reductions, which this library has not stated yet"}
Let $A$ be a commutative local ring, and let $f = gh = g'h'$ in $A[x]$ with monic $g, g'$. If $\bar g = \bar g'$ and $\bar h = \bar h'$, and $\bar g, \bar h$ are coprime, then $g = g'$ and $h = h'$.
:::

::: proof
The polynomials $\bar g$ and $\bar h'$ are coprime. By @lem:lhen-coprime there are $a, b$ with $ag + bh' = 1$. So $g' = ag g' + bh'g' = g(ag' + bh)$. The monic polynomials $g$ and $g'$ have the same degree, so $g = g'$. Then $g(h - h') = 0$ with $g$ monic, and $h = h'$.
:::

This finishes the proof of @thm:lhen-factorization. The corollary needs no completeness and holds for the rings $\mathcal{O}/\pi^n$ too. So the digits in @fig:lhen-lift are forced: there is only one factorization of $x^4 + 1$ modulo $5^n$ into monic factors with the given reductions.

::: example ex:lhen-cubic-first (The first step for the cubic)
Over $\mathbb{Z}_2$ the polynomial $P(x)$ of @eq:lhen-cubic has the reduction $x^2 \cdot (x + 1)$ with coprime factors. So $P(x) = Q(x)(x - \xi)$ with $\xi \equiv 1 \pmod 2$ and a monic $Q(x) \equiv x^2$. By @eq:lhen-cubic-split and @cor:lhen-unique-factors, applied to $\mathbb{Z}/8$, we have
$$ Q(x) \equiv x(x + 2) , \qquad \xi \equiv 1 \pmod 8 . $$ {#eq:lhen-cubic-q}
More steps give $Q(x) \equiv x^2 + 170x + 56$ and $\xi \equiv 169 \pmod{256}$. The theorem says nothing about the factors of $Q(x)$, since $x^2$ is not a product of nonconstant coprime polynomials. The two roots of $Q(x)$ need @sec:lhen-several.
:::

::: pitfall pit:lhen-degree (The other factor can grow)
Let $f(x) = 5x^2 + x + 1$ over $\mathbb{Z}_5$. The reduction is $x + 1$, of degree $1$. With $g_1 = x + 1$ and $h_1 = 1$ the theorem gives $f = gh$ with $g$ monic of degree $1$. The factor $h$ reduces to $1$, but it has degree $1$ and the leading coefficient $5$. So $f(x)$ has one root in $\mathbb{Z}_5$, and the other one has the absolute value $5$. If you ask for $\deg h = \deg h_1$, no such factorization exists.
:::

::: check chk:lhen-factorization
1. Continue @ex:lhen-quartic: find the factorization of $x^4 + 1$ modulo $125$.
2. Which factorizations does @thm:lhen-factorization give for $f(x) = x^2 - 6$ over $\mathbb{Z}_5$, and which for $x^2 - 5$?
3. What does the theorem say if $g_1$ is a constant?
:::
