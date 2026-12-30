---
title: Solutions
---

## Check yourself

::: answer chk:rirt-opening
$r_1(1, 0) = (1, 2)$, $r_0(1, 2) = (3, 2)$ and $r_1(3, 2) = (3, 4)$. So $r_1r_0r_1(\alpha_0) = (3, 4) = \alpha_1 + 3\delta$, which lies on the line $y - x = 1$.
:::

::: answer chk:rirt-weyl
Here $\langle \alpha_0, \alpha_1^\vee \rangle = a_{10} = -1$ and $\langle \alpha_1, \alpha_0^\vee \rangle = a_{01} = -4$. So $r_1(\alpha_0) = \alpha_0 + \alpha_1$, and $\langle \alpha_0 + \alpha_1, \alpha_0^\vee \rangle = 2 - 4 = -2$ gives $r_0r_1(\alpha_0) = 3\alpha_0 + \alpha_1$. This is the fourth element $\alpha_1 + 3\alpha_0$ of the string, on which $\alpha_0^\vee$ acts by $2$.
:::

::: answer chk:rirt-coxeter

1. For $(2, -3; -3, 2)$, $p = a_{12}a_{21} = 9 \ge 4$, so $m_{12} = \infty$. For $(2, -1; -3, 2)$, $p = 3$, so $m_{12} = 6$.
2. $r_1r_2(\alpha_1) = r_1(\alpha_1 + \alpha_2) = \alpha_2$, $r_1r_2(\alpha_2) = r_1(-\alpha_2) = -\alpha_1 - \alpha_2$ and $r_1r_2(\alpha_1 + \alpha_2) = r_1(\alpha_1) = -\alpha_1$. So $N(r_1r_2) = \{\alpha_2, \alpha_1 + \alpha_2\}$, with $2 = \ell(r_1r_2)$ elements.
:::

::: answer chk:rirt-tits
Take $h_0 = (1, 1)$, which lies in $C$, and $w = r_0$. Then $r_0(1, 1) = (-1, 1 + 2) = (-1, 3)$.
:::

::: answer chk:rirt-real
By the matrix, $r_1(\alpha_0^\vee) = \alpha_0^\vee - \langle \alpha_1, \alpha_0^\vee \rangle\alpha_1^\vee = \alpha_0^\vee + 4\alpha_1^\vee$, and this is the coroot of $r_1(\alpha_0)$. With part 5 of @prop:rirt-real: $(\alpha_0 \mid \alpha_1) = -2$, so $(\alpha \mid \alpha) = 1 - 4 + 4 = 1$. Also $\nu^{-1}(\alpha_0) = \frac12\alpha_0^\vee$ and $\nu^{-1}(\alpha_1) = 2\alpha_1^\vee$, so $\alpha^\vee = 2\nu^{-1}(\alpha) = \alpha_0^\vee + 4\alpha_1^\vee$.
:::

::: answer chk:rirt-imaginary
Here $\langle (x, y), \alpha_1^\vee \rangle = 2x - 3y$ and $\langle (x, y), \alpha_2^\vee \rangle = 2y - 3x$. For $(3, 2)$ these are $0$ and $-5$, so $(3, 2) \in \mathcal{K}$. For $(4, 1)$ the first is $5$, and $r_1(4, 1) = (-1, 1)$, which is not in $Q_+$ or $-Q_+$. So $(4, 1)$ is not a root. For $(5, 3)$ the first is $1$, and $r_1(5, 3) = (4, 3)$, with the values $-1$ and $-6$. So $(4, 3) \in \mathcal{K}$, and $(5, 3)$ is an imaginary root.
:::

::: answer chk:rirt-affine-real

1. $\langle \alpha_1, \alpha_0^\vee \rangle = -1$, so $r_0(\alpha_1 + 2\delta) = \alpha_1 + \alpha_0 + 2\delta = \alpha_1 + (\delta - \alpha_1 - \alpha_2) + 2\delta = -\alpha_2 + 3\delta$.
2. For $(5, 2)$, $x - 2y = 1$, so it is a real root of squared length $1$. For $(6, 2)$, $x - 2y = 2$ but $4 \nmid 6$, and it is not a multiple of $\delta = (2, 1)$, so it is not a root. For $(8, 3)$, $x - 2y = 2$ and $4 \mid 8$, so it is a real root of squared length $4$.
:::

::: answer chk:rirt-affine-weyl

1. $\langle \alpha_1, K \rangle = 0$ and $(\alpha_1 \mid \alpha_1) = 2$, so $t_{\alpha_1}(\alpha_1) = \alpha_1 - 2\delta$. Since $\langle \delta, K \rangle = 0$ and $(\delta \mid \alpha_1) = 0$, $t_{\alpha_1}(\delta) = \delta$.
2. On $A_0$, $0 < (x \mid \theta) < 1$. Since $(\theta \mid \theta) = 2$, on $A_0 + 2\theta$ we have $4 < (x \mid \theta) < 5$. So the walls $H_{\theta, k}$ with $k = 1, 2, 3, 4$ lie between them: four walls.
:::

::: answer chk:rirt-hyperbolic

1. $r_2(21, 8) = (21, 63 - 8) = (21, 55)$ and $r_1(8, 21) = (55, 21)$.
2. $q(9, 4) = 81 - 108 + 16 = -11 < 0$, so $(9, 4)$ is an imaginary root. Indeed $r_1(9, 4) = (3, 4)$, and $\langle (3, 4), \alpha_1^\vee \rangle = -6$, $\langle (3, 4), \alpha_2^\vee \rangle = -1$, so $(3, 4) \in \mathcal{K}$.
:::

## Exercises

::: solution exr:rirt-a11-orbit
$r_1(1, 0) = (1, 2)$ and $r_0(1, 2) = (3, 2) = -\alpha_1 + 3\delta$. By @sec:rirt-opening, $r_0r_1$ sends $-\alpha_1 + n\delta$ to $-\alpha_1 + (n + 2)\delta$, and its inverse $r_1r_0$ sends it to $-\alpha_1 + (n - 2)\delta$. Since $\alpha_0 = -\alpha_1 + \delta$, we get $(r_0r_1)^m(\alpha_0) = -\alpha_1 + (2m + 1)\delta$ for all $m \in \mathbb{Z}$.
:::

::: solution exr:rirt-order-six
$r_1(x, y) = (y - x, y)$ and $r_2(x, y) = (x, 3x - y)$, so $r_1r_2(x, y) = (2x - y, 3x - y)$. The matrix $\begin{pmatrix} 2 & -1 \\ 3 & -1 \end{pmatrix}$ has the trace $1$ and the determinant $1$, so its eigenvalues are the roots of $t^2 - t + 1$. These are primitive sixth roots of unity, so the matrix has order $6$. As a check, $(r_1r_2)^3 = -1$.
:::

::: solution exr:rirt-fixed
$r_i\lambda = \lambda$ exactly when $\langle \lambda, \alpha_i^\vee \rangle\alpha_i = 0$. The $r_i$ generate $W$, so $W$ fixes $\lambda$ exactly when all $\langle \lambda, \alpha_i^\vee \rangle = 0$. For an indecomposable affine matrix, $\dim \mathfrak{h}^* = n + 1$ and the $\alpha_i^\vee$ are independent, so these $\lambda$ form a line. It contains $\delta = \sum_j a_j\alpha_j$, since $\langle \delta, \alpha_i^\vee \rangle = \sum_j a_{ij}a_j = 0$: the marks span the kernel of $A$ (@thm:gcmx-form).
:::

::: solution exr:rirt-connected-sum
Order $J$ as $j_1, \dots, j_m$ so that each $j_k$ with $k \ge 2$ is joined to some earlier $j_s$; a connected graph has such an order. Let $\beta_k = \alpha_{j_1} + \dots + \alpha_{j_k}$. By induction $\beta_k$ is a root. For $j = j_{k+1}$, $\beta_k - \alpha_j$ has a coefficient $-1$ and a positive coefficient, so it is not a root, and $p = 0$ in @prop:rirt-string. So $q = -\langle \beta_k, \alpha_j^\vee \rangle = -\sum_{s \le k} a_{j j_s} \ge 1$, since all terms are $\ge 0$ and one is positive. So $\beta_{k+1} = \beta_k + \alpha_j$ is a root.
:::

::: solution exr:rirt-simple-string
Take $\beta = \alpha_j$ in @prop:rirt-string. The element $\alpha_j - \alpha_i$ is not in $Q_+$ or $-Q_+$, so $p = 0$, and $q = p - \langle \alpha_j, \alpha_i^\vee \rangle = -a_{ij}$. The string $\alpha_j, \dots, \alpha_j - a_{ij}\alpha_i$ has $1 - a_{ij}$ elements.
:::

::: solution exr:rirt-translation-form
Let $k = \langle \lambda, K \rangle = (\lambda \mid \delta)$, $k' = \langle \mu, K \rangle$, $c = (\lambda \mid \beta) + \frac12(\beta \mid \beta)k$ and $c' = (\mu \mid \beta) + \frac12(\beta \mid \beta)k'$. Since $(\beta \mid \delta) = (\delta \mid \delta) = 0$,
$$ (t_\beta\lambda \mid t_\beta\mu) = (\lambda \mid \mu) + k'(\lambda \mid \beta) + k(\beta \mid \mu) + kk'(\beta \mid \beta) - kc' - k'c = (\lambda \mid \mu) . $$
Also $t_\beta\Lambda_0 = \Lambda_0 + \beta - \frac12(\beta \mid \beta)\delta$, which is $\Lambda_0$ only for $\beta = 0$.
:::

::: solution exr:rirt-translation-length
Here $\theta = \alpha_1$ and $(\alpha_1 \mid \alpha_1) = 2$. Write $x = s\alpha_1$ in $V$. The walls are $2s = k$ with $k \in \mathbb{Z}$, and $A_0$ is $0 < 2s < 1$. By Section 4.8, $t_{m\alpha_1}$ acts by $s \mapsto s + m$, so $t_{m\alpha_1}(A_0)$ is $2m < 2s < 2m + 1$. For $m > 0$ the walls $2s = 1, \dots, 2m$ lie between, and for $m < 0$ the walls $2s = 2m + 1, \dots, 0$. In both cases there are $2|m|$, so $\ell(t_{m\alpha_1}) = 2|m|$ by @prop:rirt-alcoves. This agrees with $t_{\alpha_1} = r_0r_1$ of @ex:rirt-dihedral.
:::

::: solution exr:rirt-parabolic
For $j, k \in J$, $r_j(\alpha_k) = \alpha_k - a_{jk}\alpha_j$, which involves only $A_J$. So restriction gives a homomorphism $\rho$ from $W_J$ to $\mathrm{GL}(Q_J)$, and its image is generated by the simple reflections of $A_J$ on $Q_J$. By part 4 of @prop:rirt-length for $A_J$, the Weyl group of $A_J$ acts faithfully on $Q_J$, so the image is this Weyl group. Let $\rho(w) = 1$. For $i \notin J$, $w\alpha_i \in \alpha_i + Q_J$, since each $r_j$ adds a multiple of $\alpha_j$. It is a root with the coefficient $1$ at $\alpha_i$, so it is positive. Also $w\alpha_j = \alpha_j$ for $j \in J$. By part 4 of @prop:rirt-length, $w = 1$. If $A_J$ is not of finite type, its Weyl group is infinite by @cor:rirt-finite-weyl, so $W_J$ and $W$ are infinite.
:::

::: solution exr:rirt-tits-a11
Modulo $\mathbb{R}K$ the coordinates are $(x_0, x_1)$, and $\langle \delta, h \rangle = x_0 + x_1$. The cone over $[k, k + 1]$ is $\{0\}$ together with the points with $x_0 + x_1 > 0$ and $k \le x_1/(x_0 + x_1) \le k + 1$. Every real number lies in some $[k, k + 1]$, so the union of these cones is $\{0\} \cup \{x_0 + x_1 > 0\}$. The preimage of $0$ in $\mathfrak{h}_{\mathbb{R}}$ is $\mathbb{R}K$. By Section 4.4 these cones are the images of $C$, so their union is $X$. This agrees with @cor:rirt-affine-tits.
:::

::: solution exr:rirt-stabilizer
First proof. By @thm:rirt-affine-weyl, each $w \in W$ is $t_\beta\dot w$ with $\beta \in M$ and $\dot w \in \dot W$. Each $\dot w$ fixes $\Lambda_0$, so $w\Lambda_0 = t_\beta\Lambda_0 = \Lambda_0 + \beta - \frac12(\beta \mid \beta)\delta$. This is $\Lambda_0$ exactly when $\beta = 0$, that is, when $w \in \dot W$.

Second proof. $\langle \alpha_i, d \rangle = \delta_{i0} \ge 0$, so $d \in C$. By part 2 of @prop:rirt-tits, its stabilizer is generated by the $r_i$ with $\langle \alpha_i, d \rangle = 0$, which are $r_1, \dots, r_\ell$. So it is $\dot W$. By @prop:ivbf-normalized, $\nu(d) = a_0\Lambda_0 = \Lambda_0$, and $\nu(wh) = w\nu(h)$ by @prop:rirt-real. Since $\nu$ is a bijection, $\Lambda_0$ and $d$ have the same stabilizer.
:::

::: solution exr:rirt-a22-height
The formula gives, with $x + y \le 10$: $x - 2y = 1$: $(1, 0)$, $(3, 1)$, $(5, 2)$, $(7, 3)$; $x - 2y = -1$: $(1, 1)$, $(3, 2)$, $(5, 3)$; $x - 2y = 2$ and $4 \mid x$: $(4, 1)$; $x - 2y = -2$ and $4 \mid x$: $(0, 1)$, $(4, 3)$. These are ten roots. The first seven have squared length $1$, and $(4, 1)$, $(0, 1)$, $(4, 3)$ have squared length $4$.

By reflections, with $r_0(x, y) = (4y - x, y)$ and $r_1(x, y) = (x, x - y)$:
$$ (1, 0) \xrightarrow{r_1} (1, 1) \xrightarrow{r_0} (3, 1) \xrightarrow{r_1} (3, 2) \xrightarrow{r_0} (5, 2) \xrightarrow{r_1} (5, 3) \xrightarrow{r_0} (7, 3) , $$
and $(0, 1) \xrightarrow{r_0} (4, 1) \xrightarrow{r_1} (4, 3)$. The next steps $(7, 4)$ and $(8, 3)$ have height $11$. Each other reflection lowers the height or gives a negative root. The two lists agree.
:::

::: solution exr:rirt-hyperbolic-compute
Real roots: $(1, 0)$, $(0, 1)$, $(3, 1)$, $(1, 3)$, $(8, 3)$, $(3, 8)$, six in all. The set $\mathcal{K}$ has $18$ points of height at most $12$: $(1, 1)$, $(2, 2)$, $(2, 3)$, $(3, 2)$, $(3, 3)$, $(3, 4)$, $(4, 3)$, $(4, 4)$, $(4, 5)$, $(5, 4)$, $(4, 6)$, $(6, 4)$, $(5, 5)$, $(5, 6)$, $(6, 5)$, $(5, 7)$, $(7, 5)$, $(6, 6)$. Reflections that raise the height add $16$ more: $(1, 2)$, $(2, 1)$, $(2, 4)$, $(4, 2)$, $(2, 5)$, $(5, 2)$, $(3, 5)$, $(5, 3)$, $(3, 6)$, $(6, 3)$, $(3, 7)$, $(7, 3)$, $(4, 7)$, $(7, 4)$, $(4, 8)$, $(8, 4)$. It is enough to raise the height, since the descent of Section 4.9 brings each root down to $\mathcal{K}$ through lower heights. So there are $34$ positive imaginary roots of height at most $12$, and a direct count of the points with $q < 0$ also gives $34$, the same points.
:::

::: solution exr:rirt-multiples
By @thm:rirt-imaginary, $\alpha = \pm w\gamma$ with $w \in W$ and $\gamma \in \mathcal{K}$, since $-\Delta^{\mathrm{im}}_+ = \Delta^{\mathrm{im}}_-$. For $n \ge 1$, $n\gamma$ has the same connected support as $\gamma$ and $\langle n\gamma, \alpha_i^\vee \rangle = n\langle \gamma, \alpha_i^\vee \rangle \le 0$, so $n\gamma \in \mathcal{K}$. So $n\alpha = \pm w(n\gamma)$ is an imaginary root, and so is $-n\alpha$.
:::

::: solution exr:rirt-hyperbolic-general
Write $(\alpha_i \mid \alpha_j) = b_{ij}$ with $A = DB$. For a proper subset $T$ of the indices, each indecomposable block of $A_T = D_TB_T$ is of finite or affine type, so $B_T$ is positive semidefinite by @thm:gcmx-form. A block of finite type has no null vector, and a block of affine type has only the multiples of its $\delta$.

*Step 1. Two affine blocks.* There are no two disjoint sets $T_1$, $T_2$ with affine blocks and no edge between them. Otherwise $T_1 \cup T_2$ is not all indices, since $A$ is indecomposable, so some $k \notin T_1$ is joined to $T_1$, and $k \notin T_2$. Then $T_1 \cup \{k\}$ is a proper indecomposable set that contains the affine $T_1$. By @cor:gcmx-contains and @prop:gcmx-affine-submatrix it is indefinite, against the definition of hyperbolic.

*Step 2. $(\alpha \mid \alpha) \le 0$ and $\alpha \neq 0$ give $\alpha \in Q_+$ or $\alpha \in -Q_+$.* Suppose not, and write $\alpha = \alpha_+ - \alpha_-$ with $\alpha_\pm \in Q_+$ with disjoint supports, both nonzero. The supports are proper, so $(\alpha_\pm \mid \alpha_\pm) \ge 0$, and $(\alpha_+ \mid \alpha_-) \le 0$. So $0 \ge (\alpha \mid \alpha) \ge (\alpha_+ \mid \alpha_+) + (\alpha_- \mid \alpha_-) \ge 0$. Then $(\alpha_+ \mid \alpha_-) = 0$, so there are no edges between the two supports, and each block of each support is affine. This contradicts Step 1.

*Step 3.* Let $\alpha \in Q_+$, $\alpha \neq 0$, $(\alpha \mid \alpha) \le 0$. The set $W\alpha \cup -W\alpha$ consists of such elements, so by Step 2 it meets $Q_+$. Take $\beta$ of smallest height in it and in $Q_+$. If $\langle \beta, \alpha_i^\vee \rangle > 0$, then $r_i\beta$ lies in the same set and has a smaller height. By Step 2 and the choice of $\beta$, $r_i\beta \in -Q_+$, so $\beta$ is a multiple of $\alpha_i$, but $(m\alpha_i \mid m\alpha_i) > 0$. So $\langle \beta, \alpha_i^\vee \rangle \le 0$ for all $i$. Suppose that the support of $\beta$ had several blocks. Then $(\beta \mid \beta)$ would be the sum of their squared lengths, each $\ge 0$, so all would be $0$ and all blocks affine, against Step 1. So $\beta \in \mathcal{K}$, and $\alpha$ is an imaginary root by @thm:rirt-imaginary. With @cor:rirt-imaginary-length this proves the claim; for $\alpha \in -Q_+$ use $-\alpha$.
:::

::: solution exr:rirt-a2-count
Here $\dot\Delta_+ = \{\alpha_1, \alpha_2, \theta\}$ with $\theta = \alpha_1 + \alpha_2$. For $x$ in an alcove $U$ let $a$, $b$, $c$ be the integer parts of $(x \mid \alpha_1)$, $(x \mid \alpha_2)$, $(x \mid \theta)$; they do not depend on $x \in U$. Since $(x \mid \theta) = (x \mid \alpha_1) + (x \mid \alpha_2)$, $c = a + b + e$ with $e \in \{0, 1\}$. Conversely, for given $a$, $b$ the open parallelogram $a < (x \mid \alpha_1) < a + 1$, $b < (x \mid \alpha_2) < b + 1$ meets only the wall $H_{\theta, a + b + 1}$, which cuts it into two alcoves. So the alcoves correspond to the triples $(a, b, a + b + e)$. The walls $H_{\beta, k}$ between $A_0$ and $U$ number $|a| + |b| + |c|$. By @prop:rirt-alcoves, we must count the triples with $|a| + |b| + |c| = m$.

Put $c' = -c$, so $a + b + c' = -e$. Let $P$ be the sum of the positive entries of $(a, b, c')$ and $N$ the sum of the absolute values of the negative ones. Then $P + N = m$ and $P - N = -e$, so $m \equiv e \pmod 2$. For $m = 2j$, $e = 0$ and $P = N = j \ge 1$. One positive entry: it is $j$, and the other two are $\le 0$ with the sum $-j$, which gives $3(j + 1)$ triples. Two positive entries with the sum $j$ and one entry $-j$: $3(j - 1)$ triples. The total is $6j = 3m$. For $m = 2j + 1$, $e = 1$, $P = j$ and $N = j + 1$. For $j = 0$ there are $3$ triples. For $j \ge 1$ the same count gives $3(j + 2) + 3(j - 1) = 6j + 3 = 3m$. This agrees with `TestA2Lengths`.
:::

::: solution exr:rirt-lean-dihedral
With $M_{01} = 0$ the lemma says $(s_0s_1)^0 = 1$, which holds in every group. For the inverse, $(s_0s_1)(s_1s_0) = s_0(s_1s_1)s_0 = s_0s_0 = 1$ by `simple_mul_simple_self` and associativity, so $s_1s_0$ is the inverse of $s_0s_1$. A `CoxeterSystem M W` is an isomorphism `W ≃* M.Group`, where `M.Group` is the group with generators $s_i$ and the relations $(s_is_{i'})^{M_{ii'}} = 1$. By @thm:rirt-coxeter, the Weyl group of $A_1^{(1)}$ has the generators $r_0$, $r_1$ and the relations $r_0^2 = r_1^2 = 1$ only, since $m_{01} = \infty$. These are the relations of `M.Group` for $M_{00} = M_{11} = 1$ and $M_{01} = 0$, so $r_i \mapsto s_i$ gives the isomorphism.
:::
