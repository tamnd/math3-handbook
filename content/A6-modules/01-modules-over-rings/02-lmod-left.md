---
title: Left modules over any ring
---

From now on a ring $R$ has a $1$ but need not be commutative, as in A4, @def:rng-ring. The matrices $M_n(k)$, the quaternions $\mathbb{H}$ and the endomorphisms of a vector space are the rings we have in mind. The definition of a module needs one choice: on which side the scalars act.

## The definition

::: definition def:lmod-left-module (Left module)
Let $R$ be a ring. A **left module** over $R$, or a left $R$-module, is an abelian group $(M, +)$ with a product $R \times M \to M$, written $(r, m) \mapsto rm$, such that for all $r, s \in R$ and $m, n \in M$:

1. $r(m + n) = rm + rn$;
2. $(r + s)m = rm + sm$;
3. $(rs)m = r(sm)$;
4. $1m = m$.
:::

::: lean def:lmod-left-module
:::

The axioms are word for word those of A4, @def:modh-module. What is new is that $rs$ and $sr$ may differ, and axiom 3 fixes the order: to act by $rs$, act first by $s$ and then by $r$. The rules of signs hold with the same proof (A4, @prop:modh-signs). We write ${}_R M$ when the ring needs a name. Unless we say otherwise, "module" means left module in this book.

[[submodule|Submodules]], [[quotient-module|quotient modules]] and [[module-homomorphism|homomorphisms]] are defined as in A4, and @sec:lmod-carry-over checks what carries over. A ring $R$ is a left module over itself by left multiplication, and its submodules are its left ideals, the subgroups $I$ with $rI \subseteq I$ for all $r \in R$.

## Matrices acting on columns

::: example ex:lmod-columns (Columns are a module over the matrices)
Let $k$ be a field and $R = M_n(k)$. The columns $k^n$ form a left $R$-module, with $Av$ the product of a matrix and a column. Axiom 3 is the associative law $(AB)v = A(Bv)$. The submodules are only $0$ and $k^n$. Indeed, let $N$ be a submodule with a vector $v \neq 0$. For each $w \in k^n$ there is a matrix $A$ with $Av = w$: if $v_j \neq 0$, take the matrix whose column $j$ is $w/v_j$ and whose other columns are $0$. So $w \in N$, and $N = k^n$.
:::

The same columns are a module over smaller rings. Over the ring $T_2(k)$ of upper triangular $2 \times 2$ matrices, $k^2$ has the submodules $0$, $\langle e_1 \rangle$ and $k^2$, since $\begin{pmatrix} a & b \\ 0 & d \end{pmatrix} e_1 = ae_1$. Over the subring of scalar matrices $aI$, it is the vector space $k^2$, with infinitely many submodules when $k$ is infinite. The smaller the ring, the more submodules.

The ring $M_n(k)$ is also a left module over itself. Its columns behave one at a time: for $A, X \in M_n(k)$ the column $j$ of $AX$ is $A$ times the column $j$ of $X$. So $M_n(k)$ is the direct sum of $n$ submodules $L_1, \dots, L_n$, where $L_j$ is the set of matrices that are zero outside column $j$, and each $L_j$ is a copy of $k^n$. These are left ideals of $M_n(k)$, and they are not two-sided ideals, since multiplying on the right moves a column.

## The group algebra

A finite group acts on vector spaces by matrices, as the rotations of a regular polygon act on the plane. One ring holds all these actions.

::: definition def:lmod-group-algebra (Group algebra)
Let $G$ be a finite group and $k$ a field. The **group algebra** $k[G]$ is the vector space over $k$ with the basis $G$, so that its elements are the formal sums $\sum_{g \in G} a_g g$ with $a_g \in k$. Its product extends the product of $G$ by the distributive laws:
$$ \Bigl(\sum_{g} a_g g\Bigr)\Bigl(\sum_{h} b_h h\Bigr) = \sum_{g, h} a_g b_h \, gh . $$
:::

::: lean def:lmod-group-algebra
:::

The identity of $G$ is the $1$ of $k[G]$, and $k$ sits in $k[G]$ as the multiples of $1$. The associative law of $k[G]$ comes from that of $G$, so $k[G]$ is a ring of dimension $|G|$ over $k$. It is commutative exactly when $G$ is abelian. For the cyclic group $C_n = \langle g \rangle$, the map $k[x] \to k[C_n]$ with $x \mapsto g$ is onto, and its kernel is $(x^n - 1)$, so $k[C_n] \cong k[x]/(x^n - 1)$.

::: proposition prop:lmod-group-action (Modules over a group algebra) {lean="none: this library has only the direction from a representation to a module"}
Let $G$ be a finite group and $k$ a field. A left $k[G]$-module is the same thing as a vector space $V$ over $k$ with a homomorphism of groups $\rho: G \to \mathrm{GL}(V)$. The two structures are related by $gv = \rho(g)v$ and $\bigl(\sum a_g g\bigr)v = \sum a_g \rho(g)v$.
:::

::: proof
Let $V$ be a $k[G]$-module. It is a vector space over $k \subseteq k[G]$, and each $g$ acts by a linear map $\rho(g)$, since $g(av + w) = a(gv) + gw$ by axiom 1 and $ga = ag$ in $k[G]$. Axiom 3 gives $\rho(gh) = \rho(g)\rho(h)$, and axiom 4 gives $\rho(1) = I$. So $\rho(g)\rho(g^{-1}) = I$, each $\rho(g)$ is invertible, and $\rho$ is a homomorphism into $\mathrm{GL}(V)$.

Conversely, let $\rho$ be given, and define $\bigl(\sum a_g g\bigr)v = \sum a_g \rho(g) v$. Axioms 1, 2 and 4 are clear. For axiom 3 it is enough, by the distributive laws, to take two basis elements $g$ and $h$, and then it says $\rho(gh)v = \rho(g)\rho(h)v$.
:::

A homomorphism $\rho: G \to \mathrm{GL}(V)$ is a representation of $G$, the subject of A8. So the representations of $G$ over $k$ are the $k[G]$-modules, and the submodules are the subspaces that every $\rho(g)$ maps into themselves.

::: example ex:lmod-group-modules (Modules over small group algebras)
1. $C_2 = \{1, g\}$. A $k[C_2]$-module is a vector space $V$ with a linear map $T = \rho(g)$ such that $T^2 = I$. Over $k = \mathbb{F}_2$ the module $k[C_2]$ itself, with $T$ the swap of the two coordinates, has only the one line $\langle 1 + g \rangle$ that $T$ fixes, and that line has no complement. In other characteristics $V$ splits into eigenspaces (@exr:lmod-c2-modules).
2. $C_3 = \langle g \rangle$ acting on $\mathbb{R}^2$, with $g$ the rotation through $2\pi/3$, has only the submodules $0$ and $\mathbb{R}^2$ (@exr:lmod-rotation-c3). The module $\mathbb{R}[C_3]$ itself has two submodules that matter here. One is the line $\langle 1 + g + g^2 \rangle$, on which each element of $C_3$ acts as the identity. The other is the plane $\{a_0 + a_1 g + a_2 g^2 : a_0 + a_1 + a_2 = 0\}$, on which $g$ acts as this rotation in a suitable basis (@fig:lmod-group-action). Each is a submodule, since multiplication by $g$ maps it into itself.
3. $S_3$ acts on $k^3$ by permuting the coordinates, which makes $k^3$ a $k[S_3]$-module. The line $L = \langle (1, 1, 1) \rangle$ and the plane $P = \{v : v_1 + v_2 + v_3 = 0\}$ are submodules. If the characteristic of $k$ is not 3, then $k^3 = L \oplus P$. If it is 3, then $(1, 1, 1)$ lies in $P$, so $L \subset P$, and $k^3$ is not $L \oplus P$.
:::

::: figure fig:lmod-group-action {fig=a6-lmod-group-action width=0.9}
Left: the group $C_3$ acting on $\mathbb{R}^2$, the generator $g$ a rotation through $2\pi/3$; a vector and its two images form an equilateral triangle. Right: the module $\mathbb{R}[C_3] = \mathbb{R}^3$ with $g$ permuting the axes in a cycle. It splits as the line through $(1, 1, 1)$, which $g$ fixes, and the plane $x + y + z = 0$, on which $g$ acts as the rotation of the left panel.
:::

The failures in characteristic 2 and 3 are not accidents. A8 proves Maschke's theorem: every submodule of a $k[G]$-module has a complement when the characteristic of $k$ does not divide $|G|$, and Chapter 10 states it.

## The quaternions and the Weyl algebra

The quaternions $\mathbb{H}$ of A4, Section 1.2 are a ring in which every nonzero element has an inverse, a [[division-ring|division ring]]. They act on themselves by left multiplication, and on $\mathbb{C}^2$ through the complex matrices of A4: $q = z + wj$ with $z, w \in \mathbb{C}$ acts by $\begin{pmatrix} z & w \\ -\bar w & \bar z \end{pmatrix}$. A left module over a division ring $D$ is called a vector space over $D$, and @sec:lmod-free shows that its bases have the same number of elements, as over a field.

The last example is a ring of operators on polynomials. Let $k$ be a field, and on $k[x]$ let $X$ be multiplication by $x$ and $\partial$ the derivative $d/dx$. By the product rule, $\partial(xf) = f + x\partial f$, so
$$ \partial X - X \partial = 1 . $$ {#eq:lmod-weyl}

::: definition def:lmod-weyl-algebra (Weyl algebra)
The **Weyl algebra** $A_1(k)$ is the subring of $\operatorname{End}_k(k[x])$ generated by $k$, $X$ and $\partial$. Its elements are the differential operators $\sum_{i} f_i(x) \partial^i$ with polynomial coefficients, and $k[x]$ is a left $A_1(k)$-module.
:::

::: lean def:lmod-weyl-algebra
:::

Every product of $X$ and $\partial$ takes this form when each $\partial$ is moved to the right with @eq:lmod-weyl.

::: proposition prop:lmod-weyl-no-finite (No small modules for the Weyl algebra)
Let $k$ be a field of characteristic 0. Every nonzero left $A_1(k)$-module has infinite dimension over $k$.
:::

::: proof
Let $V$ be a module of finite dimension $n$, and let $P$ and $Q$ be the matrices by which $\partial$ and $X$ act on it. By @eq:lmod-weyl, $PQ - QP = I$. The trace of $PQ - QP$ is $0$, and the trace of $I$ is $n$. So $n = 0$ in $k$, and since the characteristic is 0, $n = 0$.
:::

::: lean prop:lmod-weyl-no-finite
:::

::: pitfall pit:lmod-order (The order of the factors)
In a left module, $(rs)m$ means "first $s$, then $r$". The rule $(rs)m = s(rm)$ defines a right module instead (@sec:lmod-right). The columns $k^n$ satisfy the first rule and not the second.
:::

::: check chk:lmod-left
1. In $k[C_3]$, compute $(1 + g)(1 - g + g^2)$.
2. Find all submodules of the $T_2(\mathbb{F}_2)$-module $\mathbb{F}_2^2$, and check that there are three.
3. Show that the derivative is not a module homomorphism of the $k[x]$-module $k[x]$.
:::
