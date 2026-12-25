---
title: Exercises
---

::: exercise exr:lunr-zeta-eight {level=1}
Find $e$ and $f$ of $\mathbb{Q}_p(\zeta_8)$ for $p = 2, 3, 7$ and $17$.
:::

::: exercise exr:lunr-sqrt-three {level=1}
Show that $3 + \sqrt3$ is a uniformizer of $\mathbb{Q}_2(\sqrt3)$, and find its Eisenstein polynomial. Then write $2 = u(3 + \sqrt3)^2$ with a unit $u$.
:::

::: exercise exr:lunr-seven {level=1}
Which of the fields $\mathbb{Q}_7(\sqrt d)$ for $d = -1, 3, 5, 7, 14, 50, 98$ are ramified, which are unramified of degree $2$, and which are equal to $\mathbb{Q}_7$? Which of them are equal to each other?
:::

::: exercise exr:lunr-five {level=1}
Find the smallest integer $d > 0$ such that $\mathbb{Q}_5(\sqrt d)$ is the unramified quadratic extension of $\mathbb{Q}_5$. Write a root of unity of order $3$ in the form $a + b\sqrt d$ with $a, b \in \mathbb{Z}_5$, and compute $a$ and $b$ modulo $25$.
:::

::: exercise exr:lunr-zeta-twelve {level=2}
Find $e$ and $f$ of $\mathbb{Q}_p(\zeta_{12})$ for $p = 2, 3$ and $5$. Then factor $\Phi_{12}(x) = x^4 - x^2 + 1$ over $\mathbb{Q}_5$.
:::

::: exercise exr:lunr-cyclotomic-norm {level=2}
1. Let $\zeta$ be a root of unity of order $p^n$ and $1 \leq m \leq n$. Show that the norm of $1 - \zeta$ from $\mathbb{Q}_p(\zeta)$ to $\mathbb{Q}_p(\zeta_{p^m})$ is $1 - \zeta^{p^{n - m}}$.
2. Let $m$ be divisible by two different primes, and let $\zeta \in \bar{\mathbb{Q}}_p$ be a root of unity of order $m$. Show that $1 - \zeta$ is a unit.
:::

::: exercise exr:lunr-coprime-roles {level=2}
Let $K$ be complete with a discrete valuation. Let $L/K$ be totally ramified of degree $n$, and let $M/K$ be unramified of degree $r$, both in $\bar K$. Show that $L \cap M = K$, that $[LM : K] = nr$, that $LM/M$ is totally ramified and that $LM/L$ is unramified.
:::

::: exercise exr:lunr-cubic-seven {level=2}
Show that $x^3 - 2$ and $x^3 - 5$ define the same extension of $\mathbb{Q}_7$, and write $\sqrt[3]5$ with $\sqrt[3]2$. Do $x^3 - 7$ and $x^3 - 14$ define the same extension? How many extensions of degree $3$ does $\mathbb{Q}_7$ have?
:::

::: exercise exr:lunr-quartic-five {level=2}
List all totally ramified extensions of $\mathbb{Q}_5$ of degree $4$ in $\bar{\mathbb{Q}}_5$. Show that all of them are Galois and cyclic. Which of them contain $\sqrt5$, and which of them is $\mathbb{Q}_5(\zeta_5)$?
:::

::: exercise exr:lunr-hidden-part {level=2}
1. Find the largest unramified extension of $\mathbb{Q}_3$ in $\mathbb{Q}_3(\sqrt3, \sqrt{-3})$ and of $\mathbb{Q}_2$ in $\mathbb{Q}_2(\sqrt3, \sqrt7)$.
2. Let $K$ be a local field with odd residue characteristic. Show that the composite of two different ramified quadratic extensions always has $e = f = 2$. Is this also true for $K = \mathbb{Q}_2$?
:::

::: exercise exr:lunr-count-tame {level=3}
Let $n$ be prime to $p$. Show that $\bar{\mathbb{Q}}_p$ contains exactly $\sigma(n)$ extensions of $\mathbb{Q}_p$ of degree $n$, where $\sigma(n)$ is the sum of the positive divisors of $n$.
:::

::: exercise exr:lunr-tame-splitting {level=3}
Let $K$ be a local field with $q$ elements in the residue field, let $e$ be prime to $q$, and let $r$ be the order of $q$ in $(\mathbb{Z}/e)^\times$. Let $M$ be the splitting field of $x^e - \pi$.

1. Show that $\operatorname{Gal}(M/K)$ has $er$ elements, and that it is isomorphic to the group of the maps $j \mapsto cj + b$ of $\mathbb{Z}/e$ to itself, where $b \in \mathbb{Z}/e$ and $c$ is a power of $q$.
2. When is this group abelian?
:::

::: exercise exr:lunr-not-complete {level=3}
Let $K$ be a local field. Show that $K^{ur}$ is not complete, with the Baire category theorem.
:::

::: exercise exr:lunr-degree-p {level=3}
Let $p$ be an odd prime. Show that $\mathbb{Q}_p(\zeta_{p^2})$ contains exactly one extension of $\mathbb{Q}_p$ of degree $p$, and that it is totally ramified. Find an Eisenstein polynomial for $p = 3$, and compute $d(L)$.
:::

::: exercise exr:lunr-mass-tame {level=3}
Let $K$ be a local field with $q$ elements in the residue field, and let $n$ be prime to $q$. Let $g(x)$ be an Eisenstein polynomial of degree $n$ with the constant term $a_0$.

1. Show that a root of $g(x)$ generates a field that is isomorphic to $K(\sqrt[n]{-a_0})$.
2. Prove the formula @eq:lunr-share for the share of each class, and @thm:lunr-mass, for this $n$.
:::

::: exercise exr:lunr-mass-two {level=4 source=serre1978}
Prove the mass formula for $n = 2$ and each local field $K$ of characteristic $0$. For residue characteristic $2$ let $e = v_K(2)$, and proceed as follows.

1. Let $u$ be a unit. Compute $d(L)$ for $L = K(\sqrt{\pi u})$.
2. Let $c = 1 + \pi^{2j + 1}u$ with a unit $u$ and $0 \leq j < e$. Show that $K(\sqrt c)$ is totally ramified with $d(L) = 2(e - j)$.
3. Let $G_i$ be the image of $U_K^{(i)}$ in $U_K/U_K^2$. Show that $G_{2j} = G_{2j + 1}$ and $[G_{2j + 1} : G_{2j + 2}] = q$ for $0 \leq j < e$. Show that $G_{2e}$ has two elements. Count the classes in each step, and compute the sum.
:::

::: exercise exr:lunr-compute-cubic {level=2 compute=true}
Write a program for @alg:lunr-roots, or use the package. List the totally ramified cubic extensions of $\mathbb{Q}_2$, $\mathbb{Q}_3$ and $\mathbb{Q}_5$, and check the mass formula. How many subfields of degree $3$ does $\bar{\mathbb{Q}}_p$ have for these $p$? Then do the same for the totally ramified quartic extensions of $\mathbb{Q}_2$.
:::

::: exercise exr:lunr-lean-cube-roots {level=2 lean=true}
Prove in Lean that $x^2 + x + 1$ is irreducible over $\mathbb{Q}_2$. Then the roots generate the unramified quadratic extension.
:::

::: lean exr:lunr-lean-cube-roots
:::

## Talk about it

- Take the seven quadratic extensions of $\mathbb{Q}_2$ in @fig:lunr-opening. Which one would you call the easiest, and why? Compare your answer with $\mathbb{Q}(\sqrt5)$ and $\mathbb{Q}(i)$, where $2$ is inert and ramified.
- A friend says that "unramified" means "without interest". Give two arguments against this, one with roots of unity and one with norms.
- Over $\mathbb{Q}$ there are infinitely many quadratic fields, and over $\mathbb{Q}_p$ there are only finitely many. Which property of $\mathbb{Q}_p$ makes the difference? Where does the proof of @thm:lunr-finitely-many use it?
- *Teach it.* Explain in five minutes how to read off $e$ from an Eisenstein polynomial. Use $x^3 - 2$ over $\mathbb{Q}_2$ and one picture, and let your listener test a polynomial of their own.
- Project: make a card for each extension of $\mathbb{Q}_3$ of degree at most $3$. Write on it a polynomial, $e$, $f$, $d(L)$ and the number of automorphisms. Sort the cards in different ways, and use them to check the mass formula.
