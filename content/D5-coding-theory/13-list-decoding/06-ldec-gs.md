---
title: The Guruswami-Sudan algorithm
---

We now put a zero of multiplicity $r$ at every received point.

::: algorithm alg:ldec-parameters (Degree and radius for a multiplicity)
1. input: $n$ and $k$ with $2 \le k \le n$, and a multiplicity $r \ge 1$
2. $D \leftarrow 0$; while $N_k(D) \le n r(r + 1)/2$: $D \leftarrow D + 1$
3. $t \leftarrow \lfloor D/r \rfloor + 1$, the least integer with $rt > D$
4. output: $D$, $t$ and the radius $n - t$
:::

::: lean alg:ldec-parameters
:::

The radius is never negative. For $D' = rn - 1$ we have $\ell \ge r$ in @eq:ldec-count, and the terms $j \le r$ give at least
$$ \sum_{j=0}^{r} \bigl( rn - (k - 1)j \bigr) = \frac{nr(r + 1)}{2} + \frac{r(r + 1)}{2}(n - k + 1) > \frac{n r (r + 1)}{2} . $$
So $D \le rn - 1$ and $t \le n$.

::: algorithm alg:ldec-interpolate (Interpolation with multiplicity)
1. input: the points $\alpha_i$, a word $y$, $k$, $r$, and $D$ from @alg:ldec-parameters
2. take one unknown $q_{ij}$ for each monomial $x^i y^j$ of weighted degree at most $D$
3. for each $l$ and all $u, v \ge 0$ with $u + v < r$, write the equation $Q^{[u,v]}(\alpha_l, y_l) = 0$
4. solve the system by Gaussian elimination; output: a solution $Q \ne 0$
:::

There are $nr(r + 1)/2$ equations by @prop:ldec-hasse-conditions, and more unknowns. So a solution $Q \ne 0$ exists by @thm:rank-nullity-maps.

::: definition def:ldec-gs (Guruswami-Sudan algorithm) {lean="none: needs the Hasse derivatives of polynomials in two variables, which Mathlib does not have"}
Let $2 \le k \le n$ and $r \ge 1$. The **Guruswami-Sudan algorithm** with multiplicity $r$ for $\operatorname{RS}_q[n, k]$ is @alg:ldec-gs.
:::

::: algorithm alg:ldec-gs (Guruswami and Sudan)
1. input: distinct points $\alpha_1, \dots, \alpha_n$, a dimension $k \ge 2$, a multiplicity $r \ge 1$ and a word $y$
2. find $D$ and $t$ with @alg:ldec-parameters
3. find $Q \ne 0$ with @alg:ldec-interpolate
4. find all $f$ with $\deg f < k$ such that $y - f(x)$ divides $Q$, with @alg:ldec-roth-ruckenstein
5. output: those $f$ with $f(\alpha_i) = y_i$ for at least $t$ indices $i$
:::

For $r = 1$ this is Sudan's algorithm. Which $r$ do we need for a given number of errors?

::: proposition prop:ldec-parameters (A multiplicity that is large enough)
Let $2 \le k \le n$, and let $t \le n$ be a positive integer with $t^2 > n(k - 1)$. Put
$$ r = \Bigl\lceil \frac{n(k - 1)}{t^2 - n(k - 1)} \Bigr\rceil , \qquad D = rt - 1 . $$ {#eq:ldec-choice}
Then $1 \le r \le n(k - 1)$ and $N_k(D) > nr(r + 1)/2$.
:::

::: proof
Write $a = k - 1$. The integer $t^2 - na$ is at least 1, so $1 \le r \le na$. From $r(t^2 - na) \ge na$ we get $rt^2 \ge na(r + 1)$. By @eq:ldec-count
$$ N_k(D) > \frac{(rt)^2}{2a} \ge \frac{r \cdot na(r + 1)}{2a} = \frac{nr(r + 1)}{2} . $$
:::

::: lean prop:ldec-parameters
:::

::: theorem thm:ldec-guruswami-sudan (Guruswami and Sudan) {lean="none: rests on prop:ldec-hasse-conditions"}
Let $2 \le k \le n \le q$.

1. For every $r \ge 1$ and $y \in \mathbb{F}_q^n$, the Guruswami-Sudan algorithm returns exactly the polynomials $f$ of degree less than $k$ with $f(\alpha_i) \ne y_i$ for at most $n - t$ indices $i$. There are at most $\deg_y Q \le D/(k - 1)$ of them.
2. For every integer $e$ with $0 \le e < n - \sqrt{n(k - 1)}$ there is a multiplicity $r \le n(k - 1)$ for which the radius $n - t$ is at least $e$.
3. With this $r$, the number of operations in $\mathbb{F}_q$ is at most a polynomial in $n$ and $q$.
:::

::: proof
*Part 1.* Let $f(\alpha_i) \ne y_i$ for at most $n - t$ indices. Then $f$ agrees with $y$ in at least $t$ places, and $rt > D$. By @thm:ldec-multiplicity, $y - f$ divides $Q$, so step 4 finds $f$ (@thm:ldec-roth-ruckenstein) and step 5 keeps it. Step 5 removes all others. The number of $f$ with $y - f \mid Q$ is at most $\deg_y Q$, as in @thm:ldec-sudan, and $(k - 1)\deg_y Q \le D$.

*Part 2.* Let $t_0 = n - e$. Then $t_0 > \sqrt{n(k - 1)}$. @prop:ldec-parameters gives $r \le n(k - 1)$ with $N_k(rt_0 - 1) > nr(r + 1)/2$. So the least $D$ in @alg:ldec-parameters satisfies $D \le rt_0 - 1$. Then $rt_0 > D$, and since $t$ is the least such integer, $t \le t_0$. So $n - t \ge e$.

*Part 3.* This is @prop:ldec-cost, since $D \le rn$ and $r \le n(k - 1)$.
:::

This theorem is the milestone of this book. The radius is the one in @prop:ldec-rs-johnson, where we only counted codewords. The algorithm finds them. If only the words with at most $e$ errors are wanted, use $n - e$ in place of $t$ in step 5. Divided by $n$, the radius is a little more than $1 - \sqrt{R}$ for the rate $R = k/n$. This is larger than $(1 - R)/2$ for all $R < 1$, since the difference is $(1 - \sqrt{R})^2/2$. @fig:ldec-gs-radius shows how the radius grows with $r$.

::: figure fig:ldec-gs-radius {fig=d5-ldec-gs-radius width=0.8}
The radius for $\operatorname{RS}_{256}[255, 32]$ against the multiplicity $r$, on a logarithmic scale. Unique decoding corrects 111 errors. The radius is 144 for $r = 1$, 165 for $r = 27$ and 166 for $r = 322$. The upper line is $255 - \sqrt{7905} \approx 166.09$.
:::

::: example ex:ldec-gs-eleven (Eleven errors in sixteen letters)
The code $\operatorname{RS}_{16}[16, 2]$ has $16 - \sqrt{16} = 12$, so $e = 11$ is allowed. Multiplicity 1 gives $D = 5$, $t = 6$ and radius 10. Multiplicity 2 gives 48 equations. Since $N_2(8) = 45$ and $N_2(9) = 55$, we get $D = 9$, $t = 5$ and radius 11.

The program sends a random message and changes 11 of the 16 letters. In 100 such runs the sent polynomial was always in the list. The list had one element in 61 runs, two in 35 runs and three in 4 runs.
:::

## Back to the opening question

For $\operatorname{RS}_{32}[32, 4]$ and 20 errors, multiplicity 2 is enough. There are 96 equations, $N_4(22) = 100$ unknowns, and at most $\lfloor 22/3 \rfloor = 7$ answers. In a test the program changed 20 letters of a random codeword. The Berlekamp-Welch algorithm reported a failure. The new algorithm returned one polynomial, the sent one. The same happened for 19 errors with $r = 1$ and for 21 errors with $r = 3$.

## Which multiplicity to take

@prop:ldec-parameters can give more than needed. For $\operatorname{RS}_{256}[255, 32]$ and $e = 166$ it gives $r = 495$, while $r = 322$ is enough. The last error is the most expensive one: from 165 to 166 errors the number of equations grows from 96,390 to 13,260,765. The program of this chapter computes the radius for $r = 322$, but it does not decode with this multiplicity.

::: check chk:ldec-gs
1. Run @alg:ldec-parameters by hand for $n = 5$, $k = 2$ and $r = 2$. What is the radius?
2. For $\operatorname{RS}_{64}[64, 4]$, what is the largest $e$ in part 2 of @thm:ldec-guruswami-sudan? How many errors does unique decoding correct?
3. For $k = 1$ the weighted degree of $y$ would be 0. How do you list all constant polynomials that agree with $y$ in at least $t$ places?
:::
