---
title: Small partial quotients
---

A large partial quotient means a fraction that is unusually near. For some purposes we want the opposite. Zaremba studied sums over the points $\bigl(\frac kq, \{\frac{ka}{q}\}\bigr)$, $0 \leq k < q$, to compute double integrals [@zaremba1972]. These points are spread evenly in the square if the partial quotients of $a/q$ are small. So he needed, for a given $q$, a good numerator $a$.

For $q \geq 2$ let $z(q)$ be the least number $b$ such that there is a fraction $\frac aq = [0; a_1, \dots, a_n]$ in lowest terms with $a_n \geq 2$ and all $a_i \leq b$. For $q = 7$ we have $\frac27 = [0; 3, 2]$, $\frac37 = [0; 2, 3]$ and $\frac57 = [0; 1, 2, 2]$, so $z(7) = 2$. For $q = 6$ only $\frac16$ and $\frac56 = [0; 1, 5]$ are in lowest terms, so $z(6) = 5$. More values are in @fig:dcfr-zaremba.

::: figure fig:dcfr-zaremba {fig=t8-dcfr-zaremba width=1.0}
The number $z(q)$ for $2 \leq q \leq 200$. The value $5$ occurs for $q = 6, 54, 150$ only, and the value $4$ for eight $q$.
:::

Among the $199$ values in the figure there are $97$ twos and $91$ threes. Up to $q = 400$ no value is greater than $5$, and no further $q$ needs $5$. **Zaremba's conjecture** says that $z(q) \leq 5$ for every $q$. As of 2026-12-24 it is open. The best general result is about almost all $q$.

::: theorem thm:dcfr-bourgain-kontorovich (Bourgain and Kontorovich, stated) {lean="none: the proof uses exponential sums, far from Mathlib"}
There is an absolute constant $A$ such that $z(q) \leq A$ for almost all $q$. This means that the number of $q \leq X$ with $z(q) \leq A$, divided by $X$, tends to $1$ when $X \to \infty$.
:::

This is proved in [@bourgainkontorovich2014]. Their paper takes $A = 50$, and Huang showed that $A = 5$ is enough [@huang2015]. The exceptional set has density $0$, but the theorem does not say that a given $q$ is outside it.

## Sums of two such numbers

The numbers with partial quotients at most $4$ after $a_0$ form a small set. By @cor:dcfr-bounded all of them have $k(\xi) > 0$. For almost all real numbers the partial quotients are unbounded, a fact that this volume proves in Chapter 11. So the set has length $0$. But two copies of it fill the line.

::: theorem thm:dcfr-hall (Hall, stated) {lean="none: Mathlib has no sums of sets of continued fractions"}
Let $F$ be the set of the numbers $[0; a_1, a_2, \dots]$ with infinitely many partial quotients, all at most $4$. The sums $\alpha + \beta$ with $\alpha, \beta \in F$ fill the interval $[\sqrt2 - 1,\ 4\sqrt2 - 4]$. So every real number is the sum of an integer and two numbers in $F$.
:::

The proof is in [@hall1947]. The second sentence follows from the first, because the interval has the length $3\sqrt2 - 3 = 1.24\ldots > 1$. The end points are twice the least and twice the largest element of $F$.

::: remark rem:dcfr-hall-ray (Hall's ray)
Hall's theorem has a consequence for the Lagrange spectrum: it contains every number $\lambda \geq 6$. Put $a = \lfloor\lambda - (\sqrt2 - 1)\rfloor \geq 5$. Then $\lambda - a$ lies in the interval of the theorem, so $\lambda = a + \alpha + \beta$ with $\alpha = [0; b_1, b_2, \dots]$ and $\beta = [0; c_1, c_2, \dots]$ in $F$. Let the partial quotients of $\xi$ be the blocks $c_n, \dots, c_1, a, b_1, \dots, b_n$ for $n = 1, 2, 3, \dots$, one after the other. At the places of $a$ the sums of @prop:dcfr-constant tend to $\lambda$. At all other places they are less than $4 + 1 + 1 = 6$. So $1/k(\xi) = \lambda$. This part of the spectrum is called Hall's ray, and it begins below $6$ [@cusickflahive1989, Chapter 4].
:::

This result rests on a stated theorem, and we use it only in @fig:dcfr-spectrum.

::: check chk:dcfr-small
1. Compute $z(8)$ and $z(10)$.
2. Show that $z(F_n) \leq 2$ for the Fibonacci numbers $F_n$ with $n \geq 3$.
3. Compute the least and the largest element of $F$.
:::
