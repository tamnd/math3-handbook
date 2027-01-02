---
title: "Gessel's determinant"
---

How many permutations of $n$ letters have no increasing subsequence of length $k + 1$? Call this number $u_k(n)$. Only the decreasing permutation $n \cdots 2\,1$ has no increasing pair, so $u_1(n) = 1$. For $k = 2$ the answer is the Catalan number $C_n = \frac{1}{n+1} \binom{2n}{n}$. For $k = 3$ the numbers begin with $1, 1, 2, 6, 23, 103$. This section turns the question into a sum over shapes by the Robinson-Schensted correspondence. Then it finds the generating function of $u_k(n)$ for each fixed $k$, as a $k \times k$ determinant of Bessel series. We follow Gessel [@gessel1990, Section 7, Theorem 16].

## Counting by shapes

Let $w \in S_n$ have the pair $(P, Q)$ of shape $\lambda$. By @thm:rskc-schensted, the longest increasing subsequence of $w$ has the length $\lambda_1$. By part 2 of @thm:rskc-robinson-schensted, each pair of standard tableaux of shape $\lambda$ comes from exactly one permutation. So

$$ u_k(n) = \sum_{\lambda \vdash n, \ \lambda_1 \le k} \bigl( f^\lambda \bigr)^2 = \sum_{\lambda \vdash n, \ \ell(\lambda) \le k} \bigl( f^\lambda \bigr)^2 . $$

The second sum arises from the first by the map $\lambda \mapsto \lambda'$. It exchanges the conditions $\lambda_1 \le k$ and $\ell(\lambda) \le k$, and $f^{\lambda'} = f^\lambda$, since the transpose of a standard tableau is a standard tableau. For $n = 4$ and $k = 2$ the shapes are $(2, 2)$, $(2, 1, 1)$ and $(1, 1, 1, 1)$ in the first sum. Their numbers $f^\lambda$ are $2$, $3$ and $1$, so $u_2(4) = 4 + 9 + 1 = 14 = C_4$. If $k \ge n$, all shapes occur, and $u_k(n) = n!$ by @eq:rskc-sum-squares.

For $k = 3$ and $n = 0, 1, \dots, 15$ the numbers $u_3(n)$ are

$$ \begin{aligned} & 1, \ 1, \ 2, \ 6, \ 23, \ 103, \ 513, \ 2761, \ 15767, \ 94359, \ 586590, \\ & 3763290, \ 24792705, \ 167078577, \ 1148208090, \ 8026793118 . \end{aligned} $$

## Two sets of variables

The proof uses the exponential specialization (@def:symf-ex) in two sets of variables $x = (x_1, x_2, \dots)$ and $y = (y_1, y_2, \dots)$ at the same time. Write $[m] F$ for the coefficient of a monomial $m$ in a power series $F$.

::: lemma lem:rskc-ex-two (The exponential specialization in two sets of variables) {lean="none: Mathlib has no ring of symmetric functions in infinitely many variables"}
For a power series $F \in \mathbb{Q}[\![x, y]\!]$ let

$$ E(F) = \sum_{a, b \ge 0} \bigl[ x_1 \cdots x_a \, y_1 \cdots y_b \bigr] F \; \frac{s^a t^b}{a! \, b!} \in \mathbb{Q}[\![s, t]\!] . $$

The map $E$ is linear. If $f$ and $g$ are homogeneous symmetric functions, then $E(f(x)\, g(y)) = \operatorname{ex}(f)(s) \cdot \operatorname{ex}(g)(t)$. In particular:

1. $E\bigl( s_\lambda(x)\, s_\lambda(y) \bigr) = (f^\lambda)^2 \, s^n t^n / (n!)^2$ for every partition $\lambda$ of $n$.
2. For integers $a_1, \dots, a_k$ and $b_1, \dots, b_k$, the product $\prod_{i=1}^{k} h_{a_i}(x)\, h_{b_i}(y)$ has the image $\prod_{i=1}^{k} s^{a_i} t^{b_i} / (a_i! \, b_i!)$. Here $h_a = 0$ and $1 / a! = 0$ for $a < 0$.
:::

::: proof
Linearity is clear. Let $f$ be homogeneous of degree $n$ and $g$ homogeneous of degree $m$. A monomial $x^\alpha y^\beta$ of $f(x)\, g(y)$ arises only as $x^\alpha$ from $f$ times $y^\beta$ from $g$. So $[x_1 \cdots x_a\, y_1 \cdots y_b] (f(x) g(y)) = [x_1 \cdots x_a] f \cdot [y_1 \cdots y_b] g$. This is $0$ unless $a = n$ and $b = m$. Let $c_f = [x_1 \cdots x_n] f$ and $c_g = [y_1 \cdots y_m] g$. Then

$$ E\bigl( f(x)\, g(y) \bigr) = c_f \frac{s^n}{n!} \cdot c_g \frac{t^m}{m!} = \operatorname{ex}(f)(s) \cdot \operatorname{ex}(g)(t) $$

by @prop:symf-exponential.

Part 1. By @def:schf-schur, $[x_1 \cdots x_n] s_\lambda$ counts the semistandard tableaux of shape $\lambda$ in which each of $1, \dots, n$ occurs once. These are the standard tableaux, so $\operatorname{ex}(s_\lambda) = f^\lambda t^n / n!$.

Part 2. If some $a_i$ or $b_i$ is negative, both sides are $0$. Otherwise apply the main statement to $f = h_{a_1} \cdots h_{a_k}$ and $g = h_{b_1} \cdots h_{b_k}$. Since $\operatorname{ex}$ is a ring homomorphism and $\operatorname{ex}(h_a) = t^a / a!$, we get $\operatorname{ex}(f)(s) = \prod_i s^{a_i} / a_i!$ and $\operatorname{ex}(g)(t) = \prod_i t^{b_i} / b_i!$.
:::

## Gessel's theorem

For an integer $r$ let

$$ I_r(2t) = \sum_{m \ge 0} \frac{t^{2m + |r|}}{m! \, (m + |r|)!} \in \mathbb{Q}[\![t]\!] . $$

This is the value at $2t$ of the modified Bessel function $I_{|r|}$ of the first kind. We use it only as a power series, and $I_{-r}(2t) = I_r(2t)$.

::: theorem thm:rskc-gessel (Gessel's theorem) {lean="none: Mathlib has no ring of symmetric functions in infinitely many variables"}
Let $k \ge 1$. In $\mathbb{Q}[\![t]\!]$,

$$ \sum_{n \ge 0} u_k(n) \, \frac{t^{2n}}{(n!)^2} = \det \bigl( I_{i - j}(2t) \bigr)_{i, j = 1}^{k} . $$
:::

The plan of the proof has four steps:

1. By the Robinson-Schensted correspondence, $u_k(n)$ is the sum of $(f^\lambda)^2$ over the partitions $\lambda$ of $n$ with at most $k$ parts.
2. The formula of Jacobi and Trudi and the formula of Cauchy and Binet write a sum of $s_\lambda(x)\, s_\lambda(y)$ over these partitions as a $k \times k$ determinant.
3. The map $E$ of @lem:rskc-ex-two turns both sides into power series in $s$ and $t$.
4. We put $s = t$ and let the size of the matrices grow.

::: proof
Step 1 is the second formula for $u_k(n)$ above.

Step 2. Fix $N \ge k$. Let $A(x)$ be the $k \times N$ matrix with the rows $i = 1, \dots, k$ and the columns $m = 0, 1, \dots, N - 1$, and the entries $A(x)_{i m} = h_{m - k + i}(x)$. We apply @cor:wedge-cauchy-binet to $A(x)$ and the transpose $A(y)^{\mathsf{T}}$, with entries in the ring $\mathbb{Z}[\![x, y]\!]$. Both sides of the formula of Cauchy and Binet are polynomials with integer coefficients in the entries. They agree for all rational entries, so they agree as polynomials, and the formula holds over every commutative ring.

Let $S = \{ m_1 < m_2 < \dots < m_k \}$ be a $k$-element subset of the columns. Put $\lambda_i = m_{k+1-i} - (k - i)$. Then $\lambda_1 \ge \lambda_2 \ge \dots \ge \lambda_k \ge 0$, since $m_{k+1-i} - m_{k-i} \ge 1$ and $m_1 \ge 0$. Also $\lambda_1 \le N - k$. Conversely, each partition $\lambda$ with at most $k$ parts and $\lambda_1 \le N - k$ comes from exactly one set $S$, with $m_{k+1-i} = \lambda_i + k - i$. List the columns of $S$ in the order $m_k, \dots, m_1$. The entry in the row $i$ and the column $m_{k+1-j}$ is $h_{\lambda_j - j + i}(x)$. So this minor of $A(x)$ is the transpose of the matrix $\bigl( h_{\lambda_i - i + j}(x) \bigr)_{i, j = 1}^{k}$. By part 1 of @thm:schf-jacobi-trudi with $\mu = \varnothing$, its determinant is $s_\lambda(x)$. In the order $m_1 < \dots < m_k$ the minor has the determinant $\varepsilon\, s_\lambda(x)$ with $\varepsilon = \pm 1$. The minor of $A(y)^{\mathsf{T}}$ on the rows $S$ has the determinant $\varepsilon\, s_\lambda(y)$ with the same sign. Since $\varepsilon^2 = 1$, the formula of Cauchy and Binet gives

$$ \begin{aligned} \det \bigl( A(x)\, A(y)^{\mathsf{T}} \bigr) &= \sum_{\ell(\lambda) \le k, \ \lambda_1 \le N - k} s_\lambda(x)\, s_\lambda(y) , \\ \bigl( A(x) A(y)^{\mathsf{T}} \bigr)_{i j} &= \sum_{m = 0}^{N - 1} h_{m - k + i}(x)\, h_{m - k + j}(y) . \end{aligned} $$ {#eq:rskc-gessel-finite}

Step 3. Expand the determinant on the left of @eq:rskc-gessel-finite by the permutations of $\{1, \dots, k\}$, and multiply out the products of the entries. This gives a linear combination with integer coefficients of products $\prod_{i=1}^{k} h_{a_i}(x)\, h_{b_i}(y)$. By part 2 of @lem:rskc-ex-two, $E$ maps each such product to the same product with $h_a(x)$ replaced by $s^a / a!$ and $h_b(y)$ replaced by $t^b / b!$. So $E$ maps the left side to $\det \bigl( G_N(s, t) \bigr)$, where

$$ G_N(s, t)_{i j} = \sum_{m = 0}^{N - 1} \frac{s^{m - k + i}}{(m - k + i)!} \, \frac{t^{m - k + j}}{(m - k + j)!} . $$

By part 1 of @lem:rskc-ex-two, $E$ maps the right side to the sum of $(f^\lambda)^2 s^n t^n / (n!)^2$ over the same partitions, where $n = |\lambda|$.

Step 4. Put $s = t$. Write $r = m - k + i$ for the index of a term of $G_N(t, t)_{ij}$. The terms with $r \ge 0$ and $r + j - i \ge 0$ are $t^{2r + j - i} / \bigl( r! \, (r + j - i)! \bigr)$. If $j \ge i$, these terms for all $r \ge 0$ form $I_{j-i}(2t)$. If $j < i$, put $r = m' + i - j$; the terms for all $m' \ge 0$ form $I_{i-j}(2t)$. In both cases $G_N(t, t)_{ij}$ contains the terms with $r \le N - 1 - k + i$. So it differs from $I_{i-j}(2t)$ only by terms with $r \ge N - k + 1$. For a nonzero term $r + j - i \ge 0$, so its degree $2r + j - i$ is at least $r$. All entries are power series, so $\det G_N(t, t)$ and $\det \bigl( I_{i-j}(2t) \bigr)$ differ only in degrees greater than $N - k$.

Now fix $n$ and take $N \ge 2n + k + 1$. By step 3, $\det G_N(t, t)$ is the sum of $(f^\lambda)^2 t^{2 |\lambda|} / (|\lambda|!)^2$ over the partitions $\lambda$ with at most $k$ parts and $\lambda_1 \le N - k$. Every partition of $n$ with at most $k$ parts has $\lambda_1 \le n \le N - k$, so it occurs in this sum. By step 1 the coefficient of $t^{2n}$ in $\det G_N(t, t)$ is $u_k(n) / (n!)^2$. The coefficient of $t^{2n+1}$ is $0$. Both degrees are at most $N - k$, so $\det \bigl( I_{i-j}(2t) \bigr)$ has the same two coefficients. This holds for every $n \ge 0$, so the theorem follows.
:::

For $k = 1$ the theorem says $\sum_n u_1(n) t^{2n} / (n!)^2 = I_0(2t) = \sum_m t^{2m} / (m!)^2$, so $u_1(n) = 1$. For $k = 2$ the determinant is $I_0(2t)^2 - I_1(2t)^2$. The coefficient of $t^{2n}$ in $I_0(2t)^2$ is

$$ \sum_{m=0}^{n} \frac{1}{(m!)^2 \, \bigl( (n - m)! \bigr)^2} = \frac{1}{(n!)^2} \sum_{m=0}^{n} \binom{n}{m}^2 = \frac{1}{(n!)^2} \binom{2n}{n} , $$

by the identity of Vandermonde. In $I_1(2t)^2$ the terms $t^{2m+1} / \bigl( m! (m+1)! \bigr)$ and $t^{2m'+1} / \bigl( m'! (m'+1)! \bigr)$ with $m + m' = n - 1$ give $t^{2n}$. So the coefficient of $t^{2n}$ is

$$ \sum_{m=0}^{n-1} \frac{1}{m! \, (m+1)! \, (n-1-m)! \, (n-m)!} = \frac{1}{(n!)^2} \sum_{m=0}^{n-1} \binom{n}{m} \binom{n}{m+1} = \frac{1}{(n!)^2} \binom{2n}{n+1} . $$

Hence $u_2(n) = \binom{2n}{n} - \binom{2n}{n+1} = C_n$. @exr:rskc-u2 proves this with the shapes of two rows.

Our program expands the determinant over the permutations of the $k$ columns. Each product of $k$ series is computed up to the term $t^{2n}$ in exact rational arithmetic.

```go file=examples/D6/rsk/gessel.go region=gessel-det
det := newSeries(terms)
perm := make([]int, k)
for i := range perm {
    perm[i] = i
}
var rec func(pos, sign int)
rec = func(pos, sign int) {
    if pos == k {
        prod := newSeries(terms)
        prod[0].SetInt64(1)
        for i := range k {
            prod = prod.mul(Bessel(i-perm[i], terms))
        }
        for d := range prod {
            if sign > 0 {
                det[d].Add(det[d], prod[d])
            } else {
                det[d].Sub(det[d], prod[d])
            }
        }
        return
    }
    for j := pos; j < k; j++ {
        perm[pos], perm[j] = perm[j], perm[pos]
        s := sign
        if j != pos {
            s = -sign
        }
        rec(pos+1, s)
        perm[pos], perm[j] = perm[j], perm[pos]
    }
}
rec(0, 1)
```

For $k \le 4$ and $n \le 8$, the test program compared $u_k(n)$ from the determinant with the sum over shapes. It also counted these permutations by their longest increasing subsequences. It compared $u_2(n)$ with $C_n$ for $n \le 15$, and $u_3(n)$ with the sum over shapes for $n \le 15$. This gave the values of $u_3(n)$ above.

::: check chk:rskc-gessel
1. Compute $u_2(3)$ and $u_3(4)$ from the shapes, and check them against the values above.
2. Expand $I_0(2t)^2 - I_1(2t)^2$ up to the term $t^4$, and read off $u_2(1)$ and $u_2(2)$.
3. Show that the coefficient of $t^{2n}$ in the determinant is $1 / n!$ if $k \ge n$.
:::
