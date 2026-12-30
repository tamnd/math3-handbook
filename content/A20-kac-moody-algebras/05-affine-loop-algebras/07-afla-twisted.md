---
title: A twisted loop algebra
---

An automorphism of order $2$ of $\mathfrak{sl}_3$ cuts out a subalgebra of the loop algebra. With its central extension it realizes $A_2^{(2)}$, the smallest affine matrix that is not untwisted.

The matrices of type $X^{(1)}$ do not exhaust the affine list of Chapter 1. For the others one uses the fixed points of an automorphism of finite order. We work out the smallest case in full, and only state the general result.

::: definition def:afla-twisted-loop (Twisted loop algebra) {lean="none: planned for Math3/A20/Ch05Loop.lean, which is not written yet"}
Let $\sigma$ be an automorphism of $\dot{\mathfrak{g}}$ with $\sigma^2 = 1$, and let $\dot{\mathfrak{g}} = \mathfrak{g}_0 \oplus \mathfrak{g}_1$, where $\mathfrak{g}_0$ and $\mathfrak{g}_1$ are the eigenspaces for $1$ and $-1$. The **twisted loop algebra** of $\sigma$ is
$$ L(\dot{\mathfrak{g}}, \sigma) = \bigoplus_{n \text{ even}} t^n \mathfrak{g}_0 \ \oplus\ \bigoplus_{n \text{ odd}} t^n \mathfrak{g}_1 \ \subseteq\ L\dot{\mathfrak{g}} . $$
:::

It is the set of fixed points of the automorphism $\tau(t^n x) = (-1)^n t^n \sigma(x)$ of $L\dot{\mathfrak{g}}$, so it is a subalgebra. Even powers of $t$ go with the fixed part, and odd powers with the part for $-1$.

## The automorphism of $\mathfrak{sl}_3$

Let $J$ be the matrix of size $3$ with $1$ on the antidiagonal and $0$ elsewhere, and let $E_{ij}$ be the matrix units. Put
$$ \sigma(x) = -J x^T J, \qquad \sigma(E_{ij}) = -E_{4-j,\,4-i} . $$
The map $x \mapsto -x^T$ is an automorphism of $\mathfrak{sl}_3$, and so is $x \mapsto JxJ$, since $J^2 = 1$. So $\sigma$ is an automorphism, and $\sigma^2 = 1$. It sends the generators $E_{12}, -E_{23}$ to $-E_{23}, E_{12}$, so it exchanges the two nodes of the diagram. It keeps the trace form: $\operatorname{tr}(\sigma(x)\sigma(y)) = \operatorname{tr}(x^T y^T) = \operatorname{tr}(xy)$.

::: example ex:afla-a22-parts (The two parts)
The fixed part $\mathfrak{g}_0$ has the basis
$$ H = E_{11} - E_{33}, \qquad X = E_{12} - E_{23}, \qquad Y = E_{21} - E_{32}, $$
with $[H, X] = X$, $[H, Y] = -Y$ and $[X, Y] = H$. So $X$, $2Y$, $2H$ is a standard basis of $\mathfrak{sl}_2$, and $\mathfrak{g}_0 \cong \mathfrak{sl}_2$. The part $\mathfrak{g}_1$ has dimension $8 - 3 = 5$ and the basis
$$ \begin{aligned} E_{13}, \quad E_{12} + E_{23}, \quad E_{11} - 2E_{22} + E_{33}, \quad E_{21} + E_{32}, \quad E_{31}, \end{aligned} $$
whose eigenvalues under $\operatorname{ad} H$ are $2, 1, 0, -1, -2$. The eigenvalues of $\operatorname{ad} H$ on $\mathfrak{g}_0$ are $1, 0, -1$. As a module over $\mathfrak{g}_0$, the part $\mathfrak{g}_1$ is the irreducible module of dimension $5$: a direct computation gives
$$ \begin{aligned} (\operatorname{ad} X)\colon E_{31} \mapsto -(E_{21} + E_{32}) \mapsto -(E_{11} - 2E_{22} + E_{33}) \mapsto 3(E_{12} + E_{23}) \mapsto 6E_{13}, \end{aligned} $$
$$ \begin{aligned} (\operatorname{ad} Y)\colon E_{13} \mapsto E_{12} + E_{23} \mapsto -(E_{11} - 2E_{22} + E_{33}) \mapsto -3(E_{21} + E_{32}) \mapsto 6E_{31} . \end{aligned} $$
:::

## The realization of $A_2^{(2)}$

Let $\hat{\mathfrak{g}}^\sigma = L(\mathfrak{sl}_3, \sigma) \oplus \mathbb{C}K \oplus \mathbb{C}d$, with the bracket @eq:afla-full-bracket in which the cocycle $\psi$ is replaced by $\tfrac12\psi$:
$$ [t^m x, t^n y] = t^{m+n}[x, y] + \tfrac12\, m\, \delta_{m, -n}\operatorname{tr}(xy)\, K . $$
A multiple of a cocycle is a cocycle, and $d = t\,\frac{d}{dt}$ maps $L(\mathfrak{sl}_3, \sigma)$ into itself, so this is a Lie algebra. Its Cartan subalgebra is $\mathfrak{h} = \mathbb{C}H \oplus \mathbb{C}K \oplus \mathbb{C}d$. Put
$$ \begin{aligned} e_0 = X, \quad f_0 = 2Y, \quad e_1 = tE_{31}, \quad f_1 = t^{-1}E_{13}, \quad \alpha_0^\vee = 2H, \quad \alpha_1^\vee = -H + \tfrac12 K . \end{aligned} $$
Let $\alpha_0, \alpha_1, \delta \in \mathfrak{h}^*$ have the values $(1, 0, 0)$, $(-2, 0, 1)$, $(0, 0, 1)$ at $(H, K, d)$.

::: proposition prop:afla-a22 (A realization of $A_2^{(2)}$) {lean="none: planned for Math3/A20/Ch05Loop.lean, which is not written yet"}
Let $A = \left(\begin{smallmatrix} 2 & -4 \\ -1 & 2 \end{smallmatrix}\right)$, the matrix of $A_2^{(2)}$ in @sec:gcmx-classification. Then $(\mathfrak{h}, \{\alpha_0, \alpha_1\}, \{\alpha_0^\vee, \alpha_1^\vee\})$ is a realization of $A$, and the map that is the identity on $\mathfrak{h}$ and sends $e_i, f_i$ to $e_i, f_i$ is an isomorphism $\mathfrak{g}(A) \to \hat{\mathfrak{g}}^\sigma$. Moreover:

1. $\delta = 2\alpha_0 + \alpha_1$ is the null root, and $\alpha_0^\vee + 2\alpha_1^\vee = K$ is the canonical central element;
2. the roots are $\pm\alpha_0 + n\delta$ for $n \in \mathbb{Z}$, $\pm 2\alpha_0 + n\delta$ for odd $n$, and $n\delta$ for $n \ne 0$, all of multiplicity $1$.
:::

::: proof
Plan: as for @thm:afla-realization, we check the matrix, the relations, generation and the ideal condition, and then use @prop:kmal-recognition.

*Weights.* For $v \in \mathfrak{g}_0 \cup \mathfrak{g}_1$ with $[H, v] = wv$, the element $t^n v$ has the weight $w\alpha_0 + n\delta$, by the values at $H$, $K$, $d$. So $e_0$, $f_0$ have the weights $\pm\alpha_0$, and $e_1 = tE_{31}$, $f_1$ have the weights $\pm(-2\alpha_0 + \delta) = \pm\alpha_1$.

*The matrix.* $[e_0, f_0] = 2[X, Y] = 2H$, and, with $\operatorname{tr}(E_{31}E_{13}) = 1$,
$$ [e_1, f_1] = [E_{31}, E_{13}] + \tfrac12 K = E_{33} - E_{11} + \tfrac12 K = -H + \tfrac12 K . $$
The entries $a_{ij} = \langle \alpha_j, \alpha_i^\vee \rangle$ are $\alpha_0(2H) = 2$, $\alpha_1(2H) = -4$, $\alpha_0(-H + \tfrac12 K) = -1$ and $\alpha_1(-H + \tfrac12 K) = 2$. The roots are independent by their values at $H$ and $d$, and the coroots are independent by their components on $K$. The rank of $A$ is $1$, and $\dim \mathfrak{h} = 3 = 2 \cdot 2 - 1$.

*Relations.* The weights give $[h, e_i] = \langle \alpha_i, h \rangle e_i$ and $[h, f_i] = -\langle \alpha_i, h \rangle f_i$. The bracket $[e_0, f_1] = t^{-1}[X, E_{13}]$ has the $H$-weight $1 + 2 = 3$, and $[e_1, f_0] = 2t[E_{31}, Y]$ has the $H$-weight $-3$. No vector of $\mathfrak{sl}_3$ has these weights, so both brackets are $0$.

*Generation.* Let $\mathfrak{g}'$ be the subalgebra generated by $\mathfrak{h}$ and the $e_i$, $f_i$. It contains $H, X, Y$, so $t^0\mathfrak{g}_0$. For $n \in \mathbb{Z}$ let $V_n$ be the set of $v$ in $\mathfrak{g}_0$ ($n$ even) or $\mathfrak{g}_1$ ($n$ odd) with $t^n v \in \mathfrak{g}'$. Each $V_n$ is stable under $\operatorname{ad} X$ and $\operatorname{ad} Y$. Now $E_{31} \in V_1$, and the chain of @ex:afla-a22-parts gives all five basis vectors, so $V_1 = \mathfrak{g}_1$. In the same way $E_{13} \in V_{-1}$ gives $V_{-1} = \mathfrak{g}_1$. Next, $[\mathfrak{g}_0, \mathfrak{g}_1]$ is a nonzero submodule of $\mathfrak{g}_1$, so it is $\mathfrak{g}_1$. And $[\mathfrak{g}_1, \mathfrak{g}_1] \subseteq \mathfrak{g}_0$ is an ideal of $\mathfrak{g}_0$ that contains $[E_{31}, E_{13}] = -H$; as $\mathfrak{g}_0 \cong \mathfrak{sl}_2$ is simple, it is $\mathfrak{g}_0$. For $n \ge 1$, $[tu, t^n v] = t^{n+1}[u, v]$ has no term in $K$. So $V_n$ full gives $V_{n+1}$ full, and by induction all $V_n$ with $n \ge 1$ are full. The case $n \le -1$ is the same with $t^{-1}\mathfrak{g}_1$. So $\mathfrak{g}' = \hat{\mathfrak{g}}^\sigma$.

*Ideals.* The weight $0$ has the space $\mathfrak{h}$, and each other weight has a line $t^n\mathbb{C}v$. Let $I$ be an ideal with $I \cap \mathfrak{h} = 0$; by @lem:kmal-weight-parts it is spanned by weight vectors. Let $t^n v \in I$ have the weight $w\alpha_0 + n\delta \ne 0$. The form $\operatorname{tr}$ is nondegenerate on $\mathfrak{sl}_3$, $\mathfrak{g}_0 \perp \mathfrak{g}_1$ since $\sigma$ keeps it, and it pairs the $H$-weights $w$ and $-w$. So there is $u$ in the same part with the $H$-weight $-w$ and $\operatorname{tr}(vu) = 1$. Then $[t^n v, t^{-n}u] = [v, u] + \tfrac12 nK$. For $n \ne 0$ its component on $K$ is not $0$. For $n = 0$ we have $w = \pm 1$, and $[v, u]$ is a nonzero multiple of $[X, Y] = H$. In both cases $I \cap \mathfrak{h} \ne 0$, which is impossible. So $I = 0$, and @prop:kmal-recognition gives the isomorphism.

*Parts 1 and 2.* The marks of $A_2^{(2)}$ are $(2, 1)$ and the comarks are $(1, 2)$ (@def:gcmx-marks). So the null root is $2\alpha_0 + \alpha_1$, with the values $(0, 0, 1)$, which is $\delta$; and $2H + 2(-H + \tfrac12 K) = K$. The weights $w\alpha_0 + n\delta$ with $n$ even have $w \in \{1, 0, -1\}$, from $\mathfrak{g}_0$; those with $n$ odd have $w \in \{2, 1, 0, -1, -2\}$, from $\mathfrak{g}_1$. Each space is a line, except for the weight $0$.
:::

The numbering is the reverse of the one in @thm:afla-realization. There $e_1, \dots, e_\ell$ lie in degree $0$ and $e_0$ carries $t$. Here $e_0$ lies in degree $0$, and $e_1$ carries $t$. The element $d$ is the degree operator $t\,\frac{d}{dt}$, so $\delta$, the form with $\delta(d) = 1$ that vanishes on $H$ and $K$, is the null root $\sum_i a_i\alpha_i$ of Chapter 1. It is not the element $d$ of @sec:ivbf-affine, which needs $\langle \alpha_i, d \rangle = \delta_{i0}$: that is $d' = H + 2d$, up to a multiple of $K$.

The factor $\tfrac12$ in the cocycle fixes the scale of $K$. With $\psi$ itself, the same $e_i$ and $f_i$ give $\alpha_0^\vee + 2\alpha_1^\vee = 2K$. With $\tfrac12\psi$, the form $(t^m x \mid t^n y) = \tfrac12\delta_{m, -n}\operatorname{tr}(xy)$, $(K \mid d) = 1$, $(K \mid K) = (d \mid d) = 0$ is invariant by the computation in @prop:afla-form. On the coroots it gives the matrix $\left(\begin{smallmatrix} 4 & -2 \\ -2 & 1 \end{smallmatrix}\right)$. This is $(\alpha_i^\vee \mid \alpha_j^\vee) = \varepsilon_i a_{ji}$ with $\varepsilon = (2, \tfrac12) = (a_0/a_0^\vee, a_1/a_1^\vee)$, as in @ex:ivbf-normalized-twisted. The root $\pm\alpha_0 + n\delta$ has the squared length $1$, and $\pm 2\alpha_0 + n\delta$ has $4$. These are the real roots of @prop:rirt-affine-real, written with $\alpha_1 = \delta - 2\alpha_0$. @fig:afla-twisted shows the grading.

::: figure fig:afla-twisted {fig=a20-afla-twisted width=0.9}
The basis of $L(\mathfrak{sl}_3, \sigma)$ in the degrees $n = -2, \dots, 3$: the column $n$ holds the $\operatorname{ad} H$ eigenvalues $w$ of the part that goes with $t^n$, three for even $n$ and five for odd $n$. The point $(n, w)$ has the weight $w\alpha_0 + n\delta$. Accented: $e_0$ at $(0, 1)$ and $e_1$ at $(1, -2)$. The ring at $(1, 0)$ is the root $\delta$.
:::

`TestA22` checks that $\sigma$ is an automorphism of order $2$, the brackets of the two parts, the matrix $A$, all relations of @eq:kmal-relations, the values $\alpha_0^\vee = 2H$ and $\alpha_1^\vee = -H + \tfrac12 K$, the sum $2K$ for the cocycle $\psi$, and the Gram matrix.

## The general case

The same construction works for every diagram automorphism. We state it and do not prove it.

::: theorem thm:afla-twisted (Twisted affine algebras) {lean="none: planned for Math3/A20/Ch05Loop.lean, which is not written yet"}
Let $\dot{\mathfrak{g}}$ be simple of type $A_{2\ell - 1}$, $A_{2\ell}$, $D_{\ell + 1}$, $E_6$ or $D_4$, and let $\sigma$ be a graph automorphism of $\dot{\mathfrak{g}}$ of order $r$, with $r = 3$ in the last case and $r = 2$ in the others. Let $\eta = e^{2\pi i/r}$, and define $\tau$ on $\hat L \oplus \mathbb{C}d$ by $\tau(t^n x) = \eta^{-n} t^n \sigma(x)$, $\tau(K) = K$, $\tau(d) = d$. Then the fixed points of $\tau$ form an algebra isomorphic to $\mathfrak{g}(A)$ for $A$ of type $A_{2\ell - 1}^{(2)}$, $A_{2\ell}^{(2)}$, $D_{\ell + 1}^{(2)}$, $E_6^{(2)}$ or $D_4^{(3)}$, in the same order.
:::

The statement is [@kleshchev2007, Proposition 8.2.1], and the construction is the subject of [@kac1990, Chapter 8]. For $r = 2$, the fixed points are the twisted loop algebra with $K$ and $d$ added. @prop:afla-a22 is the case $A_2^{(2)}$, with the generators written out.

::: check chk:afla-twisted

1. Compute $\sigma(E_{12} + E_{23})$ and $\sigma(E_{11} - 2E_{22} + E_{33})$ from $\sigma(E_{ij}) = -E_{4-j,4-i}$.
2. Write the root $\alpha_0 + \alpha_1$ as $w\alpha_0 + n\delta$, and give a vector of $\hat{\mathfrak{g}}^\sigma$ of this weight.
:::
