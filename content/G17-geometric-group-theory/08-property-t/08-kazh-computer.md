---
title: Property (T) by computer
---

In the last proofs a clever idea came first, and a number came at the end. In this section we turn this around. One equation in the group ring proves property (T), and a computer can look for its solution.

## An equation in the group ring

Let $S$ be a finite symmetric set of generators of $G$ with $1 \notin S$. The group ring $\mathbb{R}[G]$ consists of the finite sums $\xi = \sum_g \xi_g\,g$ with real coefficients. Let $\xi^* = \sum_g \xi_g\,g^{-1}$. Then $(\xi\eta)^* = \eta^*\xi^*$. A *sum of squares* is an element of the form $\xi_1^*\xi_1 + \dots + \xi_n^*\xi_n$. The *Laplace element* of $S$ is
$$ \Delta = |S| - \sum_{s \in S} s = \frac12 \sum_{s \in S} (1 - s)^*(1 - s) , $$ {#eq:kazh-laplace}
since $(1 - s)^*(1 - s) = 2 - s - s^{-1}$. In this section we do not divide by $|S|$, so $\Delta$ is $|S|$ times the operator of Chapter 3.

A unitary representation $\pi$ gives an operator $\pi(\xi) = \sum_g \xi_g\,\pi(g)$ for each $\xi$. Then $\pi(\xi^*)$ is the adjoint of $\pi(\xi)$, and $\langle \pi(\xi^*\xi)v, v \rangle = \|\pi(\xi)v\|^2 \geq 0$. So a sum of squares gives a positive operator in *each* representation.

::: proposition prop:kazh-ozawa (Property (T) from a sum of squares)
Let $\varepsilon > 0$. If $\Delta^2 - \varepsilon\Delta$ is a sum of squares in $\mathbb{R}[G]$, then $\big( S, \sqrt{2\varepsilon/|S|} \big)$ is a Kazhdan pair of $G$.
:::

::: proof
Let $\pi$ be a unitary representation and $T = \pi(\Delta)$. By @eq:kazh-laplace
$$ \langle Tv, v \rangle = \frac12 \sum_{s \in S} \|\pi(s)v - v\|^2 . $$
So $T$ is a positive operator, and its kernel is the space of the fixed vectors. The hypothesis gives $\|Tv\|^2 - \varepsilon\langle Tv, v \rangle \geq 0$ for all $v$. If no vector $\neq 0$ is fixed, then $\ker T = 0$, and @lem:kazh-gap says
$$ \varepsilon\|v\|^2 \leq \langle Tv, v \rangle \leq \frac{|S|}{2} \max_{s \in S} \|\pi(s)v - v\|^2 \qquad \text{for all } v . $$
So some $s \in S$ moves $v$ by at least $\sqrt{2\varepsilon/|S|}\,\|v\|$.
:::

The surprise is the converse. Ozawa proved that for each group with property (T) such an equation exists. If $\varepsilon$ is rational and less than the gap of $\Delta$ in all representations, then there is even a sum $\sum r_i\,\xi_i^*\xi_i$ with rational numbers $r_i > 0$ and rational coefficients in the $\xi_i$ [@ozawa2016]. So property (T) always has a proof that consists of finitely many numbers.

::: example ex:kazh-integers-squares (No equation for the integers)
Let $G = \mathbb{Z}$ and $S = \{ 1, -1 \}$. In the character $k \mapsto e^{ik\theta}$ the element $\Delta$ is the number $x = 2 - 2\cos\theta$, and $\Delta^2 - \varepsilon\Delta$ is $x^2 - \varepsilon x$. For $0 < x < \varepsilon$ this is negative (@fig:kazh-squares). A sum of squares is $\geq 0$ in each character. So for no $\varepsilon > 0$ there is an equation, as it must be.
:::

::: figure fig:kazh-squares {fig=g17-kazh-squares width=0.85}
The value of $\Delta^2 - \varepsilon\Delta$ at the characters of $\mathbb{Z}$ for $\varepsilon = 1$. It is negative for $0 < |\theta| < \frac\pi3$. For a smaller $\varepsilon$ the negative part becomes smaller, but it does not disappear.
:::

::: example ex:kazh-seven-squares (The seven generators again)
For the group of @ex:kazh-seven let $S$ be the $14$ generators and inverses. Put $T = \frac{1}{14}\Delta$ and $\lambda = \frac{28}{53} = 0.5283$, a little less than $\lambda_1$. The quadratic form
$$ q(f) = \sum_{\{a, b\}} (f(a) - f(b))^2 - \lambda \Big( 3\sum_a f(a)^2 - 42\,m^2 \Big) , \qquad m = \frac{1}{14}\sum_a f(a) , $$
on $\mathbb{R}^{14}$ is positive semidefinite with rational coefficients. So it is a sum $\sum_i r_i\,\ell_i(f)^2$ with rational $r_i > 0$ and rational linear forms $\ell_i$. We put $f(a) = a \in \mathbb{R}[G]$ and read $\ell^2$ as $\ell^*\ell$. The count of @thm:kazh-zuk now happens in the group ring and gives
$$ \sum_i r_i\,\ell_i^*\ell_i = 42\big( T - \lambda(2T - T^2) \big) = 42\lambda \Big( T^2 - \tfrac{3}{28}\,T \Big) . $$
Hence $\Delta^2 - \frac32\Delta$ is a sum of squares, with exact fractions. The constant is $\sqrt{3/14} = 0.4629$. So Żuk's criterion produces an equation of the kind that Ozawa's theorem promises.
:::

## From approximate numbers to a proof

For most groups we do not know the equation, so we let a computer find it. Choose a finite set $E \subseteq G$, for example the ball $B(2)$. The sums of squares of elements $\xi_i$ with coefficients only on $E$ are the elements
$$ \sum_{g, h \in E} P_{gh}\,g^{-1}h \qquad \text{with a positive semidefinite matrix } P . $$
So we look for a matrix $P \geq 0$ and a large $\varepsilon$ such that for each $x \in G$ the sum of the $P_{gh}$ with $g^{-1}h = x$ is the coefficient of $x$ in $\Delta^2 - \varepsilon\Delta$. These are finitely many linear equations. A linear function is to be made large under linear equations and the condition $P \geq 0$: this is a *semidefinite program*. Good programs exist for it, but they give floating point numbers, and the equations hold only up to a small error. The next result turns the error into a small loss of $\varepsilon$.

::: proposition prop:kazh-rounding (An error is allowed)
Let $b \in \mathbb{R}[G]$ with $b = b^*$ and $\sum_g b_g = 0$, and let $R = \sum_g |b_g|\,|g|_S^2$. Then $b + R\Delta$ is a sum of squares.

So if $\Delta^2 - \varepsilon\Delta = \sum_i \xi_i^*\xi_i + b$, then $\Delta^2 - (\varepsilon - R)\Delta$ is a sum of squares.
:::

::: proof
*One element.* Let $g = s_1 \cdots s_n$ with $n = |g|_S$ and $s_j \in S$. Put $a_j = s_1 \cdots s_{j-1}(1 - s_j)$. The sum of the $a_j$ is $1 - g$, and $a_j^*a_j = (1 - s_j)^*(1 - s_j)$. The identity
$$ n \sum_j a_j^*a_j - \Big( \sum_j a_j \Big)^* \Big( \sum_j a_j \Big) = \sum_{i < j} (a_i - a_j)^*(a_i - a_j) $$
shows that $n \sum_j (1 - s_j)^*(1 - s_j) - (1 - g)^*(1 - g)$ is a sum of squares. For each $s \in S$ the element $2\Delta - (1 - s)^*(1 - s)$ is a sum of squares by @eq:kazh-laplace. So $2n^2\Delta - (1 - g)^*(1 - g)$ is one too.

*All elements.* Since $b = b^*$ and the sum of the $b_g$ is $0$,
$$ b = \frac12 \sum_g b_g(g + g^{-1} - 2) = -\frac12 \sum_g b_g(1 - g)^*(1 - g) . $$
We add $\frac12\sum_g |b_g|(1 - g)^*(1 - g)$ and get a sum of squares. By the first step $R\Delta$ minus this last sum is a sum of squares too. The second statement follows, since $\Delta^2 - (\varepsilon - R)\Delta = \sum_i \xi_i^*\xi_i + (b + R\Delta)$.
:::

So a computer proof has two parts. The search may be inexact, and nobody has to trust it. The check is a finite computation with fractions: round the $\xi_i$, compute the error $b$ exactly, and compute $R$. If $\varepsilon - R > 0$, then the group has property (T). For a finite group we can do the search without a semidefinite program, since there $\Delta^2 - \varepsilon\Delta$ has a square root in the group ring.

::: algorithm alg:kazh-squares (A sum of squares with rounding)
Input: a finite group with $S$, a rational $\varepsilon$ less than the least positive eigenvalue of $\Delta$, a denominator $D$. Output: an element $\xi = \xi^*$ with rational coefficients and a number $\varepsilon'$ such that $\Delta^2 - \varepsilon'\Delta$ is $\xi^*\xi$ plus a sum of squares.

1. Compute the eigenvalues and eigenvectors of the matrix of the multiplication by $\Delta^2 - \varepsilon\Delta$ in floating point numbers. The square roots of the eigenvalues give an approximate square root $q$ in the group ring.
2. Round $\frac12(q_g + q_{g^{-1}})$ to a multiple $\xi_g$ of $\frac1D$. Change $\xi_1$ such that the sum of the $\xi_g$ is $0$.
3. Compute $b = \Delta^2 - \varepsilon\Delta - \xi^2$ and $R = \sum_g |b_g||g|_S^2$ with exact fractions.
4. Return $\xi$ and $\varepsilon' = \varepsilon - R$.
:::

In step 3 the sum of the $b_g$ is $0$, since the coefficients of $\Delta$ and of $\xi$ have the sum $0$. In @exr:kazh-frobenius you use the algorithm for a group with $21$ elements.

```go file=examples/G17/property_t/squares.go region=squares
```

## What computers have found

Netzer and Thom were the first to use the method. They found an equation for $SL(3, \mathbb{Z})$ with $\varepsilon = \frac16$ for the $12$ elementary matrices and inverses [@netzerthom2015]. Kaluba and Nowak improved it to $\varepsilon = 0.5405$ [@kalubanowak2018].

Then came a group for which no other proof was known. Let $\operatorname{Aut}(F_n)$ be the group of the automorphisms of the free group $F_n$.

- For $n = 5$, Kaluba, Nowak and Ozawa proved with a computer that $\operatorname{Aut}(F_5)$ has property (T) [@kalubanowakozawa2019].
- For $n \geq 6$, Kaluba, Kielak and Nowak proved it for all $n$ at the same time [@kalubakielaknowak2021]. One equation, found by a computer for a small $n$, gives equations for all larger $n$.
- For $n = 4$ there is a preprint of Nitsche with a computer proof [@nitsche2020]. For all large $n$ he later gave a proof without a computer [@nitsche2026].
- For $n = 2$ and $n = 3$ the group does not have the property. For $n = 2$ it has the quotient $GL(2, \mathbb{Z})$, which contains $SL(2, \mathbb{Z})$ with index $2$. For $n = 3$ it has a subgroup of finite index with a surjective homomorphism to $\mathbb{Z}$ [@grunewaldlubotzky2009].

Property (T) goes to subgroups of finite index (@exr:kazh-index). With @cor:kazh-abelian and @ex:kazh-sl2 this explains the last line.

::: check chk:kazh-computer
1. Compute $\Delta^2$ for $G = \mathbb{Z}/2$ with $S = \{ s \}$. For which $\varepsilon$ is $\Delta^2 - \varepsilon\Delta$ a sum of squares?
2. Why must the sum of the coefficients of the error $b$ be $0$ in @prop:kazh-rounding?
3. An error has $|b_g| \leq 10^{-6}$, and it is $0$ outside the ball $B(4)$, which has $10000$ elements. How much of $\varepsilon$ is lost at most?
:::
