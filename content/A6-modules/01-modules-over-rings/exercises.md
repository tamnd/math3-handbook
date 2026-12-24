---
title: Exercises
---

::: exercise exr:lmod-z6-z4 {level=1}
Let $M = \mathbb{Z}/6 \oplus \mathbb{Z}/4$ as a $\mathbb{Z}$-module.

1. Find the smallest $n > 0$ with $nM = 0$, and deduce that $M$ is a module over $\mathbb{Z}/n$.
2. Find the submodule $2M$ and its number of elements.
3. Find the elements $m$ with $2m = 0$. How many are there?
:::

::: exercise exr:lmod-nilpotent {level=1}
Let $A = \begin{pmatrix} 1 & -1 \\ 1 & -1 \end{pmatrix}$ over $\mathbb{Q}$, and let $V_A$ be the $\mathbb{Q}[x]$-module of @sec:lmod-concrete.

1. Show that $A^2 = 0$, so that $x^2$ kills $V_A$.
2. Find all submodules of $V_A$.
3. Find an invertible $P$ with $PAP^{-1} = \begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix}$, and so an isomorphism of $V_A$ with $V_N$.
:::

::: exercise exr:lmod-left-ideals {level=1}
Let $W$ be a subspace of the rows $k^2$, and let $L_W$ be the set of matrices in $M_2(k)$ whose two rows lie in $W$.

1. Show that $L_W$ is a left ideal of $M_2(k)$ of dimension $2\dim W$.
2. Show that every left ideal of $M_2(k)$ of dimension $2$ is $L_W$ for a line $W$. (Hint: a nonzero matrix $A$ in the ideal has a row $w \neq 0$, say row $i$, and $E_{1i}A$ and $E_{2i}A$ put it in either row.)
3. How many left ideals of dimension $2$ does $M_2(\mathbb{F}_2)$ have?
:::

::: exercise exr:lmod-matrices-bimodule {level=1}
Show that the $m \times n$ matrices over $k$ form an $(M_m(k), M_n(k))$-bimodule. Is the set of $m \times n$ matrices with last column $0$ a sub-bimodule?
:::

::: exercise exr:lmod-transpose-op {level=2}
Let $R$ be a ring and $n \geq 1$.

1. Show that the transpose is an isomorphism of rings $M_n(R)^{\mathrm{op}} \to M_n(R^{\mathrm{op}})$.
2. Deduce that $M_n(k) \cong M_n(k)^{\mathrm{op}}$ for a field $k$.
3. Use the transpose to turn the rows $k^n$, a right $M_n(k)$-module, into a left $M_n(k)$-module, and show that it is isomorphic to the columns.
:::

::: exercise exr:lmod-end-zn {level=2}
Let $n \geq 2$.

1. Show that $\operatorname{End}_\mathbb{Z}(\mathbb{Z}/n) \cong \mathbb{Z}/n$ as rings.
2. Show that the idempotents of $\mathbb{Z}/n$ correspond to the factorizations $n = ab$ with $\gcd(a, b) = 1$, and that $n$ with $r$ distinct prime factors gives $2^r$ idempotents.
3. List the idempotents of $\mathbb{Z}/60$ and the decomposition of $\mathbb{Z}/60$ that each one gives.
:::

::: exercise exr:lmod-c2-modules {level=2}
Let $C_2 = \{1, g\}$. A $\mathbb{Q}[C_2]$-module of dimension $2$ is $\mathbb{Q}^2$ with a matrix $T$ for $g$ with $T^2 = I$.

1. Show that $T$ is diagonalizable with eigenvalues in $\{1, -1\}$. (Hint: $v = \frac12(v + Tv) + \frac12(v - Tv)$.)
2. Deduce that there are exactly three such modules up to isomorphism, and give them.
3. Over $\mathbb{F}_2$, show that $T = \begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$ gives a $\mathbb{F}_2[C_2]$-module that is not a direct sum of two lines. Which step of part 1 fails?
:::

::: exercise exr:lmod-quaternion-op {level=2}
Show that $q \mapsto \bar q$ is an isomorphism of rings $\mathbb{H} \to \mathbb{H}^{\mathrm{op}}$. Deduce that every right $\mathbb{H}$-module is a left $\mathbb{H}$-module with $q \cdot m = m\bar q$, and write the left action of $i$ on the right module $\mathbb{H}$.
:::

::: exercise exr:lmod-ibn-op {level=2}
Show that $R$ has invariant basis number exactly when $R^{\mathrm{op}}$ has it. (Hint: transpose the matrices of @prop:lmod-iso-matrices.) So the condition can be stated with right modules.
:::

::: exercise exr:lmod-rotation-c3 {level=2}
Let $C_3 = \langle g \rangle$ act on $\mathbb{R}^2$ by the rotation $T$ through $2\pi/3$, as in @fig:lmod-group-action.

1. Show that the $\mathbb{R}[C_3]$-module $\mathbb{R}^2$ has only the submodules $0$ and $\mathbb{R}^2$.
2. Over $\mathbb{C}$, find the submodules of $\mathbb{C}^2$ with the same matrix $T$.
3. Find $\operatorname{End}_{\mathbb{R}[C_3]}(\mathbb{R}^2)$, and show that it is a field isomorphic to $\mathbb{C}$.
:::

::: exercise exr:lmod-compute-pairs {level=2 compute=true}
A $k[x, y]$-module structure on $k^2$ is a pair $(A_1, A_2)$ of $2 \times 2$ matrices with $A_1A_2 = A_2A_1$, and two pairs $(A_1, A_2)$ and $(B_1, B_2)$ give isomorphic modules exactly when $(B_1, B_2) = (PA_1P^{-1}, PA_2P^{-1})$ for an invertible $P$. Over $\mathbb{F}_2$, write a program that lists the commuting pairs and sorts them into classes. How many pairs and how many classes are there? Check the count of pairs by hand from the dimensions of the commutants.
:::

::: exercise exr:lmod-lean-units {level=2 lean=true}
In Mathlib the matrix unit $E_{ij}$ with entry $a$ is `Matrix.single i j a`. Show that $E_{12}$ and $E_{21}$ do not commute in $M_2(\mathbb{Z})$. The indices run over `Fin 2`, so $E_{12}$ is `Matrix.single 0 1 1`.

```lean
example : Matrix.single (0 : Fin 2) (1 : Fin 2) (1 : ℤ) * Matrix.single 1 0 1 ≠
    Matrix.single 1 0 1 * Matrix.single 0 1 1 := by
  sorry
```

What do the two products equal?
:::

::: exercise exr:lmod-end-right {level=3}
Prove the twin of @thm:lmod-end-of-r for right modules: the ring of endomorphisms of the right module $R_R$ is isomorphic to $R$ itself, by $a \mapsto \lambda_a$ with $\lambda_a(r) = ar$. Why is there no opposite ring here? Deduce that if $R$ is commutative, both theorems say $\operatorname{End}_R(R) \cong R$.
:::

::: exercise exr:lmod-t2-summands {level=3}
Let $R = T_2(k)$, the upper triangular $2 \times 2$ matrices.

1. Find all idempotents of $R$. (Hint: the diagonal of an idempotent is $(0, 0)$, $(1, 0)$, $(0, 1)$ or $(1, 1)$.)
2. Show that ${}_R R = Re_{11} \oplus Re_{22}$, and describe $Re_{11}$ and $Re_{22}$ as modules on the columns.
3. Use @thm:lmod-end-of-r and @thm:lmod-summands-idempotents to find all decompositions ${}_R R = N \oplus K$ with $N$ and $K$ nonzero. Are $N$ and $K$ always isomorphic to $Re_{11}$ and $Re_{22}$?
:::

::: exercise exr:lmod-double-commutant {level=3}
Let $J = J_3(0)$ be the nilpotent Jordan block of size $3$ over $k$.

1. Show that the commutant $\{J\}'$ is the set of polynomials $a + bJ + cJ^2$, of dimension $3$.
2. Show that the double commutant $\{J\}''$ equals $\{J\}'$.
3. Run @alg:lmod-commutant by hand on the $9$ unknowns for part 1, or with the package, and check the dimension $3$.
:::

::: exercise exr:lmod-weyl-charp {level=3}
Let $k$ be a field of characteristic $p > 0$, and let $A_1$ be the quotient of the free algebra $k\langle X, \partial \rangle$ of @ex:lmod-path-algebras by the two-sided ideal generated by $\partial X - X\partial - 1$, so that @eq:lmod-weyl holds in $A_1$. (Over a field of characteristic $p$ this ring is larger than the ring of operators of @def:lmod-weyl-algebra, since $\partial^p$ acts as $0$ on $k[x]$.)

1. Show that multiplication by $x$ and the derivative $d/dx$ act on the quotient $k[x]/(x^p)$, and that they satisfy @eq:lmod-weyl. So $A_1$ has a module of dimension $p$, unlike in characteristic $0$.
2. Show that every $A_1$-module of finite dimension $n$ over $k$ has $p \mid n$. (Hint: the trace argument of @prop:lmod-weyl-no-finite.)
3. Show that $X^p$ and $\partial^p$ commute with $X$ and $\partial$ in $A_1$, so they lie in the center of $A_1$.
:::

::: exercise exr:lmod-kronecker {level=4 source=gabriel1972}
A representation of the Kronecker quiver of dimension vector $(1, 1)$ is a pair of scalars $(a, b)$, the two maps $k \to k$.

1. Show that $(a, b)$ and $(a', b')$ are isomorphic exactly when $(a', b') = c(a, b)$ for some $c \neq 0$.
2. Show that $(0, 0)$ is decomposable and every other pair is indecomposable. Deduce that the indecomposable representations of dimension $(1, 1)$ correspond to the points of the projective line over $k$.
3. Conclude that over an infinite field the Kronecker quiver has infinitely many indecomposable representations, unlike $A_2$. This fits Gabriel's theorem, since the graph of the Kronecker quiver is not a Dynkin diagram.
:::

::: exercise exr:lmod-hamilton {level=4 source=hamilton1844}
Hamilton defined the quaternions by $i^2 = j^2 = k^2 = ijk = -1$. Consider $\mathbb{H}$ as a left module over itself.

1. Show that its only submodules are $0$ and $\mathbb{H}$.
2. Use @thm:lmod-end-of-r and @exr:lmod-quaternion-op to show that $\operatorname{End}_\mathbb{H}(\mathbb{H}) \cong \mathbb{H}$.
3. With $\mathbb{C} = \mathbb{R} + \mathbb{R}i$ acting on the right, $\mathbb{H}$ has the $\mathbb{C}$-basis $1$, $j$. Write the $2 \times 2$ complex matrices of left multiplication by $i$, $j$ and $k$, and check $ijk = -1$ with them.
4. Show that $\mathbb{R}^4 = \mathbb{H}$ with left multiplication is a module over $\mathbb{H}$ but $\mathbb{R}^3$ is not a module over $\mathbb{H}$ for any action. (Hint: a module over a division ring is a vector space over it.)
:::
