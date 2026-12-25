---
title: The best exponent
---

The continued fraction of $\sqrt[3]2 = 1.259921\ldots$ begins with $[1; 3, 1, 5, 1, 1, 4, 1, 1, 8, 1, 14, 1, 10, 2, \dots]$. For a fraction $p/q$ with $q \geq 2$ we call the number $e$ with $\lvert\sqrt[3]2 - p/q\rvert = q^{-e}$ the *exponent* of the fraction.

::: example ex:drot-convergents (The first exponents of the cube root of two)
The convergents $\frac43$, $\frac54$, $\frac{29}{23}$, $\frac{34}{27}$ and $\frac{63}{50}$ have the exponents $2.3772\ldots$, $3.3276\ldots$, $2.2199\ldots$, $2.2211\ldots$ and $2.4147\ldots$ Later the exponents come closer to $2$. The convergent with $q_{12} = 76504$ has $2.2155\ldots$, and the one with $q_{34} = 57348453460122131$ has $2.1627\ldots$, because the next partial quotient is $a_{35} = 534$.
:::

By @thm:cfr-error a convergent of $\xi$ with $n \geq 1$ satisfies $\lvert\xi - p_n/q_n\rvert < 1/(q_nq_{n+1}) < 1/(a_{n+1}q_n^2)$. So its exponent is above $2$, and it is large when the next partial quotient is large compared with $q_n$. The exponent $3.33$ of $\frac54$ comes from $a_3 = 5$ with $q_2 = 4$.

@fig:drot-convergents compares the exponents with the theorems of Chapter 7 for degree $3$ (@ex:dsie-five-exponents).

## Roth's theorem

A number chosen at random behaves like this too. Let $\nu > 2$. The numbers $\xi \in [0, 1]$ with $\lvert\xi - p/q\rvert < q^{-\nu}$ for some $p$ and a given $q$ have a measure of at most $2(q + 1)q^{-\nu}$. The sum over all $q \geq Q$ goes to $0$ as $Q \to \infty$, so the $\xi$ with infinitely many such fractions have measure $0$. With @prop:cfr-dirichlet, almost every real number has the irrationality exponent $2$ (@def:dcfr-irrationality-exponent). Roth proved that every algebraic irrational number has it too [@roth1955].

::: theorem thm:drot-roth (Roth) {lean="none: Mathlib has Liouville.transcendental and LiouvilleWith, but no theorem beyond Liouville's"}
Let $\alpha$ be a real algebraic number that is not rational, and let $\varepsilon > 0$. Then only finitely many fractions $p/q$ with integers $p$ and $q \geq 1$ satisfy
$$ \left\lvert\alpha - \frac pq\right\rvert < \frac1{q^{2+\varepsilon}} . $$ {#eq:drot-roth}
:::

This is **Roth's theorem on approximation**. Here "finitely many fractions" means finitely many rational numbers. Finitely many pairs $(p, q)$ is the same. If $kp'/kq'$ satisfies @eq:drot-roth, then so does $p'/q'$ in lowest terms, and for a fixed $p'/q'$ the inequality $\lvert\alpha - p'/q'\rvert < (kq')^{-2-\varepsilon}$ fails for large $k$.

The exponent $2$ is the best possible, since every irrational $\xi$ has infinitely many fractions with $\lvert\xi - p/q\rvert < q^{-2}$ (@prop:cfr-dirichlet). So Roth's theorem says $\mu(\alpha) = 2$, and the $\varepsilon$ cannot be removed (@exr:drot-epsilon-zero). For a quadratic number Liouville's inequality is stronger (@exr:drot-quadratic).

For the partial quotients of $\alpha$ the theorem says that for each $\varepsilon > 0$ we have $a_{n+1} \leq q_n^\varepsilon$ for all large $n$ (@thm:dcfr-exponent with $\mu(\alpha) = 2$).

::: remark rem:drot-bounded (Bounded partial quotients)
A quadratic irrational has a periodic continued fraction (@thm:cfr-lagrange-periodic), so its partial quotients are bounded. For a real algebraic number of degree at least $3$ nobody has decided the question. On 2026-12-24, in the refereed literature that we know, no such number is known to have bounded partial quotients, and none to have unbounded ones. Almost every real number has unbounded partial quotients, by the first statement of @exr:drot-almost-all and Chapter 11.
:::

## Algebraic integers

The proof is simpler if $\alpha$ is an algebraic integer. Let $f(x) = a_nx^n + \dots + a_0$ be the primitive minimal polynomial of $\alpha$ in $\mathbb{Z}[x]$, with $a = a_n \geq 1$. Then $a\alpha$ is a root of
$$ a^{n-1}f\Bigl(\frac xa\Bigr) = x^n + a_{n-1}x^{n-1} + a_{n-2}a\,x^{n-2} + \dots + a_0a^{n-1} , $$
which is monic with integer coefficients and irreducible. So $a\alpha$ is an algebraic integer of degree $n$.

::: lemma lem:drot-integer (Reduction to algebraic integers) {lean="none: for this chapter only"}
If @thm:drot-roth holds for all real algebraic integers of degree at least $2$, then it holds for all real algebraic irrational numbers.
:::

::: proof
Let $\alpha$ and $a$ be as above, and suppose that @eq:drot-roth has infinitely many solutions $p/q$ for some $\varepsilon > 0$. For each of them
$$ \left\lvert a\alpha - \frac{ap}q\right\rvert < \frac a{q^{2+\varepsilon}} \leq \frac1{q^{2+\varepsilon/2}} \qquad\text{once } q^{\varepsilon/2} \geq a . $$
Only finitely many solutions have $q < a^{2/\varepsilon}$, because for each $q$ at most two fractions $p/q$ lie in an open interval of length $2q^{-2}$. So infinitely many rational numbers $ap/q$ satisfy @eq:drot-roth for the algebraic integer $a\alpha$ with $\frac\varepsilon2$ in place of $\varepsilon$. Distinct numbers $p/q$ give distinct numbers $ap/q$. This contradicts the theorem for $a\alpha$.
:::

From now on, up to Section 8.7, $\alpha$ is a real algebraic integer of degree $n \geq 2$, with the monic minimal polynomial $f \in \mathbb{Z}[x]$.

## The plan

The proof has four steps, and @fig:drot-plan shows them in the order of the choices.

1. *A polynomial.* Build $P \in \mathbb{Z}[x_1, \dots, x_m]$ with small coefficients and a large index at $(\alpha, \dots, \alpha)$ (Sections 8.2 to 8.4).
2. *Small values.* At $m$ good fractions $P$ has a large index too, because a nonzero value would be smaller than its denominator allows (Section 8.5).
3. *Roth's lemma.* An integer polynomial has no large index at a point with large denominators, if its degrees fall quickly (Section 8.6).
4. *The choices.* Choose $m$, the fractions and the degrees so that steps 2 and 3 contradict each other (Section 8.7).

::: figure fig:drot-plan {fig=t8-drot-plan width=0.95}
The plan of the proof. The choices run from left to right: $\varepsilon$ and the degree $n$ fix $m$, then come the fractions, and the degrees come last. The two bounds for the index meet on the right.
:::

Step 3 is the new idea of Roth. Thue and Siegel used two variables, where a determinant does the work of step 3 (@lem:dsie-nonvanishing).

::: check chk:drot-opening
1. Find the exponent of the convergent $\frac{29}{23}$ of $\sqrt[3]2$ to two places, and compare it with the bound $2 + \log a_4/\log q_3$, roughly.
2. Find the number $a$ of @lem:drot-integer for $\alpha = \frac{\sqrt2}3$, and the monic minimal polynomial of $a\alpha$.
3. Does @thm:drot-roth say anything about the fractions with $q^{2+\varepsilon}\lvert\alpha - p/q\rvert < 10$?
:::
