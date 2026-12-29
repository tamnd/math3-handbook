---
title: The invariance principle
---

The proof of @prop:gsip-sums replaced one variable at a time and paid for each step with a third moment. For a polynomial of higher degree the same plan works, with two changes. The polynomial is not linear in all its variables at once, but it is linear in each single variable, and that is enough for the Taylor step. The size of the step is no longer $\lvert a_t \rvert$ times a variable, but a polynomial of degree $k$, and the lemma of Bonami bounds its moments.

## Influences of a multilinear polynomial

In this section a multilinear polynomial is a formal object $F(x) = \sum_{\lvert S \rvert \le k} c_S \, x^S$, with real coefficients $c_S$ and $x^S = \prod_{i \in S} x_i$, as in @sec:gsip-hermite. We put into it random vectors of the following kind. A random vector $Z = (Z_1, \dots, Z_n)$ has independent coordinates, and each coordinate has
$$ \mathbb{E}[Z_i] = 0 , \qquad \mathbb{E}[Z_i^2] = 1 , \qquad \mathbb{E}[Z_i^3] = 0 , \qquad \mathbb{E}[Z_i^4] \le 9 . $$ {#eq:gsip-moments}
Uniform signs have $\mathbb{E}[Z_i^4] = 1$, standard normal variables have $3$, and a uniform variable on $[-\sqrt{3}, \sqrt{3}]$ has $\frac{9}{5}$. The coordinates need not have the same law, so a vector can have signs in some places and Gaussian variables in others. The rows $Z^{(t)}$ of @fig:gsip-replace are such mixed vectors.

::: definition def:gsip-influence (Influence in a multilinear polynomial) {lean="none: planned for Math3/D9/Ch09Invariance.lean, which is not written yet"}
Let $F = \sum_S c_S \, x^S$ be a multilinear polynomial in $n$ variables and let $t \in [n]$. The **influence in a multilinear polynomial** $F$ of the coordinate $t$ is $\operatorname{Inf}_t[F] = \sum_{S \ni t} c_S^2$.
:::

This number depends on the coefficients only, and not on the variables that we put into $F$. The next lemma says that it is the influence of @def:infl-product-influence for each vector of our kind, and it collects the moment bounds that the proof needs.

::: lemma lem:gsip-bonami (Moments of multilinear polynomials) {lean="none: planned for Math3/D9/Ch09Invariance.lean, which is not written yet"}
Let $Z$ be a random vector with independent coordinates that satisfy @eq:gsip-moments, and let $F = \sum_{\lvert S \rvert \le k} c_S \, x^S$. Then:

1. $\mathbb{E}[F(Z)^2] = \sum_S c_S^2$ and $\operatorname{Var}(F(Z)) = \sum_{S \ne \emptyset} c_S^2$;
2. the influence of the coordinate $t$ on the function $F(Z)$, in the sense of @def:infl-product-influence, is $\operatorname{Inf}_t[F]$;
3. $\mathbb{E}[F(Z)^4] \le 9^k \, \mathbb{E}[F(Z)^2]^2$;
4. $\sum_t \operatorname{Inf}_t[F] \le k \operatorname{Var}(F(Z))$.
:::

::: proof
Parts 1 and 2 are @ex:infl-multilinear, which needs only independence, mean $0$ and variance $1$. Part 3 is part 2 of @prop:hypc-biased. Each $Z_i$ has a finite fourth moment, so all the moments in it are finite. For part 4, each set $S$ is counted once for each of its $\lvert S \rvert \le k$ elements, so
$$ \sum_{t = 1}^n \operatorname{Inf}_t[F] = \sum_S \lvert S \rvert \, c_S^2 \le k \sum_{S \ne \emptyset} c_S^2 = k \operatorname{Var}(F(Z)) . $$
:::

The lemma needs the multilinear form. The polynomial $x_1^2$ is the constant $1$ on the cube, but not for a Gaussian $Z_1$ (@eq:gsip-multilinear and the remark after it).

## The theorem

The test functions now need a bound on the change of the third derivative. If $\psi$ has three continuous derivatives and $\lvert \psi'''(v) - \psi'''(w) \rvert \le M \lvert v - w \rvert$ for all $v, w$, then Taylor's formula with the integral remainder gives
$$ \Big\lvert \psi(w + d) - \sum_{j = 0}^3 \frac{\psi^{(j)}(w)}{j!} \, d^j \Big\rvert = \Big\lvert \int_0^d \big( \psi'''(w + u) - \psi'''(w) \big) \frac{(d - u)^2}{2} \, du \Big\rvert \le \frac{M d^4}{24} , $$ {#eq:gsip-taylor4}
since $\int_0^D u (D - u)^2 \, du = D^4/12$ for $D = \lvert d \rvert$. If $\psi$ has a bounded fourth derivative, then $M = \lVert \psi'''' \rVert_\infty$ works. Since $\lvert \psi'''(w) \rvert \le \lvert \psi'''(0) \rvert + M \lvert w \rvert$, integration gives $\lvert \psi^{(j)}(w) \rvert \le C (1 + \lvert w \rvert^{4 - j})$ for $0 \le j \le 3$, with a constant $C$.

::: theorem thm:gsip-invariance (Invariance principle) {lean="none: planned for Math3/D9/Ch09Invariance.lean, which is not written yet"}
Let $F = \sum_{\lvert S \rvert \le k} c_S \, x^S$ be a multilinear polynomial in $n$ variables. Let $X$ and $Y$ be random vectors in $\mathbb{R}^n$, each with independent coordinates that satisfy @eq:gsip-moments. Let $\psi : \mathbb{R} \to \mathbb{R}$ have three continuous derivatives, with $\psi'''$ Lipschitz with the constant $M$. Then
$$ \big\lvert \mathbb{E}[\psi(F(X))] - \mathbb{E}[\psi(F(Y))] \big\rvert \le \frac{M}{12} \, 9^k \sum_{t = 1}^n \operatorname{Inf}_t[F]^2 . $$ {#eq:gsip-invariance}
:::

::: proof
The two means depend only on the laws of $X$ and $Y$. So we may take $X$ and $Y$ independent of each other, on the product of the two probability spaces (@thm:fub-fubini). For $0 \le t \le n$ let $Z^{(t)} = (Y_1, \dots, Y_t, X_{t+1}, \dots, X_n)$. Then $Z^{(0)} = X$ and $Z^{(n)} = Y$, and each $Z^{(t)}$ has independent coordinates that satisfy @eq:gsip-moments. All the means below are finite, since $\lvert \psi(w) \rvert \le C (1 + w^4)$ and $F(Z^{(t)})$ has a finite fourth moment by part 3 of @lem:gsip-bonami. By the triangle inequality it is enough to show, for each $t \in [n]$,
$$ \big\lvert \mathbb{E}[\psi(F(Z^{(t-1)}))] - \mathbb{E}[\psi(F(Z^{(t)}))] \big\rvert \le \frac{M}{12} \, 9^k \operatorname{Inf}_t[F]^2 . $$ {#eq:gsip-one-step}

Fix $t$. Split the sets $S$ by whether they contain $t$, and write $F(x) = A(x) + x_t B(x)$ with
$$ A(x) = \sum_{S \not\ni t} c_S \, x^S , \qquad B(x) = \sum_{S \ni t} c_S \, x^{S \setminus \{t\}} . $$
Neither $A$ nor $B$ contains $x_t$. Put the vector $V = (Y_1, \dots, Y_{t-1}, X_{t+1}, \dots, X_n)$ into $A$ and $B$, and write $a = A(V)$ and $b = B(V)$. Then $F(Z^{(t-1)}) = a + b X_t$ and $F(Z^{(t)}) = a + b Y_t$. The variables $X_t$ and $Y_t$ are both independent of $V$.

Apply @eq:gsip-taylor4 with $w = a$ and $d = b X_t$, and take means. For $j \le 3$, independence gives $\mathbb{E}\big[ \psi^{(j)}(a) \, (b X_t)^j \big] = \mathbb{E}\big[ \psi^{(j)}(a) \, b^j \big] \, \mathbb{E}[X_t^j]$. These means are finite. Indeed $\lvert \psi^{(j)}(a) b^j \rvert \le C (1 + \lvert a \rvert^{4 - j}) \lvert b \rvert^j$, and Hölder's inequality bounds $\mathbb{E}[\lvert a \rvert^{4 - j} \lvert b \rvert^j]$ by $\mathbb{E}[a^4]^{(4 - j)/4} \, \mathbb{E}[b^4]^{j/4}$, which is finite by part 3 of @lem:gsip-bonami. The same holds for $Y_t$. Now $\mathbb{E}[X_t^j] = \mathbb{E}[Y_t^j]$ for $j = 0, 1, 2, 3$, with the values $1, 0, 1, 0$. So in the difference of the two means all the terms of the Taylor polynomial cancel, and
$$ \big\lvert \mathbb{E}[\psi(a + b X_t)] - \mathbb{E}[\psi(a + b Y_t)] \big\rvert \le \frac{M}{24} \Big( \mathbb{E}\big[ (b X_t)^4 \big] + \mathbb{E}\big[ (b Y_t)^4 \big] \Big) . $$

It remains to bound the two fourth moments. The variable $b X_t = \sum_{S \ni t} c_S \, (Z^{(t-1)})^S$ is the multilinear polynomial $x_t B(x)$, of degree at most $k$, at the vector $Z^{(t-1)}$. By parts 3 and 1 of @lem:gsip-bonami,
$$ \mathbb{E}\big[ (b X_t)^4 \big] \le 9^k \Big( \sum_{S \ni t} c_S^2 \Big)^2 = 9^k \operatorname{Inf}_t[F]^2 . $$
In the same way $b Y_t$ is $x_t B(x)$ at the vector $Z^{(t)}$, with the same bound. Together this gives @eq:gsip-one-step.
:::

For $k = 0$ the polynomial is a constant, all influences are $0$, and both sides of @eq:gsip-invariance are $0$. For $k = 1$ and $F = \sum_i a_i x_i$ the right side is $\frac{3}{4} M \sum_i a_i^4$. This is the analogue of part 1 of @prop:gsip-sums with a fourth power in place of a cube, and with one more derivative of $\psi$.

The sum of the squares of the influences is small when each influence is small. If $\operatorname{Inf}_t[F] \le \tau$ for all $t$, then part 4 of @lem:gsip-bonami gives
$$ \sum_{t = 1}^n \operatorname{Inf}_t[F]^2 \le \tau \sum_{t = 1}^n \operatorname{Inf}_t[F] \le \tau \, k \operatorname{Var}(F(X)) . $$ {#eq:gsip-sum-squares}
So for a polynomial of degree $k$ and variance at most $1$, the right side of @eq:gsip-invariance is at most $\frac{1}{12} M \, 9^k k \tau$. The factor $9^k$ grows fast. The theorem is useful only when $\tau$ is far below $9^{-k}$, and @sec:gsip-bounded chooses $k$ with this in mind.

::: example ex:gsip-fourth-moment (The fourth power for the cyclic sum)
Take $\psi(s) = s^4$. Then $\psi'''(s) = 24 s$ is Lipschitz with $M = 24$, and $\psi$ is not bounded, which the theorem allows. Let $n \ge 5$ and let $f$ be the cyclic sum of @sec:gsip-opening, with $k = 2$, $\operatorname{Inf}_t[f] = 2/n$ and $\sum_t \operatorname{Inf}_t[f]^2 = 4/n$. The theorem bounds the difference of the fourth moments by $\frac{24}{12} \cdot 81 \cdot \frac{4}{n} = \frac{648}{n}$. By @eq:gsip-cyclic-moments the true difference is $(3 + 18/n) - (3 - 2/n) = 20/n$, so the bound is about $32$ times too large. @exr:gsip-cyclic-moments derives the two moments by counting the quadruples of edges with even degrees.
:::

## What the hypotheses do

Each hypothesis has a task in the proof. Independence factors the means in the Taylor step. Mean $0$ and variance $1$ make the products $x^S$ orthonormal, so that $X$ and $Y$ give the same influences. Equal third moments cancel the cubic Taylor term, and the value $0$ is what part 2 of @prop:hypc-biased needs. For other bounded variables, part 1 of it gives a constant that depends on the smallest probability of a value (@exr:gsip-third-moment). The fourth moment at most $9$ gives the factor $9^k$. Multilinearity makes $F$ linear in each $x_t$.

The two vectors play symmetric parts, and neither has to be Gaussian. In most uses $X$ is a vector of uniform signs and $Y$ is Gaussian. Then $F(X)$ is the function $f$ on the cube with $\hat{f}(S) = c_S$, and @thm:gsip-invariance is the **invariance principle for multilinear polynomials**. A function of low degree on the cube whose coordinates all have small influences has nearly the same law as its Gaussian version, as far as smooth tests can see. The theorem is due to Mossel, O'Donnell and Oleszkiewicz [@mosselodonnelloleszkiewicz2010]. The book [@odonnell2014, Section 11.6] gives the same constant for tests with $\lvert \psi'''' \rvert \le M$.

::: check chk:gsip-invariance

1. For $F = (x_1 + x_2 + x_3 + x_4)/2$, compute the right side of @eq:gsip-invariance with $\psi(s) = s^4$.
2. Which step of the proof fails if $X_t$ has $\mathbb{E}[X_t^2] = 2$?
3. Why is the polynomial $x_t B(x)$ of degree at most $k$, and not $k - 1$?
:::
