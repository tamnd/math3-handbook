---
title: Primary ideals again
---

We recall the definitions of A4, @sec:noeth-primary, in the notation of this book. Let $A$ be a ring. An ideal $\mathfrak{q} \neq A$ is primary when $ab \in \mathfrak{q}$ and $a \notin \mathfrak{q}$ imply $b^n \in \mathfrak{q}$ for some $n \ge 1$ (A4, @def:noeth-primary). In other words, every zero divisor of $A/\mathfrak{q}$ is nilpotent. The radical $\mathfrak{p} = \operatorname{rad}(\mathfrak{q})$ is then prime, and it is the smallest prime that contains $\mathfrak{q}$ (A4, @prop:noeth-primary-radical). We say that $\mathfrak{q}$ is $\mathfrak{p}$-primary. A4 writes $\sqrt{I}$ for the radical, and we keep writing $\operatorname{rad}(I)$, as in @def:prsp-radical.

## Two tools

Two facts about primary ideals come up again and again. The first uses the *ideal quotient*
$$ (I : x) = \{ a \in A : ax \in I \} $$ {#eq:pdec-colon}
of an ideal $I$ by an element $x$. It is an ideal that contains $I$, and $(I : x) = A$ exactly when $x \in I$. In $A/I$ it is the annihilator of the class of $x$, pulled back to $A$.

::: lemma lem:pdec-colon-primary (Quotients of a primary ideal)
Let $\mathfrak{q}$ be $\mathfrak{p}$-primary and $x \in A$.

1. If $x \in \mathfrak{q}$, then $(\mathfrak{q} : x) = A$.
2. If $x \notin \mathfrak{q}$, then $(\mathfrak{q} : x)$ is $\mathfrak{p}$-primary.
3. If $x \notin \mathfrak{p}$, then $(\mathfrak{q} : x) = \mathfrak{q}$.
:::

::: proof
Part 1 holds by the definition. For part 2, let $x \notin \mathfrak{q}$. If $a \in (\mathfrak{q} : x)$, then $ax \in \mathfrak{q}$ with $x \notin \mathfrak{q}$, so $a^n \in \mathfrak{q}$ for some $n$, and $a \in \mathfrak{p}$. So $\mathfrak{q} \subseteq (\mathfrak{q} : x) \subseteq \mathfrak{p}$, and taking radicals gives $\operatorname{rad}(\mathfrak{q} : x) = \mathfrak{p}$. Now let $ab \in (\mathfrak{q} : x)$ with $b \notin \mathfrak{p}$. Then $(ax) b \in \mathfrak{q}$, and no power of $b$ lies in $\mathfrak{q}$. So $ax \in \mathfrak{q}$ and $a \in (\mathfrak{q} : x)$. This shows that $(\mathfrak{q} : x)$ is primary. For part 3, let $ax \in \mathfrak{q}$. No power of $x$ lies in $\mathfrak{q}$, so $a \in \mathfrak{q}$.
:::

::: lean lem:pdec-colon-primary
:::

::: lemma lem:pdec-intersection (Primary ideals with one radical)
If $\mathfrak{q}_1, \dots, \mathfrak{q}_r$ are $\mathfrak{p}$-primary, then so is $\mathfrak{q} = \mathfrak{q}_1 \cap \dots \cap \mathfrak{q}_r$.
:::

::: proof
The radical of a finite intersection is the intersection of the radicals, so $\operatorname{rad}(\mathfrak{q}) = \mathfrak{p}$. Let $ab \in \mathfrak{q}$ with $a \notin \mathfrak{q}$. Then $a \notin \mathfrak{q}_j$ for some $j$, so $b^n \in \mathfrak{q}_j$ for some $n$, and $b \in \mathfrak{p} = \operatorname{rad}(\mathfrak{q})$.
:::

::: lean lem:pdec-intersection
:::

The radicals matter here. The ideals $(x)$ and $(y)$ of $k[x, y]$ are prime, but $(x) \cap (y) = (xy)$ is not primary.

## A maximal radical

Chapter 3 noted that the ideal $(x^2, xy, y^3)$ is squeezed between $(x, y)^3$ and $(x, y)$ (@ex:nart-staircase). Such an ideal is always primary.

::: proposition prop:pdec-maximal-radical (A maximal radical gives a primary ideal)
Let $\mathfrak{q}$ be an ideal of $A$ whose radical $\mathfrak{m}$ is a maximal ideal. Then $\mathfrak{q}$ is $\mathfrak{m}$-primary. In particular every power $\mathfrak{m}^n$ of a maximal ideal is $\mathfrak{m}$-primary.
:::

::: proof
The primes of $A/\mathfrak{q}$ match the primes of $A$ that contain $\mathfrak{q}$. Each of these contains $\operatorname{rad}(\mathfrak{q}) = \mathfrak{m}$, so it equals $\mathfrak{m}$. Hence $A/\mathfrak{q}$ has exactly one prime $\mathfrak{m}/\mathfrak{q}$, which is its nilradical by @cor:prsp-radical-primes. An element outside $\mathfrak{m}/\mathfrak{q}$ lies in no maximal ideal, so it is a unit. A zero divisor is not a unit, so it lies in $\mathfrak{m}/\mathfrak{q}$ and is nilpotent. Also $\mathfrak{q} \neq A$, since $\operatorname{rad}(\mathfrak{q}) \neq A$. For the last claim, $\operatorname{rad}(\mathfrak{m}^n) = \mathfrak{m}$, since a prime contains $\mathfrak{m}^n$ exactly when it contains $\mathfrak{m}$.
:::

::: lean prop:pdec-maximal-radical
:::

@exr:pdec-maximal-radical asks for the details. So $(x^2, xy, y^3)$, $(x^2, y)$ and $(x, y)^n$ are $(x, y)$-primary, and $(p^n, x)$ is $(p, x)$-primary in $\mathbb{Z}[x]$ for a prime $p$.

The radical must be maximal, not only prime. In $k[x, y]$ the ideal $(x^2, xy)$ has the prime radical $(x)$, but it is not primary: $x \cdot y \in (x^2, xy)$, while $x \notin (x^2, xy)$ and no power of $y$ lies in $(x)$.

## Powers of primes

A4, @pit:noeth-prime-power found a prime whose square is not primary. Here is the full picture, on the cone $xy = z^2$ (@fig:pdec-cone).

::: proposition prop:pdec-power-not-primary (A square that is not primary)
Let $A = k[x, y, z]/(xy - z^2)$, and write $x, y, z$ for the classes of the variables. Let $\mathfrak{p} = (x, z)$ and $\mathfrak{m} = (x, y, z)$.

1. The ideal $\mathfrak{p}$ is prime, and $\mathfrak{m}$ is maximal.
2. The ideal $\mathfrak{p}^2$ is not primary.
3. $\mathfrak{p}^2 = (x) \cap \mathfrak{m}^2$, where $(x)$ is $\mathfrak{p}$-primary and $\mathfrak{m}^2$ is $\mathfrak{m}$-primary.
:::

::: proof
The relation $xy - z^2$ is homogeneous of degree $2$, so $A$ is graded, with $x, y, z$ a basis of its part of degree $1$. Part 1 holds since $A/\mathfrak{p} \cong k[y]$ and $A/\mathfrak{m} \cong k$. For part 2, $xy = z^2 \in \mathfrak{p}^2$. But $x \notin \mathfrak{p}^2$, since every element of $\mathfrak{p}^2$ has its terms in degree at least $2$, and no power of $y$ lies in $\operatorname{rad}(\mathfrak{p}^2) = \mathfrak{p}$.

For part 3, $\mathfrak{p}^2 = (x^2, xz, z^2) = (x^2, xz, xy) = x \mathfrak{m}$, since $z^2 = xy$. The quotient $A/(x) \cong k[y, z]/(z^2)$ has the nilradical $(z)$. An element outside $(z)$ has the form $f + zg$ with $f, g \in k[y]$ and $f \neq 0$. If $(f + zg)(u + zv) = 0$ with $u, v \in k[y]$, then $fu = 0$ and $fv + gu = 0$, so $u = v = 0$. So every zero divisor lies in $(z)$, and $(x)$ is primary, with the radical $(x, z) = \mathfrak{p}$. The ideal $\mathfrak{m}^2$ is $\mathfrak{m}$-primary by @prop:pdec-maximal-radical. Now $x \mathfrak{m}$ lies in both. Conversely, let $xg \in \mathfrak{m}^2$ and write $g = c + h$ with $c \in k$ and $h \in \mathfrak{m}$. Then $xh \in \mathfrak{m}^2$, so $cx \in \mathfrak{m}^2$, and $c = 0$ by the grading. So $xg = xh \in x \mathfrak{m}$.
:::

::: lean prop:pdec-power-not-primary
:::

@exr:pdec-power-not-primary fills in the steps. As in @sec:pdec-opening, $\mathfrak{p}$ is a line, here $x = z = 0$ on the cone, and $\mathfrak{p}^2$ is the doubled line with an embedded point at the vertex.

::: figure fig:pdec-cone {fig=a7-pdec-cone width=0.6}
The real cone $xy = z^2$ with the line $x = z = 0$ on it, the zero set of $\mathfrak{p} = (x, z)$. The square $\mathfrak{p}^2$ is the doubled line, with an embedded point at the vertex, where the cone is singular.
:::

## Symbolic powers

The good part of $\mathfrak{p}^2$ above is $(x)$. It has a name.

::: definition def:pdec-symbolic-power (Symbolic power)
Let $\mathfrak{p}$ be a prime of $A$ and $n \ge 1$. The $n$-th **symbolic power** of $\mathfrak{p}$ is
$$ \mathfrak{p}^{(n)} = \{ a \in A : sa \in \mathfrak{p}^n \text{ for some } s \notin \mathfrak{p} \} . $$
:::

::: lean def:pdec-symbolic-power
:::

Let $\iota : A \to A_{\mathfrak{p}}$ be the map to the local ring. Then $\mathfrak{p}^{(n)} = \iota^{-1}(\mathfrak{p}^n A_{\mathfrak{p}})$. Indeed, if $sa \in \mathfrak{p}^n$, then $a/1 = sa/s$ lies in $\mathfrak{p}^n A_{\mathfrak{p}}$. If $a/1 = b/s$ with $b \in \mathfrak{p}^n$, then $tsa = tb \in \mathfrak{p}^n$ for some $t \notin \mathfrak{p}$. So $\mathfrak{p}^{(n)}$ contains $\mathfrak{p}^n$, and it lies in $\mathfrak{p}$.

::: proposition prop:pdec-symbolic (The symbolic power is primary)
The ideal $\mathfrak{p}^{(n)}$ is $\mathfrak{p}$-primary, and it is the smallest $\mathfrak{p}$-primary ideal that contains $\mathfrak{p}^n$. So $\mathfrak{p}^{(n)} = \mathfrak{p}^n$ exactly when $\mathfrak{p}^n$ is primary.
:::

::: proof
By @prop:lclz-operations, part 4, the radical of $\mathfrak{p}^n A_{\mathfrak{p}}$ is $\mathfrak{p} A_{\mathfrak{p}}$, the maximal ideal of @prop:lclz-local. So $\mathfrak{p}^n A_{\mathfrak{p}}$ is primary by @prop:pdec-maximal-radical. The contraction of a primary ideal along a ring map is primary, with the contracted radical. Indeed, for $\varphi : A \to B$ and $\mathfrak{Q}$ primary in $B$, the ring $A/\varphi^{-1}(\mathfrak{Q})$ is a nonzero subring of $B/\mathfrak{Q}$, so its zero divisors are nilpotent. And $a^n \in \varphi^{-1}(\mathfrak{Q})$ exactly when $\varphi(a)^n \in \mathfrak{Q}$. The contraction of $\mathfrak{p} A_{\mathfrak{p}}$ is $\mathfrak{p}$ by @thm:lclz-prime-correspondence, so $\mathfrak{p}^{(n)}$ is $\mathfrak{p}$-primary. Let $\mathfrak{q} \supseteq \mathfrak{p}^n$ be $\mathfrak{p}$-primary, and $a \in \mathfrak{p}^{(n)}$. Then $sa \in \mathfrak{q}$ for some $s \notin \mathfrak{p}$. No power of $s$ lies in $\mathfrak{q}$, so $a \in \mathfrak{q}$.
:::

::: lean prop:pdec-symbolic
:::

On the cone, $y \notin \mathfrak{p}$ and $yx = z^2 \in \mathfrak{p}^2$, so $x \in \mathfrak{p}^{(2)}$. Since $(x)$ is $\mathfrak{p}$-primary and contains $\mathfrak{p}^2$, the proposition gives $\mathfrak{p}^{(2)} \subseteq (x)$. So $\mathfrak{p}^{(2)} = (x)$, which strictly contains $\mathfrak{p}^2$ (@exr:pdec-symbolic-square). In a polynomial ring over $k$ the powers of a prime generated by variables are primary, so their symbolic powers are the ordinary ones (@exr:pdec-variables).

::: check chk:pdec-primary
1. Is $(x^3, y^2)$ primary in $k[x, y]$? What is its radical?
2. Find $((x^2, y) : x)$ and $((x^2, y) : y + 1)$ in $k[x, y]$.
3. Is $(4, 2x)$ primary in $\mathbb{Z}[x]$?
:::
