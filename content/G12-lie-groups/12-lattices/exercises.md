---
title: Exercises
---

::: exercise exr:mahl-points {level=1}
Find the point of $\mathcal{F}$ for the lattices with the bases (a) $(1, 0)$, $(0, 1)$; (b) $(3, 1)$, $(1, 2)$; (c) $(3, 0)$, $(1, 1)$; (d) $(2, 0)$, $(1, \sqrt3)$. (The shape of a lattice does not depend on its covolume.)
:::

::: exercise exr:mahl-reduce {level=1}
Reduce the basis $(13, 5)$, $(8, 3)$ by @alg:mahl-reduce. Which lattice is it, and how can one see this without the algorithm?
:::

::: exercise exr:mahl-not-lattice {level=1}
Let $\Gamma \subset SL(2, \mathbb{R})$ be the group of the matrices $\begin{pmatrix} 1 & m \\ 0 & 1 \end{pmatrix}$ with $m \in \mathbb{Z}$. Show that $\Gamma$ is discrete, but not a lattice in $SL(2, \mathbb{R})$.
:::

::: exercise exr:mahl-hexagonal {level=1}
Let $\tau \in \mathcal{F}$.

1. Show that the lattice $\mathbb{Z} + \mathbb{Z}\tau$ has $2$, $4$ or $6$ shortest vectors, and find when each case occurs.
2. Show that an element of $SL(2, \mathbb{Z})$ other than $\pm I$ fixes $\tau$ only if $\tau = i$ or $\tau$ is a corner of $\mathcal{F}$.
3. How many shortest vectors do the lattices in $X_2$ with the largest $\ell$ have?
:::

::: exercise exr:mahl-cocompact {level=2}
Let $\Gamma$ be a discrete subgroup of a Lie group $G$ such that $G/\Gamma$ is compact. Show that $G$ is unimodular and that $\Gamma$ is a lattice in $G$. (Take $u \ge 0$ in $C_c(G)$ with $\sum_\gamma u(g\gamma) = 1$ for all $g$. For a right Haar measure $\nu$ show that $\int u \, d\nu$ is the same number for all such $u$.)
:::

::: exercise exr:mahl-finite-index {level=2}
Let $G$ be a unimodular Lie group whose topology has a countable base, let $\Gamma$ be a discrete subgroup, and let $\Gamma' \subseteq \Gamma$ be a subgroup of finite index $m$. Show that $\operatorname{covol}(\Gamma') = m\operatorname{covol}(\Gamma)$. So $\Gamma'$ is a lattice if and only if $\Gamma$ is one.
:::

::: exercise exr:mahl-unipotent {level=2}
Let $N$ be the group of the real upper triangular $n \times n$ matrices with $1$ on the diagonal. Show that the matrices in $N$ with integer entries are a cocompact lattice in $N$.
:::

::: exercise exr:mahl-short {level=2}
Prove @eq:mahl-short again from the area of a part of $\mathcal{F}$. Then show for $1 \le r \le (4/3)^{1/4}$ that
$$ \lambda_1(\ell < r) = \frac6\pi\Big( \arcsin x_0 + r^2\big( \tfrac12 - x_0 \big) \Big) , \qquad x_0 = \sqrt{1 - r^{-4}} . $$ {#eq:mahl-short-long}
:::

::: exercise exr:mahl-bounded-basis {level=2}
Show that a set $M \subseteq X_n$ has a compact closure if and only if there is a number $R$ such that each $\Lambda \in M$ has a basis whose vectors all have length at most $R$.
:::

::: exercise exr:mahl-forms {level=2}
1. Let $p$ be a prime number with the remainder $3$ on division by $4$. Show that $x^2 + y^2 = pz^2$ has no integer solution other than $(0, 0, 0)$.
2. Find a solution of $x^2 + y^2 = 5z^2$ with $z = 1$. What does @thm:mahl-anisotropic say for the forms $x^2 + y^2 - 7z^2$ and $x^2 + y^2 - 5z^2$?
:::

::: exercise exr:mahl-quadratic {level=2}
Let $\alpha$ be an irrational root of $aX^2 - bX + c$ with integers $a \ne 0$, $b$, $c$, and let $\alpha'$ be the other root. Let $Q(m, q) = am^2 + bmq + cq^2$.

1. Show that $Q(m, q) = a(m + q\alpha)(m + q\alpha')$, and that it is $\ne 0$ for integers $(m, q) \ne (0, 0)$.
2. Find a matrix $M = \begin{pmatrix} 1 & 0 \\ \beta & 1 \end{pmatrix}\begin{pmatrix} 1 & \alpha \\ 0 & 1 \end{pmatrix}$ such that $M^{-1}g_tM$ preserves $Q$ for all $t$.
3. Conclude from @thm:mahl-anisotropic that $\alpha$ is badly approximable.
:::

::: exercise exr:mahl-sol {level=3}
Let $G = \mathbb{R}^2 \rtimes \mathbb{R}$ with the product $(v, s)(w, t) = (v + g_sw, s + t)$, where $g_s = \operatorname{diag}(e^s, e^{-s})$. Let $S = \begin{pmatrix} 2 & 1 \\ 1 & 1 \end{pmatrix}$. Choose $P$ and $T > 0$ with $PSP^{-1} = g_T$, and show that $\Gamma = \{ (Pm, kT) : m \in \mathbb{Z}^2, k \in \mathbb{Z} \}$ is a cocompact lattice in $G$. Compare with @ex:mahl-axb-none.
:::

::: exercise exr:mahl-cusp-measure {level=3}
Let $n \ge 2$. Show that there are numbers $0 < c < C$ with $cr^n \le \lambda_1(\ell < r) \le Cr^n$ for $0 < r \le 1$. Conclude that $X_n$ is not compact. (Show first that $a_1^n = \prod_i t_i^{n - i}$. For the lower bound use the part of $\mathfrak{S}$ with $\frac12 \le t_i \le 1$ for $i \ge 2$.)
:::

::: exercise exr:mahl-free {level=3}
Let $U = \begin{pmatrix} 1 & 2 \\ 0 & 1 \end{pmatrix}$ and $L = \begin{pmatrix} 1 & 0 \\ 2 & 1 \end{pmatrix}$, and let $F$ be the group that they generate.

1. Show that $F$ is a free group with the free generators $U$ and $L$. (Look at the sets $|x| > |y|$ and $|x| < |y|$ in the plane.)
2. Show that $F$ is the set of the matrices in $SL(2, \mathbb{Z})$ with even entries off the diagonal and with diagonal entries that have the remainder $1$ on division by $4$.
3. Conclude that $F$ is a lattice in $SL(2, \mathbb{R})$.
:::

::: exercise exr:mahl-density {level=4 source=siegel1945b}
Let $n \ge 2$. Use @thm:mahl-siegel-formula and Mahler's criterion to show that some lattice in $\mathbb{R}^n$ has a packing of equal balls around its points with a density of at least $2\zeta(n)/2^n$. Compare for $n = 2$ with the hexagonal lattice.
:::

::: exercise exr:mahl-matrix {level=4 source=dani1985}
Let $A$ be a real $m \times n$ matrix. It is called badly approximable if there is $c > 0$ with $|Aq + p|^m|q|^n \ge c$ for all $q \in \mathbb{Z}^n \setminus \{0\}$ and $p \in \mathbb{Z}^m$. Let
$$ \Lambda_A = \begin{pmatrix} I & A \\ 0 & I \end{pmatrix}\mathbb{Z}^{m + n} , \qquad g_t = \begin{pmatrix} e^{t/m}I & 0 \\ 0 & e^{-t/n}I \end{pmatrix} . $$ {#eq:mahl-matrix-flow}
Show that $\{ g_t\Lambda_A : t \ge 0 \}$ has a compact closure in $X_{m + n}$ if and only if $A$ is badly approximable.
:::

::: exercise exr:mahl-law {level=2 compute=true}
Draw $100000$ random lattices with @alg:mahl-sample. Compare the share with $\ell < r$ with the exact probability for $r = 0.5$, $1$, $1.02$ and $1.05$.
:::

::: exercise exr:mahl-lean {level=1 lean=true}
Prove in Lean that integers with $x^2 + y^2 = 3z^2$ are all $0$.
:::

::: lean exr:mahl-lean
:::
