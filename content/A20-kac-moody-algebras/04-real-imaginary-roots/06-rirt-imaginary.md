---
title: Imaginary roots
---

A positive imaginary root stays positive under $W$. In each orbit an element of least height satisfies linear inequalities from $A$, and every nonzero solution in $Q_+$ of these inequalities with connected support is a root.

## Supports

::: lemma lem:rirt-support (Roots have connected supports) {lean="none: planned for Math3/A20/Ch04Weyl.lean, which is not written yet"}
The support of each root is connected in the diagram of $A$ (@def:gcmx-diagram).
:::

::: proof
Since $\Delta = -\Delta$, let $\alpha \in \Delta_+$; we use induction on the height. For $\operatorname{ht}\alpha = 1$ the support is one vertex. Let $\operatorname{ht}\alpha \ge 2$. By @lem:kmal-vacuum some $f_i$ does not kill $\mathfrak{g}_\alpha$, so $\beta = \alpha - \alpha_i$ is a root, and it is positive. Its support $S$ is connected by induction, and the support of $\alpha$ is $S \cup \{i\}$. Suppose that $i \notin S$ and that $i$ is not adjacent to $S$. Then $\langle \beta, \alpha_i^\vee \rangle = \sum_{j \in S} a_{ij}\beta_j = 0$. In the string of $\alpha_i$ through $\beta$ (@prop:rirt-string), $p = 0$, since $\beta - \alpha_i$ has coefficients of both signs. So $q = p - \langle \beta, \alpha_i^\vee \rangle = 0$. But $\beta + \alpha_i = \alpha$ is a root, so $q \ge 1$. This is a contradiction.
:::

Let $\mathcal{K}$ be the set of $\alpha \in Q_+$, $\alpha \neq 0$, with connected support and $\langle \alpha, \alpha_i^\vee \rangle \le 0$ for all $i$. For $A_1^{(1)}$ and $\alpha = x\alpha_0 + y\alpha_1$, the two inequalities are $2x - 2y \le 0$ and $2y - 2x \le 0$. So $\mathcal{K}$ is the set of $n\delta$ with $n \ge 1$. For $(2, -3; -3, 2)$ the inequalities are $2x \le 3y$ and $2y \le 3x$, and $\mathcal{K}$ is the set of lattice points in a cone (@fig:rirt-imaginary).

## The theorem

::: theorem thm:rirt-imaginary (The positive imaginary roots) {lean="none: planned for Math3/A20/Ch04Weyl.lean, which is not written yet"}
For every generalized Cartan matrix, $\Delta^{\mathrm{im}}_+ = \bigcup_{w \in W} w(\mathcal{K})$. In particular, $\mathcal{K} \subseteq \Delta^{\mathrm{im}}_+$ and $w(\mathcal{K}) \subseteq Q_+$ for each $w \in W$.
:::

The plan of the proof has four lines.

1. $W$ maps $\Delta^{\mathrm{im}}_+$ onto itself (Section 4.3).
2. In each orbit, an element of least height lies in $\mathcal{K}$.
3. Each element of $\mathcal{K}$ is a root: a largest root below it must be equal to it, by the trichotomy on a submatrix.
4. With $\alpha$, also $2\alpha$ lies in $\mathcal{K}$, so $\alpha$ is not real.

::: proof
*Step 2.* Let $\alpha \in \Delta^{\mathrm{im}}_+$, and let $\beta$ have the least height in $W\alpha$. By step 1, $W\alpha \subseteq \Delta^{\mathrm{im}}_+$. For each $i$, the root $r_i\beta$ is in this orbit and has the height $\operatorname{ht}\beta - \langle \beta, \alpha_i^\vee \rangle \ge \operatorname{ht}\beta$, so $\langle \beta, \alpha_i^\vee \rangle \le 0$. By @lem:rirt-support, $\beta \in \mathcal{K}$, and $\alpha \in W\beta$.

*Step 3.* Let $\alpha \in \mathcal{K}$ with support $S$. Among the positive roots $\beta$ with $\alpha - \beta \in Q_+$, which include the $\alpha_j$ with $j \in S$, choose one of greatest height. Suppose $\beta \neq \alpha$, and let $J'$ be the support of $c = \alpha - \beta$. For $i \in J'$, the root $\beta + \alpha_i$ does not exist, so $q = 0$ in @prop:rirt-string and $\langle \beta, \alpha_i^\vee \rangle = p \ge 0$. (If $\beta = \alpha_i$, then $\langle \beta, \alpha_i^\vee \rangle = 2$.) Hence $\langle c, \alpha_i^\vee \rangle \le 0$ for $i \in J'$.

Let $T$ be a connected component of $J'$. For $i \in T$ the only $j \in J'$ with $a_{ij} \neq 0$ lie in $T$, so $A_Tc_T \le 0$, where $c_T > 0$ is the vector of the $c_j$ with $j \in T$. By @def:gcmx-types, $A_T$ is not of finite type, since $A_T(-c_T) \ge 0$. For $i \in T$,
$$ (A_T\beta_T)_i = \langle \beta, \alpha_i^\vee \rangle - \sum_{j \notin T} a_{ij}\beta_j \ge -\sum_{j \notin T} a_{ij}\beta_j \ge 0 . $$ {#eq:rirt-beta-t}
If $A_T$ is indefinite, then $\beta_T = 0$. If $A_T$ is affine, then $A_T\beta_T = 0$. In both cases $(A_T\beta_T)_i = 0$, so @eq:rirt-beta-t forces $a_{ij}\beta_j = 0$ for $i \in T$ and $j \notin T$. No index of the support of $\beta$ outside $T$ is adjacent to $T$.

Let $J$ be the set of $j \in S$ where $\alpha$ and $\beta$ agree; it lies in the support of $\beta$. If $J \neq \emptyset$, a path in the connected set $S$ from $T$ to $J$ leaves $T$ at some vertex. This vertex is not in $J' \setminus T$, since $T$ is a component of $J'$, so it is in $J$, and it is adjacent to $T$. This is false, so $J = \emptyset$, $J' = S$ and $T = S$. If $A_S$ is indefinite, then $\beta = \beta_S = 0$, which is false.

*The affine case.* Let $A_S$ be affine. Then $A_S\beta_S = 0$, so $\langle \beta, \alpha_i^\vee \rangle = 0$ for $i \in S$, and $\beta$ is not simple. For $i \in S$ we had $q = 0$, so $p = 0$. For $i \notin S$, $p = 0$ since $\beta - \alpha_i$ has coefficients of both signs. So $[f_i, \mathfrak{g}_\beta] = 0$ for all $i$, and @lem:kmal-vacuum gives $\mathfrak{g}_\beta = 0$, which is false. So $\beta = \alpha$, and $\alpha$ is a root.

*Step 4.* If $\alpha \in \mathcal{K}$, then $2\alpha \in \mathcal{K}$, so $2\alpha$ is a root by step 3, and $\alpha$ is not real by @prop:rirt-real. So $\mathcal{K} \subseteq \Delta^{\mathrm{im}}_+$, and $w(\mathcal{K}) \subseteq \Delta^{\mathrm{im}}_+ \subseteq Q_+$ by step 1. With step 2 this proves the theorem.
:::

::: figure fig:rirt-imaginary {fig=a20-rirt-imaginary width=0.8}
The set $\mathcal{K}$ for $(2, -3; -3, 2)$ (filled points), between the rays through $(3, 2)$ and $(2, 3)$, and its images under $r_1$, $r_2$, $r_1r_2$ and $r_2r_1$ (hollow points), up to height $16$. All the points lie between the two lines $x^2 - 3xy + y^2 = 0$ (dashed).
:::

## Three corollaries

::: corollary cor:rirt-finite-dimensional (Finite type) {lean="none: planned for Math3/A20/Ch04Weyl.lean, which is not written yet"}
If $A$ is of finite type, then $\Delta^{\mathrm{im}} = \emptyset$, $\Delta = W\Pi$ is finite, and $\mathfrak{g}(A)$ has finite dimension. Conversely, if $\mathfrak{g}(A)$ has finite dimension, then $A$ is of finite type.
:::

::: proof
Let $\alpha \in \mathcal{K}$ with support $S$. The matrix $A_S$ is indecomposable and lies in one block of $A$, so it is of finite type by part 3 of @cor:gcmx-contains. For $i \in S$, $(A_S\alpha_S)_i = \langle \alpha, \alpha_i^\vee \rangle \le 0$. So $A_S(-\alpha_S) \ge 0$, and @def:gcmx-types gives $-\alpha_S > 0$ or $\alpha_S = 0$, both false. So $\mathcal{K} = \emptyset$, and $\Delta^{\mathrm{im}}_+ = \emptyset$ by @thm:rirt-imaginary. Since $\Delta^{\mathrm{im}} = -\Delta^{\mathrm{im}}$, all roots are real. By @cor:rirt-finite-weyl, $W$ is finite, so $\Delta = W\Pi$ is finite. Each root has multiplicity $1$ by @prop:rirt-real, so $\dim \mathfrak{g}(A) = \dim \mathfrak{h} + |\Delta|$. Conversely, if $\dim \mathfrak{g}(A)$ is finite, then $\Delta^{\mathrm{re}}$ is finite, $X = \mathfrak{h}_{\mathbb{R}}$ by @prop:rirt-tits, and $A$ is of finite type by @cor:rirt-finite-weyl.
:::

With @thm:kmal-finite, the finite type matrices give exactly the simple and semisimple Lie algebras of A9, and Chapter 2 announced this result.

::: corollary cor:rirt-affine-imaginary (Affine type) {lean="none: planned for Math3/A20/Ch04Weyl.lean, which is not written yet"}
Let $A$ be an indecomposable affine matrix with the null root $\delta$. Then $\mathcal{K} = \{n\delta : n \ge 1\}$ and $\Delta^{\mathrm{im}} = \{n\delta : n \in \mathbb{Z}, n \neq 0\}$.
:::

::: proof
Let $\alpha \in \mathcal{K}$ with support $S$. If $S$ were a proper subset, then $A_S$ would be of finite type by @prop:gcmx-affine-submatrix, and the proof above gives a contradiction. So $S$ is the set of all indices, and $A(-\alpha) \ge 0$. By @def:gcmx-types, $A\alpha = 0$. The kernel of $A$ is a line, since $A$ has the rank $n - 1$, and $\delta$ spans it. The marks have the greatest common divisor $1$ (@def:gcmx-marks), so $\alpha = n\delta$ with $n$ a positive integer. Conversely each $n\delta$ lies in $\mathcal{K}$. Since $W$ fixes $\delta$, @thm:rirt-imaginary gives $\Delta^{\mathrm{im}}_+ = \{n\delta : n \ge 1\}$.
:::

The corollary says nothing about $\operatorname{mult} n\delta$. The program of Chapter 2 gives $\operatorname{mult} n\delta = 1$ for $n \le 4$ in $A_1^{(1)}$, and $\operatorname{mult}\delta = \operatorname{mult} 2\delta = \operatorname{mult} 3\delta = 1$ in $A_2^{(2)}$. Chapter 5 finds all of these multiplicities.

::: corollary cor:rirt-imaginary-length (Imaginary roots by squared length) {lean="none: planned for Math3/A20/Ch04Weyl.lean, which is not written yet"}
Let $A$ be symmetrizable with a standard invariant form. A root $\alpha$ is imaginary exactly when $(\alpha \mid \alpha) \le 0$.
:::

::: proof
A real root has $(\alpha \mid \alpha) > 0$ by @prop:rirt-real. Let $\alpha$ be a positive imaginary root. By @thm:rirt-imaginary, $\alpha = w\beta$ with $\beta \in \mathcal{K}$, and the form is $W$-invariant. By @eq:ivbf-coroot,
$$ (\alpha \mid \alpha) = (\beta \mid \beta) = \sum_i \beta_i(\beta \mid \alpha_i) = \sum_i \beta_i\,\frac{(\alpha_i \mid \alpha_i)}{2}\,\langle \beta, \alpha_i^\vee \rangle \le 0 . $$
For a negative imaginary root, use $-\alpha$.
:::

For an indecomposable affine matrix this agrees with @prop:ivbf-normalized: $(n\delta \mid n\delta) = 0$.

::: check chk:rirt-imaginary
For $(2, -3; -3, 2)$, decide whether $(3, 2)$, $(4, 1)$ and $(5, 3)$ lie in $\mathcal{K}$. For each of the other two, apply $r_1$ and decide whether it is a root.
:::
