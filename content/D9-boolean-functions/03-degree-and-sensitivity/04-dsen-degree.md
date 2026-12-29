---
title: The degree
---

Let $f$ be $-1$ when all three bits are equal and $1$ otherwise. Exactly 2 of the 8 points are all equal, and the products $x_1 x_2$, $x_1 x_3$ and $x_2 x_3$ are all $1$ there. At the other points one of the products is $1$ and two are $-1$. So

$$ f(x) = \frac{1}{2} - \frac{1}{2} \big( x_1 x_2 + x_1 x_3 + x_2 x_3 \big) , $$

which gives $\frac{1}{2} - \frac{3}{2} = -1$ and $\frac{1}{2} + \frac{1}{2} = 1$. The polynomial has degree 2, but a decision tree must read all three bits: after two equal answers the third bit decides. So the degree can be smaller than the depth. The coefficients are multiples of $\frac{1}{2}$. This section shows that such integrality is the rule, and draws a strong conclusion from it.

::: definition def:dsen-degree (Fourier degree) {lean="none: planned for Math3/D9/Ch03Sensitivity.lean, which is not written yet"}
The **Fourier degree** $\deg f$ of a nonzero function $f \colon \{-1, 1\}^n \to \mathbb{R}$ is the largest size $|S|$ with $\hat{f}(S) \ne 0$. For the zero function we put $\deg 0 = 0$.
:::

This is the degree of @sec:wcub-expansion, the degree of the multilinear polynomial of $f$. A nonzero constant has degree 0. A Boolean function has a degree from $0$ to $n$, and degree 0 only if it is constant. A coordinate $i$ is *relevant* for $f$, or $f$ *depends* on $i$, if $f(x^{\oplus i}) \ne f(x)$ for some $x$. A function of degree $d$ can have many more than $d$ relevant coordinates: the selector has degree 2 and three relevant coordinates.

## Granularity

::: proposition prop:dsen-granularity (The coefficients are dyadic) {lean="none: planned for Math3/D9/Ch03Sensitivity.lean, which is not written yet"}
Let $f$ be a Boolean function with $\deg f = d \ge 1$. Then each coefficient $\hat{f}(S)$ is an integer multiple of $2^{1-d}$. Moreover $\mathbf{I}[f] \le d$.
:::

::: proof
Plan: write $f$ in the bits $0$ and $1$, where the polynomial has integer coefficients. Then change back to signs, which costs one factor $\frac{1}{2}$ for each variable of a monomial.

Let $w_i = \frac{1}{2}(1 - x_i)$, so $w_i = 1$ when $x_i = -1$ and $w_i = 0$ when $x_i = 1$, and let $F = \frac{1}{2}(1 - f)$, with values $0$ and $1$. For a point $a \in \{0, 1\}^n$, the indicator of $a$ is the product of the factors $w_i$ for $a_i = 1$ and $1 - w_i$ for $a_i = 0$. So

$$ F = \sum_{a} F(a) \prod_{i \colon a_i = 1} w_i \prod_{i \colon a_i = 0} (1 - w_i) = \sum_{T \subseteq [n]} c_T \prod_{i \in T} w_i , $$

after we multiply out. The products have integer coefficients, so each $c_T$ is an integer.

Next we show $c_T = 0$ for $|T| > d$. The expansion of $F = \frac{1}{2} - \frac{1}{2} f$ in the $x_i$ has degree at most $d$. Put $x_i = 1 - 2 w_i$ into it and multiply out. We get a second multilinear polynomial in the $w_i$ of degree at most $d$, with the same values as $F$ on $\{0, 1\}^n$. Two multilinear polynomials in the $w_i$ with the same values on $\{0, 1\}^n$ are equal. Indeed, put $w_i = \frac{1}{2}(1 - x_i)$ into their difference; this gives a multilinear polynomial in the $x_i$ that is $0$ on the cube, and it is the zero polynomial by @thm:wcub-expansion. The substitution has the inverse $x_i = 1 - 2 w_i$, so it maps a nonzero polynomial to a nonzero one, and the difference is $0$. So $c_T = 0$ for $|T| > d$.

Now go back to signs. For each $T$,

$$ \prod_{i \in T} w_i = 2^{-|T|} \prod_{i \in T} (1 - x_i) = 2^{-|T|} \sum_{U \subseteq T} (-1)^{|U|} \chi_U . $$

Collect the terms at $\chi_S$: $\hat{F}(S) = (-1)^{|S|} \sum_{T \supseteq S, |T| \le d} c_T 2^{-|T|}$, an integer multiple of $2^{-d}$. Finally $f = 1 - 2F$. For $S \ne \emptyset$ we get $\hat{f}(S) = -2 \hat{F}(S)$, a multiple of $2^{1-d}$. For $S = \emptyset$ we get $\hat{f}(\emptyset) = 1 - 2 \hat{F}(\emptyset)$, and $1$ is a multiple of $2^{1-d}$ because $d \ge 1$.

For the second claim, @prop:infl-fourier and Parseval's identity @thm:wcub-parseval give $\mathbf{I}[f] = \sum_S |S| \hat{f}(S)^2 \le d \sum_S \hat{f}(S)^2 = d$.
:::

The proof shows more: $F$ has the same degree $d$ in the bits $0$ and $1$ as $f$ has in the signs. For $|S| = d$ the formula gives $\hat{F}(S) = (-1)^d 2^{-d} c_S$, so some $c_S$ with $|S| = d$ is not $0$. So it does not matter in which code we measure the degree.

The condition $d \ge 1$ matters: the constant $1$ has degree 0 and the coefficient $1$, which is not a multiple of $2^{1-0} = 2$. The condition that $f$ is Boolean matters too: the function $\frac{1}{3} x_1$ has degree 1 and a coefficient that is no multiple of $1$. For the examples, $\mathrm{Maj}_3$ has degree 3 and coefficients $\pm \frac{1}{2}$, multiples of $\frac{1}{4}$. The address function on $2 + 4$ bits has degree 3 and coefficients $\pm \frac{1}{4}$ (@exr:wcub-address), multiples of $\frac{1}{4}$.

## Few relevant coordinates

The second tool is a lemma about polynomials that are not zero: a polynomial of low degree cannot vanish on almost all of the cube.

::: lemma lem:dsen-nonzero (A nonzero polynomial is often nonzero) {lean="none: planned for Math3/D9/Ch03Sensitivity.lean, which is not written yet"}
Let $p \colon \{-1, 1\}^n \to \mathbb{R}$ be a nonzero function of degree at most $d$. Then $\Pr_x[p(x) \ne 0] \ge 2^{-d}$.
:::

::: proof
We use induction on $n$, for all $d$ at once. For $n = 0$ the function $p$ is a nonzero constant, and the probability is $1 \ge 2^{-d}$.

Let $n \ge 1$. Collect the terms of the expansion of $p$ with and without $x_n$: $p = x_n q + r$, where $q$ and $r$ are polynomials in $x_1, \dots, x_{n-1}$, with $\deg r \le d$, and $\deg q \le d - 1$ if $d \ge 1$. If $d = 0$, then $q = 0$. Fixing $x_n = 1$ gives $r + q$, and fixing $x_n = -1$ gives $r - q$. Each value of $x_n$ has probability $\frac{1}{2}$, so

$$ \Pr[p \ne 0] = \frac{1}{2} \Pr[r + q \ne 0] + \frac{1}{2} \Pr[r - q \ne 0] . $$

Both $r + q$ and $r - q$ have degree at most $d$, and they are not both $0$, since then $q = r = 0$ and $p = 0$. If both are nonzero, each probability is at least $2^{-d}$ by induction, and so is their mean. If $r - q = 0$, then $d \ge 1$, since for $d = 0$ the two functions are equal. Now $r + q = 2q$ is nonzero with degree at most $d - 1$. By induction its probability is at least $2^{1-d}$, and half of it is $2^{-d}$. The case $r + q = 0$ is the same with $r - q = -2q$.
:::

The bound is sharp: $\prod_{i=1}^d \frac{1}{2}(1 - x_i)$ has degree $d$ and is nonzero only on the $2^{n-d}$ points with $x_1 = \dots = x_d = -1$.

For the next theorem we use the derivative of @def:infl-derivative, $D_i f(x) = \frac{1}{2} \big( f(x^{i \to 1}) - f(x^{i \to -1}) \big)$. In the expansion, the terms $\hat{f}(S) \chi_S$ with $i \notin S$ cancel in this difference, and those with $i \in S$ give

$$ D_i f = \sum_{S \ni i} \hat{f}(S) \, \chi_{S \setminus \{i\}} . $$ {#eq:dsen-derivative}

::: theorem thm:dsen-nisan-szegedy (Nisan and Szegedy) {lean="none: planned for Math3/D9/Ch03Sensitivity.lean, which is not written yet"}
Let $f$ be a Boolean function of degree $d \ge 1$. Then each influence $\operatorname{Inf}_i[f]$ is $0$ or at least $2^{1-d}$, and $f$ has at most $d \, 2^{d-1}$ relevant coordinates.
:::

::: proof
For Boolean $f$ the derivative $D_i f$ takes the values $0$ and $\pm 1$, and $D_i f(x) \ne 0$ exactly when $i$ is sensitive at $x$. So $\operatorname{Inf}_i[f] = \Pr_x[D_i f(x) \ne 0]$ by @def:infl-influence. By @eq:dsen-derivative, $D_i f$ has degree at most $d - 1$. If $i$ is relevant, then $D_i f$ is not zero, and @lem:dsen-nonzero gives $\operatorname{Inf}_i[f] \ge 2^{1-d}$. If $f$ has $r$ relevant coordinates, then

$$ r \, 2^{1-d} \le \sum_i \operatorname{Inf}_i[f] = \mathbf{I}[f] \le d $$

by @prop:dsen-granularity. So $r \le d \, 2^{d-1}$.
:::

For $d = 1$ the bound is 1: a Boolean function of degree 1 depends on one coordinate. For $d = 2$ it is 4, and the function $\frac{1}{2}(x_1 x_2 + x_1 x_3 + x_2 x_4 - x_3 x_4)$ of degree 2 depends on all four coordinates. The address function on $2 + 4$ bits has degree 3 and 6 relevant coordinates, and the bound is $3 \cdot 4 = 12$.

How good is the bound? The address function on $k + 2^k$ bits is $\sum_a 1_{\{a\}}(x) \, y_a$ over the $2^k$ addresses $a$. Each term has degree $k + 1$, with a top coefficient $\pm 2^{-k}$ at its own set of coordinates, so the function has degree $d = k + 1$ and $k + 2^{k}$ relevant coordinates. This is more than $2^{d-1}$. So the order $2^d$ is right, and only the factor $d$ is in doubt. J. Chiarelli, P. Hatami and M. Saks removed it: every Boolean function of degree $d$ has at most $6.614 \cdot 2^d$ relevant coordinates [@chiarellihatamisaks2020]. The volume does not prove this.

Our program checks the theorem and the bound $\operatorname{Inf}_i[f] \ge 2^{1-d}$ for all Boolean functions on at most 4 bits and for random functions on 5 and 6 bits.

::: check chk:dsen-degree

1. Find the degree of $\mathrm{AND}_3$ and check that its coefficients are multiples of $2^{1-3}$.
2. Can a Boolean function on 10 bits have degree 2 and depend on 5 coordinates?
3. Check @lem:dsen-nonzero for $p = x_1 + x_2$, of degree 1.
:::
