---
title: Bott's formula
---

## Forms with coefficients

On $\mathbb{P}^2$ look at the three expressions
$$ x_0\,dx_1 - x_1\,dx_0 , \qquad x_0\,dx_2 - x_2\,dx_0 , \qquad x_1\,dx_2 - x_2\,dx_1 . $$ {#eq:cpsp-three-forms}
Each of them goes to $0$ under $\delta(dx_j) = x_j$. So by the Euler sequence @eq:cpsp-euler-sequence they are global sections of $\Omega^1(2)$: the coefficients of the $dx_j$ are sections of $\mathcal{O}(1) = \mathcal{O}(-1) \otimes \mathcal{O}(2)$. Are there others? And what are the higher groups of $\Omega^p(m)$? The answer is a table with three cases.

Let $A$ be a ring, $n \geq 1$ and $V = S_1$ with the basis $dx_0, \dots, dx_n$, as in Section 3.3. Put $\mathcal{K}_p = \Lambda^pV \otimes_A \mathcal{O}(-p)$. The contraction @eq:cpsp-contraction gives maps $\delta : \mathcal{K}_p \to \mathcal{K}_{p-1}$. On the graded pieces this is the [[koszul-complex|Koszul complex]] of $x_0, \dots, x_n$ from A10 (@eq:exto-koszul-d). We have $\Omega^0 = \mathcal{O}$, $\Omega^{n+1} = 0$, and $\Omega^p \subseteq \mathcal{K}_p$.

::: lemma lem:cpsp-koszul (Differential forms in the Koszul complex) {lean="none: the statement uses the sheaf of differentials of a morphism of schemes, which Mathlib does not have"}
Let $A$ be a ring and $n \geq 1$. For $1 \leq p \leq n + 1$ the sequence
$$ 0 \to \Omega^p \to \Lambda^pV \otimes_A \mathcal{O}(-p) \xrightarrow{\ \delta\ } \Omega^{p-1} \to 0 $$ {#eq:cpsp-koszul}
is exact on $\mathbb{P}^n_A$. So the complex $0 \to \mathcal{K}_{n+1} \to \dots \to \mathcal{K}_1 \to \mathcal{K}_0 \to 0$ is exact, and $\Omega^p$ is the kernel of $\mathcal{K}_p \to \mathcal{K}_{p-1}$.
:::

::: proof
We work on $U_i$. The section $\varepsilon = x_i^{-1}dx_i$ of $\mathcal{K}_1$ has $\delta(\varepsilon) = 1$. So $\mathcal{K}_1 = \Omega^1 \oplus \mathcal{O}\varepsilon$, and all three sheaves are free (@thm:smo-euler). Take a basis of $\Omega^1$ and add $\varepsilon$. By @thm:talg-exterior-basis the products of $p$ basis elements are a basis of $\mathcal{K}_p$. Those without $\varepsilon$ span $\Omega^p$. So
$$ \mathcal{K}_p = \Omega^p \oplus (\varepsilon \wedge \Omega^{p-1}) . $$
From @eq:cpsp-contraction we get $\delta(u) = 0$ for $u \in \Omega^p$, since $\delta = 0$ on $\Omega^1$, and $\delta(\varepsilon \wedge u) = u$ for $u \in \Omega^{p-1}$. Hence the kernel of $\delta$ is $\Omega^p$ and its image is $\Omega^{p-1}$.
:::

For $p = 1$ this is the Euler sequence. For $p = n + 1$ it says that $\delta : \Lambda^{n+1}V \otimes \mathcal{O}(-n-1) \to \Omega^n$ is an isomorphism, which is @lem:cpsp-sigma again. After a twist by $m$ the terms in the middle are sums of copies of $\mathcal{O}(m - p)$, and we know their cohomology.

## The three cases

::: theorem thm:cpsp-bott (Bott's formula) {lean="none: the statement uses the sheaf of differentials of a morphism of schemes, which Mathlib does not have"}
Let $k$ be a field, $n \geq 1$, $0 \leq p \leq n$ and $m \in \mathbb{Z}$. The dimension $h^q(\mathbb{P}^n_k, \Omega^p(m))$ is

1. $\displaystyle\binom{m + n - p}{m}\binom{m - 1}{p}$ if $q = 0$ and $m > p$;
2. $1$ if $q = p$ and $m = 0$;
3. $\displaystyle\binom{p - m}{-m}\binom{-m - 1}{n - p}$ if $q = n$ and $m < p - n$;

and it is $0$ in all other cases.
:::

This is **Bott's formula**. The cases do not overlap, since $m$ is positive in the first, $0$ in the second and negative in the third. For $p = 0$ and for $p = n$, where $\Omega^n \cong \mathcal{O}(-n-1)$, it gives the numbers of @cor:cpsp-numbers. @fig:cpsp-bott shows all three cases for $n = 3$.

::: figure fig:cpsp-bott {fig=g14-cpsp-bott width=0.95}
The places with $h^q(\mathbb{P}^3, \Omega^p(m)) \neq 0$ for $-6 \leq m \leq 6$, one panel for each $p$. In each panel the row $q = 0$ is nonzero for $m > p$ and the row $q = 3$ for $m < p - 3$. The place in the third color is $q = p$, $m = 0$. The numbers in the row $q = 0$ for $p$ are those in the row $q = 3$ for $3 - p$, read from the other side.
:::

::: proof
We use the twisted sequence @eq:cpsp-koszul:
$$ 0 \to \Omega^p(m) \to \Lambda^pV \otimes \mathcal{O}(m - p) \to \Omega^{p-1}(m) \to 0 \qquad (1 \leq p \leq n) . $$ {#eq:cpsp-koszul-twist}
The groups $H^i$ of the middle term are $0$ for $i \neq 0, n$.

*One identity.* For integers $m \geq 1$ and $1 \leq p \leq n$ put $b_p(m) = \binom{m+n-p}{m}\binom{m-1}{p}$, also for $p = 0$. Then
$$ b_p(m) + b_{p-1}(m) = \binom{n+1}{p}\binom{m - p + n}{n} . $$ {#eq:cpsp-identity}
If $m < p$, all three terms are $0$. For $m \geq p$ let $c = \frac{(m+n-p)!\,(m-1)!}{m!\,(n-p+1)!\,p!\,(m-p)!}$. The terms on the left are $c\,(n-p+1)(m-p)$ and $c\,(m+n-p+1)\,p$. Their sum is $c\,m\,(n+1)$, which is the right side.

*The case $q = 0$.* By @eq:cpsp-koszul-twist $H^0(\Omega^p(m))$ is the kernel of $\delta : \Lambda^pV \otimes S_{m-p} \to \Lambda^{p-1}V \otimes S_{m-p+1}$, the group of cycles in degree $p$ of the Koszul complex of $x_0, \dots, x_n$ on $S$, in the total degree $m$. For $m \leq 0$ it is $0$ if $p \geq 1$, and it is $S_m$ if $p = 0$. This agrees with the claim. Let $m \geq 1$. The variables are a regular sequence. So by @thm:exto-koszul-regular the complex is exact in total degree $m$, because its only homology is $S/(x_0, \dots, x_n) = k$ in total degree $0$. If $z_p$ is the dimension of the cycles, then $z_p + z_{p-1} = \binom{n+1}{p}\dim S_{m-p}$ for $p \geq 1$, and $z_0 = \binom{m+n}{n} = b_0(m)$. By @eq:cpsp-identity and induction on $p$ we get $z_p = b_p(m)$. This is $0$ for $m \leq p$ with $p \geq 1$.

*The case $0 < q < n$.* For $p = 0$ the group is $0$. Let $p \geq 1$. If $q \geq 2$, then $H^{q-1}$ and $H^q$ of the middle term of @eq:cpsp-koszul-twist are $0$. So
$$ H^q(\Omega^p(m)) \cong H^{q-1}(\Omega^{p-1}(m)) . $$
If $q = 1$, then $H^1(\Omega^p(m))$ is the cokernel of $\Lambda^pV \otimes S_{m-p} \to H^0(\Omega^{p-1}(m))$. This is the Koszul homology in degree $p - 1$ and total degree $m$. It is $k$ for $p = 1$, $m = 0$, and $0$ otherwise. Now go down with both $p$ and $q$. For $p < q$ we end at a group $H^{q-p}(\mathcal{O}(m))$ with $0 < q - p < n$, which is $0$. For $p \geq q$ we end at $H^1(\Omega^{p-q+1}(m))$, which is $k$ for $p = q$, $m = 0$, and $0$ otherwise.

*The case $q = n$.* For $n = 1$ the sheaves are $\mathcal{O}(m)$ and $\mathcal{O}(m - 2)$, and the claim is @cor:cpsp-numbers. Let $n \geq 2$ and $y_p = h^n(\Omega^p(m))$. We have $H^{n-1}$ of the middle term equal to $0$. So @eq:cpsp-koszul-twist gives for $1 \leq p \leq n$ the exact sequence
$$ 0 \to H^{n-1}(\Omega^{p-1}(m)) \to H^n(\Omega^p(m)) \to \Lambda^pV \otimes H^n(\mathcal{O}(m - p)) \to H^n(\Omega^{p-1}(m)) \to 0 . $$
By the last case the first group is $k$ for $p = n$, $m = 0$, and $0$ otherwise. For $m \geq 0$ the third group is $0$, since $m - p \geq -n$, and $y_0 = 0$. So all $y_p$ are $0$, except $y_n = 1$ for $m = 0$. For $m = -M < 0$ we get $y_p + y_{p-1} = \binom{n+1}{p}\binom{M + p - 1}{n}$ and $y_0 = \binom{M-1}{n} = b_n(M)$. The identity @eq:cpsp-identity for $M$ and $n - p + 1$ says that $b_{n-p}(M) + b_{n-p+1}(M)$ is the same number. So $y_p = b_{n-p}(M)$ by induction on $p$. This is the third case, and it is $0$ for $M \leq n - p$ if $p < n$. For $p = n$ all $M \geq 1$ satisfy $m < p - n$.
:::

The proof divides by no integer in the field $k$. So the numbers are the same in every characteristic. The program contains the formula, and its tests compare it with the ranks of the Koszul maps over $\mathbb{F}_2$, $\mathbb{F}_3$ and $\mathbb{F}_5$:

```go file=examples/G14/projective/projective.go region=bott
// Bott returns the dimension of H^q(P^n, Omega^p(m)) by Bott's formula, for n at least 1 and p, q from 0 to n.
func Bott(n, p, q, m int) int {
    switch {
    case q == 0 && m > p:
        return Binomial(m+n-p, m) * Binomial(m-1, p)
    case q == p && m == 0:
        return 1
    case q == n && m < p-n:
        return Binomial(p-m, -m) * Binomial(-m-1, n-p)
    }
    return 0
}
```

::: example ex:cpsp-bott (Some values)

1. $h^0(\mathbb{P}^2, \Omega^1(2)) = \binom{3}{2}\binom{1}{1} = 3$. So the forms @eq:cpsp-three-forms are a basis. They are $\delta(dx_i \wedge dx_j)$.
2. In the same way $h^0(\mathbb{P}^3, \Omega^1(2)) = \binom{4}{2} = 6$, and $h^0(\mathbb{P}^3, \Omega^2(3)) = \binom{4}{3}\binom{2}{2} = 4$ with the basis $\delta(dx_i \wedge dx_j \wedge dx_l)$.
3. $h^2(\mathbb{P}^2, \Omega^1(-2)) = \binom{3}{2}\binom{1}{1} = 3$. On $\mathbb{P}^2$ the table of $\Omega^1(m)$ is symmetric about $m = 0$:

| $m$ | $-3$ | $-2$ | $-1$ | $0$ | $1$ | $2$ | $3$ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| $h^0$ | $0$ | $0$ | $0$ | $0$ | $0$ | $3$ | $8$ |
| $h^1$ | $0$ | $0$ | $0$ | $1$ | $0$ | $0$ | $0$ |
| $h^2$ | $8$ | $3$ | $0$ | $0$ | $0$ | $0$ | $0$ |
:::

For $m = 0$ the theorem gives $h^q(\Omega^p) = 1$ for $q = p$ and $0$ for $q \neq p$. These are the *Hodge numbers* $h^{p,q}$ of $\mathbb{P}^n$. In Chapter 10 they give its de Rham cohomology.

::: corollary cor:cpsp-tangent (The tangent bundle does not split) {lean="none: the statement uses the sheaf of differentials of a morphism of schemes, which Mathlib does not have"}
Let $n \geq 2$. The sheaf $\Omega^1$ on $\mathbb{P}^n_k$ is not isomorphic to a direct sum of sheaves $\mathcal{O}(a_i)$. The tangent sheaf $\mathcal{T} = (\Omega^1)^\vee$ of $\mathbb{P}^n_k$ is no such sum either. For $n = 2$ we have $\mathcal{T} \cong \Omega^1(3)$.
:::

::: proof
For a sum of sheaves $\mathcal{O}(a_i)$ the group $H^1$ is $0$, since $n \geq 2$. But $h^1(\Omega^1) = 1$. If $\mathcal{T}$ is a sum of sheaves $\mathcal{O}(a_i)$, then $\Omega^1$ is the sum of the $\mathcal{O}(-a_i)$. For $n = 2$ the product $\Omega^1 \times \Omega^1 \to \Omega^2$, $(u, v) \mapsto u \wedge v$, is perfect on each set where $\Omega^1$ is free. So $(\Omega^1)^\vee \cong \Omega^1 \otimes (\Omega^2)^\vee \cong \Omega^1(3)$.
:::

::: check chk:cpsp-bott

1. List all $(q, m)$ with $h^q(\mathbb{P}^3, \Omega^2(m)) \neq 0$ for $-3 \leq m \leq 4$, with the numbers.
2. Which section of $\Omega^2(3)$ on $\mathbb{P}^3$ is $\delta(dx_0 \wedge dx_1 \wedge dx_2)$? Check that $\delta$ of it is $0$.
3. Compute $h^i(\mathbb{P}^2, \mathcal{T})$ for all $i$.
4. Why is @eq:cpsp-koszul exact on $\mathbb{P}^n_A$, although the Koszul complex of $x_0, \dots, x_n$ on $S$ is not exact?
:::
