---
title: Pieri's rules
---

Pieri's rules multiply a Schur function by $h_k$ or by $e_k$. We first see the answer in one example. Take $\mu = (2, 1)$ and $k = 2$. The partitions $\lambda$ for which $\lambda/(2, 1)$ is a horizontal strip of two cells are $(4, 1)$, $(3, 2)$, $(3, 1, 1)$ and $(2, 2, 1)$. These are the four $\lambda$ of the worked example in @sec:schf-alternants. @fig:schf-strips shows the four strips.

::: figure fig:schf-strips {fig=d6-schf-strips width=0.9}
The four horizontal strips of two cells on the shape $(2, 1)$. White cells form $(2, 1)$, and the two shaded cells form the strip. The labels give the shapes $(4, 1)$, $(3, 2)$, $(3, 1, 1)$ and $(2, 2, 1)$. No two shaded cells lie in one column.
:::

::: theorem thm:schf-pieri (Pieri's rules) {lean="none: Mathlib has no ring of symmetric functions in infinitely many variables"}
Let $\mu$ be a partition and $k \ge 0$. In $\Lambda$,

$$ s_\mu \, h_k = \sum_{\lambda} s_\lambda , \qquad s_\mu \, e_k = \sum_{\nu} s_\nu , $$ {#eq:schf-pieri}

where $\lambda$ runs over the partitions for which $\lambda/\mu$ is a horizontal strip of $k$ cells, and $\nu$ over the partitions for which $\nu/\mu$ is a vertical strip of $k$ cells. In $n$ variables the same holds for every $n \ge 1$, with the sums restricted to $\ell(\lambda) \le n$ and $\ell(\nu) \le n$.
:::

::: proof
First let $n \ge 1$ and work in $x_1, \dots, x_n$. If $\ell(\mu) > n$, then $s_\mu = 0$ by @lem:schf-first-column, and every $\lambda \supseteq \mu$ has $\ell(\lambda) > n$, so both sides are $0$. If $\ell(\mu) \le n$, divide @eq:schf-alternant-pieri-h by $a_\delta$ and use @thm:schf-bialternant. This gives the rule in $n$ variables. The rule for $e_k$ is the same.

Now let $d = \lvert \mu \rvert + k$ and $n \ge d$. Every $\lambda$ in the sums has $\ell(\lambda) \le \lvert \lambda \rvert = d \le n$, so in $n$ variables no term is lost. Both sides of each rule in @eq:schf-pieri lie in $\Lambda^d$, and $\pi_n$ maps them to the two sides of the rule in $n$ variables. By @prop:symf-truncation, $\pi_n$ is injective on $\Lambda^d$, so the two sides are equal in $\Lambda$.
:::

So $s_{21} h_2 = s_{41} + s_{32} + s_{311} + s_{221}$. In $n = 2$ variables the term $s_{311}$ and the term $s_{221}$ disappear, because they have three rows.

The rules contain the formulas of @cor:schf-orthonormal again. Start from $s_\varnothing = 1$ and apply the rule for $h_{\mu_1}, \dots, h_{\mu_r}$ in turn. The terms of $h_\mu$ are the chains of horizontal strips, so $h_\mu = \sum_\lambda K_{\lambda\mu} s_\lambda$ by @lem:ptab-strips. With $e_k$ we get chains of vertical strips. Transposition turns a chain of vertical strips that ends at $\nu$ into a chain of horizontal strips that ends at $\nu'$. So

$$ e_\mu = \sum_{\lambda \vdash \lvert \mu \rvert} K_{\lambda\mu} \, s_{\lambda'} . $$ {#eq:schf-e-in-s}

::: theorem thm:schf-omega (Omega and the dual Cauchy identity) {lean="none: Mathlib has no ring of symmetric functions in infinitely many variables"}
For every partition $\lambda$, $\omega(s_\lambda) = s_{\lambda'}$. In $\mathbb{Z}[\![x, y]\!]$,

$$ \sum_{\lambda} s_\lambda(x) \, s_{\lambda'}(y) = \prod_{i, j \ge 1} (1 + x_i y_j) . $$ {#eq:schf-dual-cauchy}
:::

::: proof
Fix $d \ge 0$. The map $\omega$ is a ring homomorphism with $\omega(h_k) = e_k$ (@thm:symf-omega), so $\omega(h_\mu) = e_\mu$. Apply $\omega$ to part 3 of @cor:schf-orthonormal and compare with @eq:schf-e-in-s. For each $\mu \vdash d$ this gives

$$ \sum_{\lambda \vdash d} K_{\lambda\mu} \bigl( \omega(s_\lambda) - s_{\lambda'} \bigr) = 0 . $$

By @prop:schf-basis the matrix $(K_{\lambda\mu})_{\lambda, \mu \vdash d}$ is unitriangular in a suitable order of the partitions, so it is invertible. Hence $\omega(s_\lambda) = s_{\lambda'}$ for each $\lambda \vdash d$.

By @eq:hinn-kernel-hm and @eq:schf-e-in-s,

$$ \prod_{i, j \ge 1} (1 + x_i y_j) = \sum_\mu e_\mu(x) \, m_\mu(y) = \sum_\lambda s_{\lambda'}(x) \sum_\mu K_{\lambda\mu} \, m_\mu(y) = \sum_\lambda s_{\lambda'}(x) \, s_\lambda(y) , $$

with @eq:schf-kostka in the last step. As $\lambda$ runs over all partitions, so does $\lambda'$. Put $\lambda'$ for $\lambda$, and @eq:schf-dual-cauchy follows. Each coefficient is a finite sum, as in @thm:schf-cauchy.
:::

For $\lambda = (n)$ the theorem says $\omega(h_n) = e_n$, since $s_{(n)} = h_n$ and $s_{(1^n)} = e_n$.

## The skew functions as adjoints

The skewing operator $f^\perp$ of @def:hinn-skewing is the adjoint of the product with $f$. For $f = s_\mu$ it gives the skew Schur functions.

::: theorem thm:schf-skew-adjoint (Skew Schur functions and skewing) {lean="none: Mathlib has no ring of symmetric functions in infinitely many variables"}
Let $\lambda$ and $\mu$ be partitions. For every $f \in \Lambda$,

$$ \langle s_{\lambda/\mu}, \, f \rangle = \langle s_\lambda, \, s_\mu f \rangle . $$ {#eq:schf-skew-adjoint}

So $s_{\lambda/\mu} = s_\mu^\perp s_\lambda$, and $\omega(s_{\lambda/\mu}) = s_{\lambda'/\mu'}$. Both claims hold also if $\mu \not\subseteq \lambda$, and then both sides are $0$.
:::

::: proof
Both sides of @eq:schf-skew-adjoint are $\mathbb{Z}$-linear in $f$. By @cor:symf-complete-generators the $h_\alpha$, over all partitions $\alpha$, form a $\mathbb{Z}$-basis of $\Lambda$. So it is enough to take $f = h_\alpha$. Let $\alpha = (\alpha_1, \dots, \alpha_r)$.

The left side. The form is symmetric (@cor:hinn-isometry), so $\langle g, h_\alpha \rangle$ is the coefficient of $m_\alpha$ in $g$, by @def:hinn-hall-inner-product. By @prop:schf-symmetric, the coefficient of $m_\alpha$ in $s_{\lambda/\mu}$ is $K_{\lambda/\mu, \alpha}$, the number of tableaux of shape $\lambda/\mu$ and weight $\alpha$. If $\mu \not\subseteq \lambda$, the left side is $0$.

The right side. Apply @thm:schf-pieri $r$ times. Then $s_\mu h_{\alpha_1} \cdots h_{\alpha_r}$ is the sum of $s_\nu$ over the chains $\mu = \nu^{(0)} \subseteq \dots \subseteq \nu^{(r)} = \nu$ in which $\nu^{(t)}/\nu^{(t-1)}$ is a horizontal strip of $\alpha_t$ cells. By @cor:schf-orthonormal, $\langle s_\lambda, s_\mu h_\alpha \rangle$ is the number of these chains with $\nu = \lambda$. If $\mu \not\subseteq \lambda$, there is no such chain. Otherwise @lem:ptab-strips matches the chains with the tableaux of shape $\lambda/\mu$ and weight $\alpha$. So both sides are $K_{\lambda/\mu, \alpha}$.

By @def:hinn-skewing and @eq:schf-skew-adjoint, $g = s_{\lambda/\mu} - s_\mu^\perp s_\lambda$ has $\langle g, f \rangle = 0$ for all $f \in \Lambda$. Take $f = g$. The form is positive definite by @cor:hinn-isometry, so $g = 0$.

For $\omega$, use that $\omega$ is an isometry, a ring homomorphism and its own inverse (@cor:hinn-isometry and @thm:symf-omega). With @thm:schf-omega, for every $f \in \Lambda$,

$$ \begin{aligned} \langle \omega(s_{\lambda/\mu}), f \rangle &= \langle s_{\lambda/\mu}, \omega f \rangle = \langle s_\lambda, s_\mu \, \omega f \rangle = \langle \omega s_\lambda, \, \omega(s_\mu) f \rangle \\ &= \langle s_{\lambda'}, s_{\mu'} f \rangle = \langle s_{\lambda'/\mu'}, f \rangle . \end{aligned} $$

As above, this gives $\omega(s_{\lambda/\mu}) = s_{\lambda'/\mu'}$. Note that $\mu \subseteq \lambda$ if and only if $\mu' \subseteq \lambda'$.
:::

For example take $\lambda = (2, 1)$ and $\mu = (1)$. The shape $\lambda/\mu$ has two cells, one in row $1$ and one in row $2$, and they do not touch. A tableau puts any two entries in them, so $s_{21/1} = h_1^2 = s_2 + s_{11}$. The theorem gives the same answer. Pieri's rule says $s_1 s_2 = s_3 + s_{21}$ and $s_1 s_{11} = s_{21} + s_{111}$. So $\langle s_{21}, s_1 s_\nu \rangle = 1$ for $\nu = (2)$ and for $\nu = (1, 1)$.

::: check chk:schf-pieri
1. Expand $s_{11} h_2$ and $s_{11} e_2$ by Pieri's rules.
2. Which terms of $s_{21} h_2$ survive in $n = 2$ variables?
3. Compute $s_{(3,1)/(1)}$ in the Schur basis with @eq:schf-skew-adjoint.
:::
