---
title: Real forms and unitary representations
---

A complex simple Lie algebra $\mathfrak{l}$ can have several real forms, that is, real algebras $\mathfrak{g}$ with $\mathfrak{g}_{\mathbb{C}} \cong \mathfrak{l}$. One of them is compact. We list the others for the classical algebras. The complex algebras are real algebras too, and they join the list.

Let $\mathbb{F}$ be $\mathbb{R}$, $\mathbb{C}$ or $\mathbb{H}$, with $d = \dim_{\mathbb{R}}\mathbb{F}$. Matrices over $\mathbb{F}$ act on columns from the left, and scalars act from the right. We use these real Lie algebras.

- $\mathfrak{sl}(n, \mathbb{F})$: the $n \times n$ matrices $X$ with $\operatorname{Re}\operatorname{tr} X = 0$, and with $\operatorname{tr} X = 0$ for $\mathbb{F} = \mathbb{C}$.
- $\mathfrak{so}(p, q)$, $\mathfrak{su}(p, q)$, $\mathfrak{sp}(p, q)$: the $X$ over $\mathbb{R}$, $\mathbb{C}$, $\mathbb{H}$ with $X^*S + SX = 0$ for $S = \operatorname{diag}(1, \dots, 1, -1, \dots, -1)$, with $p$ signs $+$ and $q$ signs $-$. For $\mathbb{F} = \mathbb{C}$ also $\operatorname{tr} X = 0$.
- $\mathfrak{sp}(2n, \mathbb{R})$: the $X$ with $X^TS + SX = 0$ for $S = \begin{pmatrix} 0 & 1 \\ -1 & 0 \end{pmatrix}$ in blocks of size $n$.
- $\mathfrak{so}^*(2n)$: the $n \times n$ matrices $X$ over $\mathbb{H}$ with $X^*S + SX = 0$ for $S = j \cdot 1$.

::: proposition prop:ncss-real-forms (Restricted roots of the classical groups) {lean="none: the proof is long and is left to a later pass"}
Each algebra in the table is semisimple, and $\theta X = -X^*$ is a Cartan involution. The table shows $K$ for the connected group of matrices, the real rank, and the restricted roots. Here $i < j$, all signs occur, and the multiplicity stands after the colon. A root with multiplicity $0$ is absent.

| $\mathfrak{g}$ | $K$ | rank | restricted roots |
| --- | --- | --- | --- |
| $\mathfrak{sl}(n, \mathbb{F})$, $n \ge 2$ | $SO(n)$, $SU(n)$, $Sp(n)$ | $n - 1$ | $\pm(t_i - t_j) : d$ |
| $\mathfrak{so}(p, q)$, $1 \le p \le q$, $p + q \ge 3$ | $SO(p) \times SO(q)$ | $p$ | $\pm t_i \pm t_j : 1$, $\pm t_i : q - p$ |
| $\mathfrak{su}(p, q)$, $1 \le p \le q$ | $S(U(p) \times U(q))$ | $p$ | $\pm t_i \pm t_j : 2$, $\pm t_i : 2(q - p)$, $\pm2t_i : 1$ |
| $\mathfrak{sp}(p, q)$, $1 \le p \le q$ | $Sp(p) \times Sp(q)$ | $p$ | $\pm t_i \pm t_j : 4$, $\pm t_i : 4(q - p)$, $\pm2t_i : 3$ |
| $\mathfrak{sp}(2n, \mathbb{R})$, $n \ge 1$ | $U(n)$ | $n$ | $\pm t_i \pm t_j : 1$, $\pm2t_i : 1$ |
| $\mathfrak{so}^*(2n)$, $n \ge 2$ | $U(n)$ | $r = \lfloor n/2 \rfloor$ | $\pm t_i \pm t_j : 4$, $\pm t_i : 4(n - 2r)$, $\pm2t_i : 1$ |

If $\mathfrak{g}$ is a complex semisimple algebra with the compact real form $\mathfrak{u}$, and $\mathfrak{t}$ is maximal abelian in $\mathfrak{u}$, then $\mathfrak{k} = \mathfrak{u}$, $\mathfrak{p} = i\mathfrak{u}$ and $\mathfrak{a} = i\mathfrak{t}$. The restricted roots are the roots of $\mathfrak{g}$ for $\mathfrak{t}_{\mathbb{C}}$, all with multiplicity $2$.
:::

*Plan:* one proof is enough for the algebras of a form $\langle v, w \rangle = v^*Sw$. An element $X$ is the same as a form $\langle v, Xw \rangle$ with a symmetry.

::: proof
*Semisimple.* All algebras contain $X^*$ with $X$. Up to isomorphism, the complexifications are $\mathfrak{sl}_n$, $\mathfrak{sl}_n \oplus \mathfrak{sl}_n$, $\mathfrak{sl}_{2n}$ in the first row, and then $\mathfrak{so}_{p + q}$, $\mathfrak{sl}_{p + q}$, $\mathfrak{sp}_{2(p + q)}$, $\mathfrak{sp}_{2n}$ and $\mathfrak{so}_{2n}$. For $\mathbb{H}$ use @prop:gliea-quaternionic: $M(n, \mathbb{H})$ is the real form of $M(2n, \mathbb{C})$ that commutes with an antilinear map. The $j$-part of $v^*Sw$ is a complex bilinear form on $\mathbb{C}^{2n}$. It is alternating for $S = \operatorname{diag}(\pm1)$ and symmetric for $S = j \cdot 1$, and $\mathfrak{g}$ consists of the quaternionic matrices that keep it. These complex algebras are semisimple (@ex:kill-semisimple). So the center of $\mathfrak{g}$ is $0$, and @prop:ncss-star applies.

*The first row.* The proof is that of @ex:ncss-roots-sln, with $\mathfrak{g}_\alpha = \mathbb{F}E_{ij}$. A Hermitian matrix that commutes with a diagonal matrix with different real entries is diagonal, and its entries are real.

*Isotropic vectors.* In the other rows $S^* = \varepsilon S$ and $S^*S = 1$, with $\varepsilon = -1$ in the last two rows and $\varepsilon = 1$ in the others. We find vectors $v_i^+$, $v_i^-$ for $1 \le i \le r$ and a rest $V_0$ with $\langle v_i^+, v_i^+ \rangle = \langle v_i^-, v_i^- \rangle = 0$ and $\langle v_i^+, v_i^- \rangle \ne 0$. All these lines are to be orthogonal for $v^*w$, and different pairs and $V_0$ for the form too. For $S = \operatorname{diag}(\pm1)$ take $v_i^\pm = e_i \pm e_{p + i}$. For $\mathfrak{sp}(2n, \mathbb{R})$ take $e_i$ and $e_{n + i}$. For $\mathfrak{so}^*(2n)$ take $v_l^\pm = e_{2l - 1} \pm e_{2l}i$ for $1 \le l \le r$ with the quaternion $i$, where $(e_1 + e_2i)^*S(e_1 + e_2i) = j - iji = 0$. The rest $V_0$ has the dimension $q - p$, $0$ and $n - 2r \le 1$. Let $Hv_i^\pm = \pm t_iv_i^\pm$ and $HV_0 = 0$. These $H$ are Hermitian, lie in $\mathfrak{g}$ and form an abelian space $\mathfrak{a} \subseteq \mathfrak{p}$ of dimension $r$.

*It is maximal.* Let $X \in \mathfrak{p}$ commute with $\mathfrak{a}$. It keeps the lines and $V_0$. On $v_i^\pm$ it is a real number $c_i^\pm$, since it is Hermitian. As $\langle v_i^+, v_i^- \rangle \ne 0$, we get $c_i^- = -c_i^+$. On $V_0$ the matrix $S$ is $\pm1$ or $j$. If it is $\pm1$, then $X^* = -X$, so $X = 0$ there. If it is $j$, then $X$ is a real number $x$ with $2xj = 0$. So $X \in \mathfrak{a}$.

*The roots.* For $X \in \mathfrak{g}$ let $\beta_X(v, w) = \langle v, Xw \rangle$. This gives all forms that are linear in $w$, with $\beta(w, v) = -\varepsilon\overline{\beta(v, w)}$. Also $\beta_{[H, X]}(v, w) = -\beta_X(Hv, w) - \beta_X(v, Hw)$. So if $\beta_X$ is nonzero only on a pair of eigenspaces of $H$ with the values $\mu$ and $\nu$, then $X$ has the weight $-(\mu + \nu)$. For $i \ne j$ the value on $v_i^\pm, v_j^\pm$ is any element of $\mathbb{F}$, which gives $\pm t_i \pm t_j$ with multiplicity $d$. The values on $v_i^\pm$ and $V_0$ give $\pm t_i$ with multiplicity $d \dim V_0$. The value $c$ on $v_i^\pm, v_i^\pm$ has $c = -\varepsilon\bar c$. For $\varepsilon = 1$ it is imaginary, with $d - 1$ dimensions, and for $\varepsilon = -1$ it is real. This gives $\pm2t_i$. For $\mathbb{F} = \mathbb{C}$ the condition $\operatorname{tr} X = 0$ removes only a part of the weight $0$.

*The group $K$.* Its algebra consists of the $X \in \mathfrak{g}$ with $X^* = -X$. In the first row this is the algebra of $SO(n)$, $SU(n)$ or $Sp(n)$. In the other rows the condition means $X^* = -X$ and $SX = XS$. For $S = \operatorname{diag}(\pm1)$ these are pairs of blocks. In the last two rows $X$ commutes with $S$, and $S$ and the real numbers generate a copy of $\mathbb{C}$, so we get $\mathfrak{u}(n)$.

*Complex algebras.* By the proof of @cor:ncss-compact-forms the conjugation of $\mathfrak{u}$ is a Cartan involution. The rest is the root decomposition of $\mathfrak{g}$, whose spaces have the complex dimension $1$.
:::

Each row passes a check: $\dim\mathfrak{p}$ is the rank plus the sum of the multiplicities of the positive roots. For $\mathfrak{su}(p, q)$ it is $2pq$.

Some small algebras fall out of the list or occur twice. The algebras $\mathfrak{so}(1, 1)$, $\mathfrak{so}^*(2)$ and $\mathfrak{so}(2, \mathbb{C})$ are abelian. The algebras $\mathfrak{so}(2, 2) \cong \mathfrak{sl}(2, \mathbb{R}) \oplus \mathfrak{sl}(2, \mathbb{R})$, $\mathfrak{so}^*(4) \cong \mathfrak{su}(2) \oplus \mathfrak{sl}(2, \mathbb{R})$ and $\mathfrak{so}(4, \mathbb{C})$ are not simple. In dimension $3$ we have $\mathfrak{su}(1, 1) \cong \mathfrak{so}(1, 2) \cong \mathfrak{sp}(2, \mathbb{R}) = \mathfrak{sl}(2, \mathbb{R})$.

We state without proof that the classical list is complete [@cartan1914; @helgason2001]. The five exceptional complex algebras have $12$ noncompact real forms together: one for $G_2$, two for $F_4$, four for $E_6$, three for $E_7$ and two for $E_8$. The five algebras themselves, as real algebras, are not counted in the $12$.

## The conjugacy classes of $SL(2, \mathbb{R})$ {#sec:ncss-classes}

In $SL(2, \mathbb{R})$ no single abelian subgroup meets all classes (@fig:ncss-classes). Let $g \in SL(2, \mathbb{R})$ have the trace $s$, so its eigenvalues are the zeros of $\lambda^2 - s\lambda + 1$.

1. Let $|s| > 2$. There are two real eigenvalues. We can scale an eigenvector, so $g$ is conjugate to $\operatorname{diag}(\lambda, 1/\lambda)$ in $SL(2, \mathbb{R})$. There is one class for each $s$. It meets $A$ or $-A$.
2. Let $|s| < 2$. Then $g$ has the eigenvalues $e^{\pm i\varphi}$ with $0 < \varphi < \pi$. It is conjugate to a rotation by $\varphi$ or by $-\varphi$. These two are conjugate in $GL(2, \mathbb{R})$ by $D = \operatorname{diag}(1, -1)$. They are not conjugate in $SL(2, \mathbb{R})$: each matrix of $GL(2, \mathbb{R})$ that conjugates one to the other is $D$ times a matrix $x + yJ$ that commutes with the rotations, and $\det D(x + yJ) = -(x^2 + y^2) < 0$. So there are two classes for each $s$, and both meet $K$.
3. Let $s = 2$ and $g \ne 1$. Then $g$ is conjugate to $\begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$ or to its inverse. The two are conjugate by $D$, and the matrices that commute with them have the determinant $x^2 > 0$. So for $s = 2$ there are three classes, with the class of $1$. For $s = -2$ there are three more, the negatives of these.

::: figure fig:ncss-classes {fig=g12-ncss-classes width=0.72}
The conjugacy classes of $SL(2, \mathbb{R})$. A matrix $g$ is drawn at the point $(\frac12\operatorname{tr} g, \frac12(g_{12} - g_{21}))$, which lies outside the open unit disk. Each vertical line, or each half of a line that the disk cuts, is one class. The lines through the dots $1$ and $-1$ have three classes each.
:::

## Unitary representations {#sec:ncss-unitary}

By Chapter 5 each representation of a compact group is unitary for some inner product. For a noncompact simple group the opposite holds.

::: proposition prop:ncss-no-unitary (No unitary representations of finite dimension) {lean="none: the proof needs the differential of a continuous homomorphism of Lie groups, which Mathlib does not have"}
Let $G$ be connected, and let $\mathfrak{g}$ be simple and not compact. Then each continuous homomorphism $\pi \colon G \to U(n)$ is trivial.
:::

::: proof
By @thm:gexp-continuous-smooth $\pi$ is smooth. The kernel of $d\pi$ is an ideal, so it is $\mathfrak{g}$ or $0$. Suppose that it is $0$, and let $b(X, Y) = -\operatorname{tr}(d\pi(X)d\pi(Y))$. For $X \ne 0$ the matrix $d\pi(X)$ is skew-Hermitian and not $0$, so $b(X, X)$ is the sum of the squares of the absolute values of its entries. Hence $b$ is an inner product on $\mathfrak{g}$, and $b([X, Y], Z) = -b(Y, [X, Z])$. So $\operatorname{ad} X$ is skew for $b$, and $\kappa(X, X) = \operatorname{tr}((\operatorname{ad} X)^2) \le 0$ for all $X$. But $\mathfrak{p} \ne 0$, and $\kappa > 0$ there. So $d\pi = 0$, and $\pi = 1$ on the group that $\exp\mathfrak{g}$ generates, which is $G$.
:::

So the representation of $SL(2, \mathbb{R})$ on $\mathbb{C}^2$ is not unitary for any inner product. Nontrivial unitary representations of $G$ exist, for example on $L^2(G)$, but they have infinite dimension. Volume N26 studies them.

::: check chk:ncss-real-forms
1. Find $K$, the real rank and the restricted roots of $\mathfrak{sp}(1, 1)$. Which algebra $\mathfrak{so}(p, q)$ has the same numbers?
2. Is $\operatorname{diag}(2, \frac12)$ conjugate to its inverse in $SL(2, \mathbb{R})$?
3. Which hypothesis of @prop:ncss-no-unitary fails for $SU(2) \times SL(2, \mathbb{R})$?
:::
