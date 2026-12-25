---
title: The abstract Jordan decomposition
---

A semisimple Lie algebra $L$ comes with one module that needs no choice, the adjoint module. We split $\operatorname{ad} x$ into its two parts and show that both parts come from elements of $L$.

## The parts of a derivation

::: lemma lem:ssla-derivation-parts (The parts of a derivation) {lean="none: needs the Jordan decomposition of a derivation as derivations; Mathlib does not state it"}
Let $L$ be a Lie algebra of finite dimension over $\mathbb{C}$, and let $D$ be a derivation of $L$. Let $D = D_s + D_n$ be its Jordan-Chevalley decomposition as an operator on $L$. Then $D_s$ and $D_n$ are derivations of $L$.
:::

::: proof
For $a \in \mathbb{C}$ let $L_a$ be the [[generalized-eigenspace|generalized eigenspace]] of $D$, the space of the $x \in L$ with $(D - a)^kx = 0$ for some $k$. The space $L$ is the direct sum of the $L_a$. We first check that $D_s$ is the operator that multiplies $L_a$ by $a$. If $D_sx = ax$, then $(D - a)x = D_nx$. Since $D_n$ commutes with $D$, it follows that $(D - a)^kx = D_n^kx$, which is $0$ for large $k$. So the eigenspace of $D_s$ for $a$ lies in $L_a$. Both families of spaces have the direct sum $L$, so they are equal.

Now let $x \in L_a$ and $y \in L_b$. The rule for a derivation gives
$$ (D - a - b)[x, y] = [(D - a)x, y] + [x, (D - b)y] . $$
We apply this $k$ times. As in the binomial theorem, with $\binom{k}{i} + \binom{k}{i-1} = \binom{k+1}{i}$ in the induction step,
$$ (D - a - b)^k[x, y] = \sum_{i=0}^{k} \binom{k}{i} \left[(D - a)^ix, (D - b)^{k-i}y\right] . $$ {#eq:ssla-binomial}
For large $k$, each term has $(D - a)^ix = 0$ or $(D - b)^{k-i}y = 0$. So $[x, y] \in L_{a+b}$, and
$$ D_s[x, y] = (a + b)[x, y] = [D_sx, y] + [x, D_sy] . $$
Both sides are bilinear in $x$ and $y$, and the spaces $L_a$ span $L$. So $D_s$ is a derivation. The derivations form a vector space, so $D_n = D - D_s$ is one too.
:::

## The decomposition in $L$

::: theorem thm:ssla-abstract-jordan (Abstract Jordan decomposition) {lean="none: Mathlib has no abstract Jordan decomposition in a semisimple Lie algebra"}
Let $L$ be a semisimple Lie algebra over $\mathbb{C}$, and let $x \in L$. There are unique elements $x_s$ and $x_n$ in $L$ with

1. $x = x_s + x_n$;
2. $\operatorname{ad} x_s$ diagonalizable and $\operatorname{ad} x_n$ nilpotent;
3. $[x_s, x_n] = 0$.

If $y \in L$ and $[x, y] = 0$, then $[x_s, y] = [x_n, y] = 0$.
:::

::: proof
The center $Z(L)$ is an abelian ideal, so it is $0$ (@prop:nsol-no-abelian). So the map $x \mapsto \operatorname{ad} x$ is injective. By @thm:kill-derivations-inner its image is all of $\operatorname{Der} L$.

Let $D = \operatorname{ad} x$. By @lem:ssla-derivation-parts, $D_s$ and $D_n$ are derivations. So $D_s = \operatorname{ad} x_s$ and $D_n = \operatorname{ad} x_n$ for unique $x_s, x_n \in L$. From $\operatorname{ad}(x_s + x_n) = \operatorname{ad} x$ we get part 1. Part 2 holds by the choice of $D_s$ and $D_n$. Also $\operatorname{ad}[x_s, x_n] = [D_s, D_n] = 0$, so $[x_s, x_n] = 0$.

For uniqueness, let $x = s + n$ have the three properties. Then $\operatorname{ad} x = \operatorname{ad} s + \operatorname{ad} n$ is a sum of a diagonalizable and a nilpotent operator that commute. By @thm:minp-jordan-chevalley these operators are $D_s$ and $D_n$. Since $\operatorname{ad}$ is injective, $s = x_s$ and $n = x_n$.

Last, let $[x, y] = 0$. Then $Dy = 0$, so $y \in L_0$, and $D_s$ is $0$ on $L_0$. So $[x_s, y] = D_sy = 0$ and $[x_n, y] = Dy - D_sy = 0$.
:::

::: definition def:ssla-abstract-jordan (Abstract Jordan decomposition) {lean="none: Mathlib has no abstract Jordan decomposition in a semisimple Lie algebra"}
Let $L$ be a semisimple Lie algebra over $\mathbb{C}$ and $x \in L$. The equation $x = x_s + x_n$ of @thm:ssla-abstract-jordan is the **abstract Jordan decomposition** of $x$. We call $x_s$ the semisimple part and $x_n$ the nilpotent part of $x$.
:::

::: definition def:ssla-semisimple-element (Semisimple element)
Let $L$ be a semisimple Lie algebra over $\mathbb{C}$. An element $x \in L$ is a **semisimple element of a Lie algebra** when $\operatorname{ad} x$ is diagonalizable.
:::

::: lean def:ssla-semisimple-element
:::

So $x$ is semisimple exactly when $x_n = 0$. It is [[ad-nilpotent-element|ad-nilpotent]] (@def:nsol-ad-nilpotent) exactly when $x_s = 0$. Only $x = 0$ is both: an operator that is diagonalizable and nilpotent is $0$, and $\operatorname{ad}$ is injective.

## The parts of a matrix

When $L$ consists of matrices, $x$ also has parts as a matrix. We compare the two pairs.

Let $V$ be a space of finite dimension over $\mathbb{C}$, and let $x = s + n$ be the Jordan-Chevalley decomposition of $x \in \mathfrak{gl}(V)$. Choose a basis of $V$ with $s = \operatorname{diag}(a_1, \dots, a_m)$. Then $[s, E_{ij}] = (a_i - a_j)E_{ij}$, so $\operatorname{ad} s$ is diagonalizable on $\mathfrak{gl}(V)$. The map $\operatorname{ad} n$ is nilpotent by @lem:nsol-ad-of-nilpotent. The two commute, since $[\operatorname{ad} s, \operatorname{ad} n] = \operatorname{ad}[s, n] = 0$. So on $\mathfrak{gl}(V)$
$$ (\operatorname{ad} x)_s = \operatorname{ad} s, \qquad (\operatorname{ad} x)_n = \operatorname{ad} n . $$ {#eq:ssla-ad-parts}

Now let $L \subseteq \mathfrak{gl}(V)$ be semisimple with $x \in L$. If $s$ and $n$ happen to lie in $L$, then $\operatorname{ad} s$ and $\operatorname{ad} n$ map $L$ into itself. On $L$ they are still diagonalizable and nilpotent. So $x_s = s$ and $x_n = n$ by the uniqueness in @thm:ssla-abstract-jordan. For $L = \mathfrak{sl}_n$ we saw in Section 5.1 that $s$ and $n$ do lie in $L$. So in $\mathfrak{sl}_n$ the abstract decomposition is the one of matrices. Section 5.6 proves the same for every semisimple $L \subseteq \mathfrak{gl}(V)$.

::: example ex:ssla-ad-sl3 (The adjoint map of the matrix of Section 5.1)
Take $x = s + n$ from @ex:ssla-sl3-parts. The matrix $s$ is conjugate to $\operatorname{diag}(1, 1, -2)$, and conjugation is an automorphism of $\mathfrak{sl}_3$. So the eigenvalues of $\operatorname{ad} s$ on $\mathfrak{sl}_3$ are the differences $a_i - a_j$ for $i \neq j$ and $0$ twice, for the diagonal matrices of trace $0$. This gives $3$ and $-3$, twice each, and $0$ four times. The numbers of eigenvalues add up to $8$.

For $n = E_{12}$ we have $n^2 = 0$, so $(\operatorname{ad} n)^3 = 0$ (@lem:nsol-ad-of-nilpotent). Also
$$ (\operatorname{ad} n)^2E_{21} = [E_{12}, E_{11} - E_{22}] = -2E_{12} \neq 0 . $$
So $\operatorname{ad} x$ has the same eigenvalues as $\operatorname{ad} s$, and it is not diagonalizable.
:::

::: example ex:ssla-sl2-parts (The parts in $\mathfrak{sl}_2$)
By @ex:ssla-sl2-types each $x \in \mathfrak{sl}_2(\mathbb{C})$ is diagonalizable or nilpotent as a matrix. So $x = x_s$ when $\det x \neq 0$, and $x = x_n$ when $\det x = 0$. The nilpotent elements $\alpha e + \beta h + \gamma f$ are those with $\beta^2 + \alpha\gamma = 0$, a cone in $\mathfrak{sl}_2$. The map $x \mapsto x_s$ is not linear. For example, $e_s = f_s = 0$, but $(e + f)_s = e + f$.
:::

The theorem needs a semisimple $L$. In the algebra $\mathbb{C}x$ of dimension $1$, $\operatorname{ad}$ is $0$, and it cannot see $x$. In the Heisenberg algebra all $\operatorname{ad} x$ are nilpotent, and $x_n$ would not be unique, since we could add an element of the center to it.

::: check chk:ssla-jordan
1. Find the abstract Jordan decomposition of $h + e$ in $\mathfrak{sl}_2(\mathbb{C})$.
2. Let $L = L_1 \oplus L_2$ be the sum of two semisimple ideals over $\mathbb{C}$, and let $x = y + z$ with $y \in L_1$ and $z \in L_2$. Express $x_s$ by the parts of $y$ and $z$.
3. Let $x \in L$ and $a \in \mathbb{C}$. Find $(ax)_s$.
:::
