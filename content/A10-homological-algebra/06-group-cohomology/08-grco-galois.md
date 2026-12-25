---
title: Galois cohomology
---

## Modules from a field {#sec:grco-link-galois link=A5}

*Recalled from A5.* A finite Galois extension $L/k$ has a group $G = \operatorname{Gal}(L/k)$ of $[L : k]$ automorphisms with $L^G = k$ (@thm:ftgt-galois-equiv). Different elements of $G$ are linearly independent over $L$ as functions on $L^\times$, by Dedekind's theorem (@thm:ftgt-dedekind). The norm and the trace of $x \in L$ are the product and the sum of all $\sigma(x)$ (@prop:kumm-norm-product). The Galois group of an infinite Galois extension is profinite (@thm:igal-galois-limit).

*What homological algebra adds.* The groups $L$ and $L^\times$ are $G$-modules, with invariants $k$ and $k^\times$. So every exact sequence of such modules has a long exact sequence over $k$. The cohomology of a Galois group with values in a discrete module is called **Galois cohomology**. It has two theorems of vanishing, and they are its foundation.

::: theorem thm:grco-hilbert-90 (Hilbert's Theorem 90, in the form of Noether)
Let $L/k$ be a finite Galois extension with group $G$. Then $H^1(G, L^\times) = 0$.
:::

::: proof
Write $L^\times$ with multiplication, and let $f$ be a crossed homomorphism, so $f(\sigma\tau) = f(\sigma) \, \sigma(f(\tau))$. By Dedekind's theorem the function $\sum_{\tau} f(\tau)\tau$ on $L^\times$ is not $0$. So there is $c \in L^\times$ with $b = \sum_{\tau \in G} f(\tau) \, \tau(c) \neq 0$. Then
$$ \sigma(b) = \sum_{\tau} \sigma(f(\tau)) \, \sigma\tau(c) = f(\sigma)^{-1} \sum_{\tau} f(\sigma\tau) \, \sigma\tau(c) = f(\sigma)^{-1} b . $$
So $f(\sigma) = b/\sigma(b) = \sigma(b^{-1})/b^{-1}$, and $f$ is principal.
:::

::: lean thm:grco-hilbert-90
:::

If $G$ is cyclic with generator $\sigma$, then @thm:grco-cyclic turns the theorem into this statement: an element of norm $1$ has the form $\sigma(c)/c$. This is the form of Hilbert (@thm:kumm-hilbert90). The proof is the mean value of the last sections, with the numbers $\tau(c)$ as weights. The characteristic of $k$ may divide $\lvert G \rvert$, so equal weights would not do.

::: theorem thm:grco-additive (The additive group of a field) {lean="none: the proof is long and is left to a later pass"}
Let $L/k$ be a finite Galois extension with group $G$. Then $H^n(G, L) = 0$ for all $n \geq 1$.
:::

::: proof
By Dedekind's theorem the trace $\sum_\sigma \sigma$ is not the zero function on $L$. Its values lie in $k$, and it is $k$-linear, so there is $\theta \in L$ with trace $1$. Let $f$ be a cocycle of degree $n \geq 1$, and put
$$ b(g_1, \dots, g_{n-1}) = \sum_{h \in G} f(g_1, \dots, g_{n-1}, h) \cdot (g_1 \cdots g_{n-1}h)(\theta) . $$
We repeat the proof of @lem:grco-average. Multiply $(df)(g_1, \dots, g_n, h) = 0$ by $w_h = (g_1 \cdots g_nh)(\theta)$ and take the sum over $h$. The first term gives $g_1b(g_2, \dots, g_n)$, since $w_h = g_1((g_2 \cdots g_nh)(\theta))$. In the middle terms $w_h$ is the weight that belongs to $b(\dots, g_ig_{i+1}, \dots)$. In the term with $g_nh$ it is the weight for the summand $g_nh$ of $b(g_1, \dots, g_{n-1})$. The last term is $(-1)^{n+1}f(g_1, \dots, g_n) \sum_h w_h$, and this sum is the trace of $\theta$, which is $1$. So $db = (-1)^nf$.
:::

## Two classical theories in two lines

Let $k_s$ be a separable closure of $k$, that is, the union of the finite Galois extensions of $k$ inside an algebraic closure. Let $G_k = \operatorname{Gal}(k_s/k)$. For an open normal subgroup $U$ the field $L = k_s^U$ is a finite Galois extension with the group $G_k/U$. Each element of $k_s$ lies in such a field, so $k_s$ and $k_s^\times$ are discrete modules. So by @thm:grco-profinite
$$ H^1(G_k, k_s^\times) = 0 , \qquad H^n(G_k, k_s) = 0 \quad (n \geq 1) . $$ {#eq:grco-separable}

::: corollary cor:grco-kummer (Kummer and Artin-Schreier) {lean="none: the proof is long and is left to a later pass"}
1. Let $n$ be a positive integer that is not $0$ in $k$, and let $\mu_n \subset k_s^\times$ be the group of the $n$-th roots of unity. Then $H^1(G_k, \mu_n) \cong k^\times/(k^\times)^n$. If $\mu_n \subset k$, this is an isomorphism $k^\times/(k^\times)^n \cong \operatorname{Hom}_c(G_k, \mu_n)$, which sends $a$ to $\sigma \mapsto \sigma(\sqrt[n]{a})/\sqrt[n]{a}$.
2. Let $k$ have the characteristic $p > 0$, and let $\wp(x) = x^p - x$. Then $k/\wp(k) \cong \operatorname{Hom}_c(G_k, \mathbb{F}_p)$, and $H^n(G_k, \mathbb{F}_p) = 0$ for $n \geq 2$.
:::

::: proof
For part 1, $x^n - a$ is separable for $a \neq 0$, so $1 \to \mu_n \to k_s^\times \xrightarrow{n} k_s^\times \to 1$ is exact. Its long exact sequence begins with $k^\times \xrightarrow{n} k^\times \to H^1(G_k, \mu_n) \to H^1(G_k, k_s^\times) = 0$. The connecting map lifts $a$ to $\sqrt[n]{a}$ and takes $d$ of it.

For part 2, $x^p - x - a$ has the derivative $-1$, so it is separable, and $0 \to \mathbb{F}_p \to k_s \xrightarrow{\wp} k_s \to 0$ is exact. The groups $H^n(G_k, k_s)$ are $0$ for $n \geq 1$. So the sequence gives $k \xrightarrow{\wp} k \to H^1(G_k, \mathbb{F}_p) \to 0$, and $0$ above degree $1$.
:::

A continuous homomorphism from $G_k$ onto a cyclic group of order $n$ has an open kernel, and the fixed field of the kernel is a cyclic extension of degree $n$. So part 1 lists the cyclic extensions of $k$ when $k$ contains the roots of unity, and part 2 lists the cyclic extensions of degree $p$ in characteristic $p$. A5 proves the first result in characteristic $0$ (@thm:kumm-cyclic) and the second one field by field (@prop:kumm-artin-schreier). Here the two theorems on vanishing do all the work.

::: example ex:grco-quadratic (Quadratic extensions)
For $n = 2$ and a field of characteristic not $2$ we have $\mu_2 = \{1, -1\} \subset k$. So the quadratic extensions of $k$ correspond to the elements $\neq 1$ of $k^\times/(k^\times)^2$, as $a \mapsto k(\sqrt a)$. For $k = \mathbb{F}_q$ with odd $q$ there is one. For $k = \mathbb{Q}$ the group has the basis of $-1$ and all primes over $\mathbb{F}_2$. For $k = \mathbb{F}_2$ part 2 takes over: $\wp = 0$ on $\mathbb{F}_2$, so $k/\wp(k)$ has two elements, and there is one quadratic extension.
:::

::: check chk:grco-galois
1. Let $L = \mathbb{Q}(i)$. Find $c \in L$ with $\sigma(c)/c = (3 + 4i)/5$, where $\sigma$ is the complex conjugation.
2. Let $\mu \subset L^\times$ be the group of all roots of unity in $L$. Which step of the proof of @thm:grco-hilbert-90 fails for $\mu$ in place of $L^\times$?
3. Why is $H^n(G_k, \mathbb{F}_p) = 0$ for $n \geq 1$ when $k$ is a separably closed field, and also when $k = \mathbb{R}$ and $p$ is odd?
:::
