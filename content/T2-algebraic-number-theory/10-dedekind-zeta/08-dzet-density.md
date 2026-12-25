---
title: Density
---

In $\mathbb{Q}(i)$ about half of the primes split, and in $\mathbb{Q}(\zeta_5)$ about a quarter. The pole of $\zeta_K$ explains these shares, and it shows more: a Galois extension of $\mathbb{Q}$ is known as soon as we know which primes split completely in it.

## Measuring a set of primes

By @thm:dzet-dirichlet with $m = 1$ the sum $\sum_p p^{-s}$ over all primes is $\log\frac{1}{s-1} + O(1)$ for $1 < s < 2$. We compare other sets of primes with it.

::: definition def:dzet-density (Dirichlet density)
A set $A$ of primes has the **Dirichlet density** $\delta$ if
$$ \lim_{s \to 1,\ s > 1}\ \frac{\sum_{p \in A}p^{-s}}{\log\frac{1}{s-1}} = \delta . $$
:::

::: lean def:dzet-density
:::

The set of all primes has the density $1$, and a finite set has the density $0$. If $A$ and $B$ are disjoint and have densities, then the density of $A \cup B$ is their sum. By @thm:dzet-dirichlet the primes $p \equiv a \pmod m$ with $\gcd(a, m) = 1$ have the Dirichlet density $1/\varphi(m)$.

A5 uses the *natural density*. This is the limit, if it exists, of the share of the primes $p \leq x$ that lie in $A$. The two notions agree in one direction.

::: proposition prop:dzet-natural-density (Natural density gives Dirichlet density) {lean="none: the proof by partial summation uses the natural density of a set of primes, which Mathlib does not have"}
If a set $A$ of primes has the natural density $\delta$, then it has the Dirichlet density $\delta$.
:::

::: proof
For a prime $p$ let $u_p = 1 - \delta$ if $p \in A$ and $u_p = -\delta$ otherwise. Let $U(x) = \sum_{p \leq x}u_p$, and let $\pi(x)$ be the number of primes $p \leq x$. Let $\eta > 0$. By assumption there is an $x_0$ with $\lvert U(x)\rvert \leq \eta\pi(x)$ for $x \geq x_0$. For $s > 1$ we have $p^{-s} = \int_p^\infty sx^{-s-1}\,dx$, so
$$ \Bigl\lvert\sum_p\frac{u_p}{p^s}\Bigr\rvert = \Bigl\lvert\int_2^\infty\frac{s\,U(x)}{x^{s+1}}\,dx\Bigr\rvert \leq \pi(x_0) + \eta\int_2^\infty\frac{s\,\pi(x)}{x^{s+1}}\,dx = \pi(x_0) + \eta\sum_p\frac{1}{p^s} . $$
We divide by $\log\frac{1}{s-1}$ and let $s$ tend to $1$. The left side is then at most $2\eta$ for all $s$ close to $1$. Since $\eta$ was arbitrary, the limit is $0$, and $\sum_{p \in A}p^{-s} = \sum_p u_pp^{-s} + \delta\sum_p p^{-s}$.
:::

## Primes of degree 1

::: lemma lem:dzet-degree-one (Primes of residue degree 1) {lean="none: the sum over the primes of residue degree 1 needs the Euler product of the Dedekind zeta function, which Mathlib does not have"}
Let $K$ be a number field, and let $n_1(p)$ be the number of prime ideals of $K$ over $p$ with residue degree $1$. Then for $1 < s < 2$
$$ \sum_p\frac{n_1(p)}{p^s} = \log\frac{1}{s-1} + O(1) . $$
:::

::: proof
By @thm:dzet-class-number-formula the function $(s-1)\zeta_K(s)$ is continuous and positive for $1 < s \leq 2$, and it has a positive limit at $s = 1$. So $\log\zeta_K(s) = \log\frac{1}{s-1} + O(1)$. By @prop:dzet-euler
$$ \log\zeta_K(s) = \sum_{\mathfrak{p}}\sum_{k=1}^{\infty}\frac{1}{k(\operatorname{N}\mathfrak{p})^{ks}} . $$
The terms with $k = 1$ and residue degree $1$ give the sum of the lemma. There are at most $n = [K : \mathbb{Q}]$ prime ideals over each $p$. The other terms for one $\mathfrak{p}$ over $p$ are different powers $p^{-js}$ with $j \geq 2$, with coefficients at most $1$. So together they are at most $\sum_p n\sum_{j \geq 2}p^{-j} \leq n$.
:::

The lemma holds for each number field, Galois or not. On average over the primes a polynomial that is irreducible over $\mathbb{Q}$ has one root modulo $p$.

::: theorem thm:dzet-split-density (Primes that split completely) {lean="none: the proof uses the sum over the primes of residue degree 1, which needs an Euler product that Mathlib does not have"}
Let $K$ be a Galois extension of $\mathbb{Q}$ of degree $n$. The primes that split completely in $K$ have the Dirichlet density $1/n$.
:::

::: proof
Finitely many primes ramify in $K$ (@thm:ramk-discriminant). For the other primes all residue degrees over $p$ are equal, because $K$ is Galois (@thm:ramk-transitive), and $efg = n$ with $e = 1$. So $n_1(p) = n$ if $p$ splits completely, and $n_1(p) = 0$ otherwise. By @lem:dzet-degree-one the sum of $p^{-s}$ over the primes that split completely is $\frac1n\log\frac{1}{s-1} + O(1)$.
:::

::: example ex:dzet-shares (Three fields)
Among the first $10000$ primes, $4984$ split completely in $\mathbb{Q}(i)$, $2484$ in $\mathbb{Q}(\zeta_5)$, and $1634$ in the splitting field of $x^3 - 2$ (@fig:dzet-density). The degrees are $2$, $4$ and $6$. For the third field no congruence describes these primes (@prop:ramk-no-congruence).
:::

::: figure fig:dzet-density {fig=t2-dzet-density width=0.85}
The share of the primes that split completely among the first $N$ primes, for $N \leq 10000$: in $\mathbb{Q}(i)$, in $\mathbb{Q}(\zeta_5)$ and in the splitting field of $x^3 - 2$. The dashed lines are $\frac12$, $\frac14$ and $\frac16$.
:::

## The primes determine the field

::: corollary cor:dzet-bauer (Bauer) {lean="none: the proof uses the density of the primes that split completely, which Mathlib does not have"}
Let $K$ and $L$ be finite Galois extensions of $\mathbb{Q}$ in $\mathbb{C}$. If all primes that split completely in $K$, up to finitely many, split completely in $L$, then $L \subseteq K$. So $K = L$ if and only if the same primes split completely in $K$ and in $L$, up to finitely many.
:::

@exr:dzet-bauer asks for the proof, which compares the densities for $K$ and for the composite $KL$. The result goes back to Bauer [@bauer1916]. So the law that says which primes split completely is a complete description of a Galois extension. For abelian extensions of $\mathbb{Q}$ the law is a congruence, and to find such laws over other fields is the aim of class field theory.

::: pitfall pit:dzet-bauer (Galois is needed)
Let $K = \mathbb{Q}(\sqrt[3]2)$, and let $L$ be its Galois closure. By @prop:ramk-split-subfield the same primes split completely in $K$ and in $L$, but $K \neq L$. For fields that are not Galois even the whole zeta function does not determine the field up to isomorphism (@exr:dzet-perlis).
:::

Complete splitting is one possible shape. In a Galois extension each unramified prime has a [[frobenius-element|Frobenius element]], up to conjugation, and it splits completely when this element is $1$. Chebotarev's theorem treats all elements in the same way. A5 states it with the natural density (@thm:cgal-chebotarev). For a Galois extension $K/\mathbb{Q}$ with the group $G$ and a conjugacy class $C$ of $G$, the primes whose Frobenius elements lie in $C$ have the density $\lvert C\rvert/\lvert G\rvert$.

By @prop:dzet-natural-density they have the same Dirichlet density. For $C = \{1\}$ this is @thm:dzet-split-density. For $K = \mathbb{Q}(\zeta_m)$ the Frobenius element of $p$ sends $\zeta_m$ to $\zeta_m^p$, and the statement is @thm:dzet-dirichlet. So this chapter proves two cases of Chebotarev's theorem, for the Dirichlet density. The general case was proved by Chebotarev [@chebotarev1926].

::: check chk:dzet-density
1. Which density have the primes that end in $1$ or in $9$? In which quadratic field do they split?
2. Which density have the primes that split completely in $\mathbb{Q}(\sqrt2, \sqrt3)$? Describe these primes by a congruence.
3. Let $K$ be a cubic field that is not Galois over $\mathbb{Q}$. Which density have the primes that split completely in $K$?
:::
