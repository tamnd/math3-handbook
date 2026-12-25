---
title: The nilradical and the radical
---

Take $A = \mathbb{Z}/12$. By the correspondence theorem (A4, @thm:rquo-correspondence), the prime ideals of $A$ are the images of the primes of $\mathbb{Z}$ that contain $12$, namely $(2)$ and $(3)$. So $\operatorname{Spec}\mathbb{Z}/12$ has two points. The value of $a \in A$ at $(2)$ is $a \bmod 2$, and its value at $(3)$ is $a \bmod 3$. The elements with both values $0$ are the multiples of $6$, that is, $0$ and $6$. These are also the nilpotent elements of $A$ (A4, @def:rng-nilpotent): $6^2 = 36 = 0$ in $A$, and if $a^n = 0$ then $12$ divides $a^n$, so $2$ and $3$ divide $a$. @fig:prsp-z12 shows the twelve elements by their two values.

::: figure fig:prsp-z12 {fig=a7-prsp-z12 width=0.85}
The twelve elements of $\mathbb{Z}/12$, placed by their values at the two points of $\operatorname{Spec}\mathbb{Z}/12$: the value $a \bmod 2$ across and $a \bmod 3$ up. Each spot holds two elements, which differ by $6$. The spot of value $(0, 0)$ holds $0$ and the nilpotent $6$.
:::

So the values do not fix the element: $a$ and $a + 6$ have the same values at both points.

::: definition def:prsp-nilradical (Nilradical)
The **nilradical** of a ring $A$ is the set $\operatorname{nil}(A)$ of the nilpotent elements of $A$.
:::

::: lean def:prsp-nilradical
:::

The nilradical is an ideal. If $f^m = 0$ and $g^n = 0$, then each term $\binom{m + n - 1}{i} f^i g^{m + n - 1 - i}$ of $(f + g)^{m + n - 1}$ has $i \ge m$ or $m + n - 1 - i \ge n$, so it is $0$. And $(af)^m = a^m f^m = 0$ for every $a \in A$. The quotient $A/\operatorname{nil}(A)$ has no nonzero nilpotents: if $f^n \in \operatorname{nil}(A)$, then $f^{nm} = 0$ for some $m$, so $f \in \operatorname{nil}(A)$.

::: theorem thm:prsp-nilradical (The nilradical is the intersection of the primes)
For every ring $A$,
$$ \operatorname{nil}(A) = \bigcap_{\mathfrak{p} \in \operatorname{Spec} A} \mathfrak{p} . $$ {#eq:prsp-nilradical}
So $f \in A$ vanishes at every point of $\operatorname{Spec} A$ exactly when $f$ is nilpotent.
:::

::: proof
Let $f$ be nilpotent, with $f^n = 0$, and let $\mathfrak{p}$ be a prime. Then $f^n \in \mathfrak{p}$, and since $\mathfrak{p}$ is prime, induction on $n$ gives $f \in \mathfrak{p}$.

Now let $f$ be an element that is not nilpotent. We find a prime that does not contain $f$. Let $S = \{1, f, f^2, \dots\}$, which does not contain $0$. Let $\Sigma$ be the set of the ideals $I$ of $A$ with $I \cap S = \emptyset$, ordered by inclusion. It contains $(0)$. The union of a nonempty chain in $\Sigma$ is an ideal, and it does not meet $S$, so it is an upper bound in $\Sigma$. By Zorn's lemma (A2, @thm:fld-zorn), $\Sigma$ has a maximal element $\mathfrak{p}$.

We show that $\mathfrak{p}$ is prime. It is not $A$, since $1 \in S$. Let $a, b \notin \mathfrak{p}$. The ideals $\mathfrak{p} + (a)$ and $\mathfrak{p} + (b)$ are larger than $\mathfrak{p}$, so they are not in $\Sigma$, and they meet $S$. So $f^m = x + ra$ and $f^n = y + sb$ for some $x, y \in \mathfrak{p}$ and $r, s \in A$. Then
$$ f^{m + n} = xy + xsb + ray + rs\,ab \in \mathfrak{p} + (ab) . $$
If $ab \in \mathfrak{p}$, this puts $f^{m + n}$ in $\mathfrak{p}$, against $\mathfrak{p} \cap S = \emptyset$. So $ab \notin \mathfrak{p}$, and $\mathfrak{p}$ is prime. It does not contain $f$.
:::

::: lean thm:prsp-nilradical
:::

For the zero ring both sides of @eq:prsp-nilradical are the whole ring, since an empty intersection of ideals of $A$ is $A$. The proof follows the proof that maximal ideals exist (A4, @prop:rquo-maximal-exists), with the set $S$ in place of the element $1$.

::: definition def:prsp-radical (Radical of an ideal)
Let $I$ be an ideal of $A$. The **radical of an ideal** $I$ is
$$ \operatorname{rad}(I) = \{ f \in A : f^n \in I \text{ for some } n \ge 1 \} . $$
:::

::: lean def:prsp-radical
:::

So $\operatorname{nil}(A) = \operatorname{rad}(0)$. Let $\pi : A \to A/I$ be the quotient map. Then $f \in \operatorname{rad}(I)$ exactly when $\pi(f)$ is nilpotent, so $\operatorname{rad}(I) = \pi^{-1}(\operatorname{nil}(A/I))$. This shows that $\operatorname{rad}(I)$ is an ideal that contains $I$. A4 writes $\sqrt{I}$ for the same ideal.

::: corollary cor:prsp-radical-primes (The radical is the intersection of the primes above)
Let $I$ be an ideal of $A$. Then $\operatorname{rad}(I)$ is the intersection of the prime ideals of $A$ that contain $I$.
:::

::: proof
By the correspondence theorem, $\mathfrak{p} \mapsto \pi(\mathfrak{p})$ is a bijection from the ideals that contain $I$ to the ideals of $A/I$. Since $(A/I)/\pi(\mathfrak{p}) \cong A/\mathfrak{p}$, it matches the primes that contain $I$ with the primes of $A/I$ (A4, @thm:rquo-prime-maximal). Now $f \in \operatorname{rad}(I)$ exactly when $\pi(f)$ is nilpotent. By @thm:prsp-nilradical this holds exactly when $\pi(f) \in \pi(\mathfrak{p})$ for every prime $\mathfrak{p} \supseteq I$. Since $\mathfrak{p} \supseteq I = \ker\pi$, this says $f \in \mathfrak{p}$.
:::

::: lean cor:prsp-radical-primes
:::

::: definition def:prsp-reduced (Reduced ring and radical ideal)
A ring $A$ is a **reduced ring** if $\operatorname{nil}(A) = 0$. An ideal $I$ of $A$ is a **radical ideal** if $\operatorname{rad}(I) = I$.
:::

::: lean def:prsp-reduced
:::

An ideal $I$ is radical exactly when $A/I$ is reduced. Every prime ideal is radical, and so is every intersection of radical ideals, since $f^n \in \bigcap I_j$ gives $f \in I_j$ for each $j$. By @cor:prsp-radical-primes, the radical ideals are exactly the intersections of prime ideals. A domain is reduced, and so is a product of domains. For every ring $A$, the quotient $A/\operatorname{nil}(A)$ is reduced.

::: example ex:prsp-radical-zn (Radicals in $\mathbb{Z}$ and $k[x]$)
Let $n = p_1^{e_1} \cdots p_r^{e_r}$ with distinct primes $p_i$ and all $e_i \ge 1$. The primes of $\mathbb{Z}$ that contain $(n)$ are $(p_1), \dots, (p_r)$, so $\operatorname{rad}(n) = (p_1) \cap \dots \cap (p_r) = (p_1 \cdots p_r)$. So the nilradical of $\mathbb{Z}/n$ is the ideal generated by $p_1 \cdots p_r$, and $\mathbb{Z}/n$ is reduced exactly when $n$ is squarefree. For $n = 12$ this gives $(6)$, and for $n = 72 = 2^3 \cdot 3^2$ it gives $(6)$ again. In $k[x]$ the radical of $(f)$ is generated by the product of the distinct monic irreducible factors of $f$. So $\operatorname{rad}(x^3 - x^2) = (x^2 - x)$.
:::

::: example ex:prsp-embedded (A line with an embedded point)
Let $I = (x^2, xy)$ in $k[x, y]$, one of the rings of @sec:a7-rings. A prime that contains $x^2$ contains $x$. So the primes that contain $I$ are the primes that contain $x$, and $\operatorname{rad}(I) = (x)$, since $(x)$ is prime. In $A = k[x, y]/I$ the nilradical is the ideal of the class $\bar{x}$. It is not $0$, since $x \notin I$, but $\bar{x}^2 = 0$. Chapter 4 explains what $I$ holds at the origin beyond the line $(x)$: an embedded prime.
:::

## Computing the spectrum of $\mathbb{Z}/n$

@ex:prsp-radical-zn turns into a program. The factorization of $n$ gives everything.

::: algorithm alg:prsp-primes-zn (The primes and the nilradical of $\mathbb{Z}/n$)
Input: an integer $n \ge 2$. Output: the prime ideals of $\mathbb{Z}/n$, a generator of $\operatorname{nil}(\mathbb{Z}/n)$, and whether $\mathbb{Z}/n$ is reduced.

1. Find the distinct prime factors $p_1, \dots, p_r$ of $n$ by trial division up to $\sqrt{n}$.
2. Return the ideals $(p_1), \dots, (p_r)$ of $\mathbb{Z}/n$.
3. Return $p_1 \cdots p_r \bmod n$ as the generator of the nilradical.
4. Return that $\mathbb{Z}/n$ is reduced exactly when $p_1 \cdots p_r = n$.
:::

For $n = 360 = 2^3 \cdot 3^2 \cdot 5$ the program returns the primes $(2), (3), (5)$ and the generator $30$. For $n = 30$ it returns $0$, since $30$ is squarefree. Trial division takes about $\sqrt{n}$ steps.

```go file=examples/A7/spec/spec.go region=primes-zn
ps := rings.PrimeFactors(n) // the primes (p) of Z that contain n
r := 1
for _, p := range ps {
    r *= p // r is the product of the distinct primes, so (r) is the intersection of the (p)
}
return ZnSpectrum{Primes: ps, Nil: r % n, Reduced: r == n}
```


::: pitfall
The sum of two radical ideals need not be radical. In $k[x, y]$ the ideals $(y)$ and $(y - x^2)$ are prime, the line and the parabola. Their sum is $(y, x^2)$, and it contains $x^2$ but not $x$, as setting $y = 0$ shows. The sum remembers that the parabola touches the line at the origin. Its radical is $(x, y)$.
:::

::: check chk:prsp-radical
1. Find the nilradical of $\mathbb{Z}/100$, and a nonzero nilpotent in it.
2. Is $(x^2 + 1)$ a radical ideal of $\mathbb{R}[x]$? Is $(x^2 - 2x + 1)$?
3. Why does a nilpotent element vanish at every point of $\operatorname{Spec} A$, in one line?
:::
