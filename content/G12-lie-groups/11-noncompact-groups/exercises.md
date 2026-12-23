---
title: Exercises
---

::: exercise exr:ncss-shear {level=1}
Find the factorizations $kan$, $kp$ and $k_1Dk_2$ of $\begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$.
:::

::: exercise exr:ncss-sopq {level=1}
Let $p, q \ge 1$, $p + q \ge 3$ and $S = \operatorname{diag}(1, \dots, 1, -1, \dots, -1)$ with $p$ signs $+$. Show that $\theta X = SXS$ is a Cartan involution of $\mathfrak{so}(p, q)$. Find $\mathfrak{k}$, $\mathfrak{p}$ and their dimensions.
:::

::: exercise exr:ncss-ranks {level=1}
Find a maximal abelian subspace of $\mathfrak{p}$ and the real rank for $SL(n, \mathbb{C})$, $SO(1, n)_0$ and $SU(p, q)$, without the table of Section 11.8.
:::

::: exercise exr:ncss-permutation {level=1}
Find the $w$ with $g \in BwB$ for $g = \begin{pmatrix} 1 & 0 & 1 \\ 2 & 2 & 1 \\ 1 & 1 & 1 \end{pmatrix}$, from the ranks of the corners and also by column operations. What is the dimension of its cell?
:::

::: exercise exr:ncss-so12 {level=2}
Let $G = SO(1, 2)_0$ with the coordinates $x_0, x_1, x_2$ and $v = e_0 + e_1$. Let $a_s$ be the boost with $a_sv = e^sv$ and $a_se_2 = e_2$, and let
$$ n_x = \begin{pmatrix} 1 + \frac{x^2}{2} & -\frac{x^2}{2} & x \\ \frac{x^2}{2} & 1 - \frac{x^2}{2} & x \\ x & -x & 1 \end{pmatrix} . $$

1. Show that the $n_x$ form a subgroup of $G$, that $n_xv = v$ and that $a_sn_xa_s^{-1} = n_{e^sx}$. Why is $G = KAN$ with these groups?
2. For $g = ka_sn_x$ show that $e^s$ is the first coordinate of $gv$. Find the factors of the boost by $u$ in the plane of $e_0$ and $e_2$.
:::

::: exercise exr:ncss-half-plane {level=2}
Let $G = SL(2, \mathbb{R})$ act on the half-plane and on $\mathbb{R} \cup \{\infty\}$ by $\tau \mapsto \frac{a\tau + b}{c\tau + d}$.

1. Show that $B$ is the stabilizer of $\infty$, and that $K$ acts transitively on $\mathbb{R} \cup \{\infty\}$. So $G/B$ is a circle.
2. Show that for each $\tau$ in the half-plane exactly one element of $AN$ takes $i$ to $\tau$. Find it for $\tau = 3 + 4i$.
:::

::: exercise exr:ncss-roots-su21 {level=2}
Let $H = E_{13} + E_{31} \in \mathfrak{su}(2, 1)$. Find the eigenspaces of $\operatorname{ad} H$, and check the claims of @ex:ncss-su21.
:::

::: exercise exr:ncss-order-three {level=2}
The matrix $c = \begin{pmatrix} 0 & -1 \\ 1 & -1 \end{pmatrix}$ generates a group $C$ of order $3$ in $SL(2, \mathbb{R})$. Compute $S = \frac13\sum_{b \in C} bb^T$, and find the minimum of $p \mapsto \operatorname{tr}(Sp^{-1})$ on the positive matrices of determinant $1$. Use it to conjugate $C$ into $SO(2)$.
:::

::: exercise exr:ncss-finite-field {level=2}
Let $\mathbb{F}$ be a field with $q$ elements. Show that $|BwB| = q^{\ell(w)}|B|$ in $SL(n, \mathbb{F})$. Count the flags of $\mathbb{F}^n$ in two ways, and prove that
$$ \sum_w q^{\ell(w)} = \prod_{i = 1}^n \frac{q^i - 1}{q - 1} . $$ {#eq:ncss-flag-count}
:::

::: exercise exr:ncss-ball-growth {level=2}
Show that $\mu_G(B_r)/(\pi e^{2r}) \to 1$ for the balls of @ex:ncss-ball. Then use $|g| = (\sum g_{ij}^2)^{1/2}$ in place of $\lVert g \rVert$ and compute the volume of $\{g : \log|g| \le r\}$ exactly.
:::

::: exercise exr:ncss-big-cell {level=2}
Let $w_0$ be the permutation $j \mapsto n + 1 - j$. Show that $g \in SL(n, \mathbb{R})$ lies in $Bw_0B$ exactly if for each $j < n$ the determinant of its lower left $j \times j$ corner is not $0$.
:::

::: exercise exr:ncss-p-generates {level=3}
Let $\mathfrak{g}$ be simple and not compact. Show that $[\mathfrak{p}, \mathfrak{p}] = \mathfrak{k}$. So $\mathfrak{p}$ generates $\mathfrak{g}$. What happens for $\mathfrak{su}(2) \oplus \mathfrak{sl}(2, \mathbb{R})$?
:::

::: exercise exr:ncss-overgroups {level=3}
Let $G = SL(3, \mathbb{R})$. Show that a closed subgroup $Q$ of $G$ that contains $B = MAN$ is one of the four groups $P_I$.
:::

::: exercise exr:ncss-normalizer {level=3}
Show that $K$ is its own normalizer in $G$.
:::

::: exercise exr:ncss-kostant {level=4 source=kostant1973}
Let $a = \exp H$ with $H = \operatorname{diag}(t_1, \dots, t_n)$ and $t_1 \ge \dots \ge t_n$ in $SL(n, \mathbb{R})$. For $k \in K$ let $y(k) \in \mathfrak{a}$ be the logarithm of the $A$-part of $ak$.

1. For $n = 2$ show that the $y(k)$ fill exactly the segment between $\operatorname{diag}(t_1, t_2)$ and $\operatorname{diag}(t_2, t_1)$.
2. For each $n$ show that $y(k)$ lies in the convex hull of the points $wH$ with $w \in W$.

Kostant proves that the $y(k)$ fill the whole convex hull, and this for each semisimple $G$.
:::

::: exercise exr:ncss-self-adjoint {level=4 source=mostow1955}
Let $G \subseteq GL(n, \mathbb{R})$ be a connected Lie subgroup with a semisimple Lie algebra $\mathfrak{g} \ne 0$. Show that there is an $h \in GL(n, \mathbb{R})$ such that $hGh^{-1}$ contains $g^T$ with each $g$. (Look at $\mathfrak{k} \oplus i\mathfrak{p}$. You may use from Chapter 10 that a connected Lie group is compact if its Lie algebra is compact with center $0$.) Mostow proves this for all algebraic groups of real matrices that are completely reducible.
:::

::: exercise exr:ncss-hexagon {level=2 compute=true}
For $a = \exp\operatorname{diag}(1, \frac14, -\frac54)$ in $SL(3, \mathbb{R})$ compute the $A$-parts of $ak$ for $2000$ random rotations $k$. Draw their logarithms in the plane $y_1 + y_2 + y_3 = 0$, and compare with @exr:ncss-kostant.
:::

::: exercise exr:ncss-lean {level=2 lean=true}
Let $F$ be a field and $g \in SL(2, F)$. Prove in Lean that $g$ is upper triangular, or $g = bwb'$ with $w = \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$ and upper triangular $b, b'$ of determinant $1$.
:::
