---
title: Solutions
---

## Check yourself

::: answer chk:dual-functionals
1. $x_1 - 2x_3$ and $0$ are functionals. $x_1 x_2$ is not, since doubling the vector multiplies its value by 4. $x_2 + 1$ is not, since its value at the zero vector is 1.
2. $\varphi(x, y) = 3x - y$, so $\varphi(2, 5) = 6 - 5 = 1$. The kernel is the line $3x - y = 0$, spanned by $(1, 3)$.
3. For $p = a + bx + cx^2$ the value is $(a + b + c) + b = a + 2b + c$, so the row is $(1, 2, 1)$.
:::

::: answer chk:dual-basis
1. The matrix with the columns $b_1, b_2$ is $\begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$, with the inverse $\begin{pmatrix} 1 & -1 \\ 0 & 1 \end{pmatrix}$. Its rows give $\varphi_1 = x - y$ and $\varphi_2 = y$.
2. $\varphi_1(v) = 2$ and $\varphi_2(v) = 3$. Indeed $2(1, 0) + 3(1, 1) = (5, 3)$.
3. By @eq:dual-expansions, $\varphi = 2\varphi_1 + 0 \varphi_2 - \varphi_3 = 2\varphi_1 - \varphi_3$.
:::

::: answer chk:dual-double-dual
1. $\operatorname{ev}_v(\varphi) = \varphi(1, 2) = 3 - 2 = 1$.
2. The proof uses $\dim V^{**} = \dim V$, which comes from @thm:dual-basis. For $F[x]$ the coordinate functionals do not span $V^{*}$: the functional $p \mapsto p(1)$, the sum of all coefficients, is not a finite combination of them. So the dimension count fails, and by @prop:dual-double-dual-infinite the conclusion fails too.
3. Yes: $(\operatorname{ev}_v + \operatorname{ev}_w)(\varphi) = \varphi(v) + \varphi(w) = \varphi(v + w)$. It says that $E$ preserves sums, half of the linearity of $E$.
:::

::: answer chk:dual-annihilators
1. $W$ has dimension 2, so $W^0$ has dimension 1. The functional $x - 2y + z$ is zero on $W$, so it is a basis of $W^0$.
2. The two vectors are independent, so $\dim W = 2$ and $\dim W^0 = 4 - 2 = 2$. A basis is $x_1 - x_3$, $x_2 - x_4$.
3. $\{0\}^0 = V^{*}$, since every functional is zero at 0, and $V^0 = \{0\}$. The formula reads $0 + n = n$ and $n + 0 = n$.
:::

::: answer chk:dual-map
1. $T'(\psi)(x, y) = (2x - y) + (x + 3y) = 3x + 2y$.
2. The map $x \mapsto Ax$ goes from $F^5$ to $F^3$, so the dual map goes from $(F^3)^{*}$ to $(F^5)^{*}$. By @thm:dual-map-matrix its matrix is the $5 \times 3$ matrix $A^{\mathsf T}$.
3. $T'(\psi) = \psi \circ 0 = 0$ for each $\psi$, so $T' = 0$.
:::

::: answer chk:dual-rank
1. By rank-nullity the rank is $6 - 3 = 3$, so the row space has dimension 3. The matrix $A^{\mathsf T}$ is $6 \times 4$ with rank 3, so its null space has dimension $4 - 3 = 1$.
2. The null space of the matrix is spanned by $(1, -1, 1)$. By @thm:dual-map-rank the combinations of the rows are the functionals that are zero there. Since $x - y$ takes the value $1 + 1 = 2$ at $(1, -1, 1)$, it is not a combination of the rows.
3. By @eq:dual-kernel, $\ker T' = (\operatorname{im} T)^0 = W^0 = \{0\}$.
:::

::: answer chk:dual-interpolation
1. $l_0 = 1 - x$ and $l_1 = x$. Since $p(0) = 3$ and $p(1) = 8$, $p = 3 l_0 + 8 l_1$.
2. By @eq:dual-lagrange-expansions the coefficients are $l_0(2) = -1$ and $l_1(2) = 2$, so $p(2) = -p(0) + 2p(1)$. For $p = 3 + 5x$ both sides are 13.
3. $w_0 = \int_0^1 (1 - x) \, dx = \frac12$ and $w_1 = \int_0^1 x \, dx = \frac12$. This is the [[trapezoidal-rule>|trapezoidal rule]] on one interval.
:::

## Exercises

::: solution exr:dual-basis-r2
The matrix $B$ with the columns $b_1, b_2$ has the determinant $4 - 6 = -2$, and
$$ B^{-1} = \begin{pmatrix} -2 & \frac32 \\ 1 & -\frac12 \end{pmatrix} . $$
So $\varphi_1 = -2x + \frac32 y$ and $\varphi_2 = x - \frac12 y$. The values are $\varphi_1(b_1) = -2 + 3 = 1$, $\varphi_1(b_2) = -6 + 6 = 0$, $\varphi_2(b_1) = 1 - 1 = 0$ and $\varphi_2(b_2) = 3 - 2 = 1$. The coordinates of $(5, 6)$ are $\varphi_1(5, 6) = -1$ and $\varphi_2(5, 6) = 2$, and indeed $-(1, 2) + 2(3, 4) = (5, 6)$.
:::

::: solution exr:dual-basis-r3
The dual basis is $\varphi_1 = x - y$, $\varphi_2 = y - z$, $\varphi_3 = z$. For example $\varphi_2$ takes the values 0, 1, 0 on the three vectors. The functional $x + y + z$ takes the values 1, 2, 3 on the basis, so by @eq:dual-expansions it is $\varphi_1 + 2\varphi_2 + 3\varphi_3$. Multiplied out this is $x - y + 2y - 2z + 3z = x + y + z$.
:::

::: solution exr:dual-annihilator-compute
1. The functional $ax + by + cz$ is zero on $(1, 2, 3)$ exactly when $a + 2b + 3c = 0$. A basis of the solutions is $(-2, 1, 0)$, $(-3, 0, 1)$, so $L^0$ has the basis $-2x + y$, $-3x + z$.
2. The functional $x + y + z$ is zero on the plane, and the annihilator of a plane has dimension $3 - 2 = 1$. So $x + y + z$ is a basis.
3. In both cases $1 + 2 = 3$ and $2 + 1 = 3$.
:::

::: solution exr:dual-functionals-polys
Write $p = a + bx + cx^2$.

1. A functional: $p(2) = a + 2b + 4c$, with the row $(1, 2, 4)$.
2. Not a functional: $p = 1$ gives 1, while $2p$ gives 4.
3. A functional: $p'(1) = b + 2c$, with the row $(0, 1, 2)$.
4. A functional: $\int_0^1 (ax + bx^2 + cx^3) \, dx = \frac{a}{2} + \frac{b}{3} + \frac{c}{4}$, with the row $(\frac12, \frac13, \frac14)$.
5. Not a functional: $\deg x = 1$ and $\deg 2x = 1$, not 2.
:::

::: solution exr:dual-derivative
1. $D'(\operatorname{ev}_1)(p) = p'(1) = a_1 + 2a_2 + 3a_3$ for $p = a_0 + a_1 x + a_2 x^2 + a_3 x^3$. So $D'(\operatorname{ev}_1) = \varphi_1 + 2\varphi_2 + 3\varphi_3$.
2. $D'(\varphi_k)(x^j) = \varphi_k(j x^{j - 1})$, which is $j$ when $j = k + 1$ and 0 otherwise. So $D'(\varphi_k) = (k + 1) \varphi_{k + 1}$ for $k \le 2$, and $D'(\varphi_3) = 0$. The matrix of $D'$ has the entries 1, 2, 3 below the diagonal. The matrix of $D$ has them above the diagonal, so the two matrices are transposes.
3. The images $\varphi_1, 2\varphi_2, 3\varphi_3$ are independent, so the rank of $D'$ is 3 and $\ker D'$ is spanned by $\varphi_3$. On the other side, $\operatorname{im} D = \mathcal{P}_2$, and $\mathcal{P}_2^0$ is spanned by $\varphi_3$, as @eq:dual-kernel says.
:::

::: solution exr:dual-lagrange-nodes
1. By @eq:dual-lagrange, $l_{-1} = \frac{x(x - 1)}{2}$, $l_0 = 1 - x^2$ and $l_1 = \frac{x(x + 1)}{2}$.
2. $p = 2 l_{-1} + l_0 + 4 l_1 = (x^2 - x) + (1 - x^2) + (2x^2 + 2x) = 2x^2 + x + 1$. It takes the values 2, 1, 4 at $-1, 0, 1$.
3. The coefficients are the values of the functional on the $l_i$. Since $l_{-1}'(0) = -\frac12$, $l_0'(0) = 0$ and $l_1'(0) = \frac12$, we get $p'(0) = \frac{p(1) - p(-1)}{2}$. This is the central difference quotient, and it is exact on $\mathcal{P}_2$.
:::

::: solution exr:dual-onto-injective
By @thm:dual-map-rank, $\operatorname{im} T' = (\ker T)^0$. By @eq:dual-annihilator-dimension, $\dim (\ker T)^0 = \dim V - \dim \ker T$. So $T'$ is onto $V^{*}$, of dimension $\dim V$, exactly when $\dim \ker T = 0$, that is, when $T$ is one to one.
:::

::: solution exr:dual-rules
1. For $\psi$ in $W^{*}$ and $v$ in $V$, $(S + T)'(\psi)(v) = \psi(Sv + Tv) = \psi(Sv) + \psi(Tv)$, which is $(S'\psi + T'\psi)(v)$. In the same way $\psi(cTv) = c \psi(Tv)$ gives $(cT)' = cT'$.
2. Part 1 says that $T \mapsto T'$ preserves sums and multiples.
3. Let $T' = 0$. Then $\psi(Tv) = 0$ for all $\psi$ and $v$. By @prop:dual-evaluation-injective, applied to $W$, each $Tv$ is 0, so $T = 0$. In finite dimension both spaces have dimension $\dim V \cdot \dim W$, so the map is an isomorphism. In bases it is $A \mapsto A^{\mathsf T}$, by @thm:dual-map-matrix.
:::

::: solution exr:dual-quadrature-compute
The program gives the weights $\frac38, \frac98, \frac98, \frac38$. For example $l_0 = -\frac16 (x - 1)(x - 2)(x - 3)$ has the integral $-\frac16 \cdot (-\frac94) = \frac38$. This is Simpson's three eighths rule. On $x^3$ the rule gives $\frac{9 + 72 + 81}{8} = \frac{81}{4}$, which is $\int_0^3 x^3 \, dx$. On $x^4$ it gives $\frac{9 + 144 + 243}{8} = \frac{99}{2}$, while the integral is $\frac{243}{5}$. The error is $\frac{9}{10}$.
:::

::: solution exr:dual-lean
```lean
import Mathlib

open Module

variable {K V W : Type*} [Field K] [AddCommGroup V] [Module K V]
  [AddCommGroup W] [Module K W]

example {ι : Type*} [DecidableEq ι] [Finite ι] (b : Basis ι K V) (i j : ι) :
    b.dualBasis i (b j) = if j = i then 1 else 0 :=
  b.dualBasis_apply_self i j

example (f : V →ₗ[K] W) (ψ : Dual K W) (v : V) :
    f.dualMap ψ v = ψ (f v) :=
  rfl

example [FiniteDimensional K V] (U : Subspace K V) :
    finrank K U + finrank K U.dualAnnihilator = finrank K V :=
  U.finrank_add_finrank_dualAnnihilator_eq
```
The first statement is @eq:dual-delta. The second is the definition of the dual map, so `rfl` proves it. The third is @eq:dual-annihilator-dimension.
:::

::: solution exr:dual-annihilator-basis-proof
For $j > k$ the functional $\varphi_j$ is zero on $b_1, \dots, b_k$, so it is zero on their span $W$, and it lies in $W^0$. The $\varphi_j$ are independent, since they are part of a basis of $V^{*}$. They span $W^0$: if $\psi$ lies in $W^0$, then by @eq:dual-expansions $\psi = \sum_i \psi(b_i) \varphi_i$, and $\psi(b_i) = 0$ for $i \le k$. So $\dim W^0 = n - k$.
:::

::: solution exr:dual-trace-form
For a matrix $A$ let $\tau_A(X) = \operatorname{tr}(AX)$. Each $\tau_A$ is a functional, and $A \mapsto \tau_A$ is linear. The entry $(r, s)$ of $A E_{ji}$ is $a_{rj}$ when $s = i$ and 0 otherwise, so $\tau_A(E_{ji}) = a_{ij}$. Hence $\tau_A = 0$ only for $A = 0$. Both $F^{n \times n}$ and its dual have dimension $n^2$, so $A \mapsto \tau_A$ is an isomorphism.

Now let $f$ satisfy $f(XY) = f(YX)$, and write $f = \tau_A$. Then $\operatorname{tr}(AXY) = \operatorname{tr}(AYX) = \operatorname{tr}(XAY)$, so $\tau_{AX - XA}(Y) = 0$ for all $Y$. Hence $AX = XA$ for every $X$. With $X = E_{ij}$ for $i \neq j$, the entry $(i, j)$ gives $a_{ii} = a_{jj}$, and the entry $(k, j)$ for $k \neq i$ gives $a_{ki} = 0$. So $A = cI$ and $f = c \operatorname{tr}$.
:::

::: solution exr:dual-gauss-two-point
1. Exactness on 1 gives $w_0 + w_1 = 2$. Exactness on $x$ gives $s(w_1 - w_0) = 0$, so $w_0 = w_1 = 1$.
2. Both sides are linear, so the rule is exact on $\mathcal{P}_3$ exactly when it is exact on $1, x, x^2, x^3$. On $x^3$ both sides are 0, since the function is odd and the nodes are symmetric. On $x^2$ the rule gives $2s^2$ and the integral is $\frac23$. So $s^2 = \frac13$.
3. The polynomial $q = (x - t_0)^2 (x - t_1)^2$ has degree 4 and is zero at both nodes, so the rule gives 0. But $q \ge 0$, and $q$ is positive away from the nodes, so $\int_{-1}^{1} q > 0$.
:::

::: solution exr:dual-intersection-annihilator
A functional that is zero on $W_1$ is zero on $W_1 \cap W_2$, so $W_1^0 \subseteq (W_1 \cap W_2)^0$. The same holds for $W_2$, and a subspace contains the sum of two of its subspaces. So $W_1^0 + W_2^0 \subseteq (W_1 \cap W_2)^0$. Let $n = \dim V$ and $d_i = \dim W_i$. By the first formula and @eq:dual-annihilator-dimension,
$$ \dim(W_1^0 + W_2^0) = (n - d_1) + (n - d_2) - \big(n - \dim(W_1 + W_2)\big) = n - \dim(W_1 \cap W_2) , $$
where the last step uses $\dim(W_1 + W_2) = d_1 + d_2 - \dim(W_1 \cap W_2)$. This is $\dim (W_1 \cap W_2)^0$, so the inclusion is an equality.
:::

::: solution exr:dual-span-criterion
If $\varphi = \sum_i c_i \varphi_i$, then $\varphi$ is zero where all the $\varphi_i$ are zero. Conversely, the kernel of $\Phi$ is $\ker \varphi_1 \cap \dots \cap \ker \varphi_m$, so $\ker \Phi \subseteq \ker \varphi$. Define $\lambda$ on $\operatorname{im} \Phi$ by $\lambda(\Phi(v)) = \varphi(v)$. This is well defined: if $\Phi(v) = \Phi(w)$, then $v - w$ lies in $\ker \Phi$, so $\varphi(v) = \varphi(w)$. It is linear. Extend a basis of $\operatorname{im} \Phi$ to a basis of $F^m$, and let $\lambda$ be 0 on the new vectors. Then $\lambda$ is a functional on $F^m$, so $\lambda(y) = \sum_i c_i y_i$. Hence $\varphi(v) = \lambda(\Phi(v)) = \sum_i c_i \varphi_i(v)$.
:::

::: solution exr:dual-erdos-kaplansky
1. The restriction $\psi \mapsto \psi|_B$ is linear. It is one to one, since a linear map is fixed by its values on a basis. It is onto by @thm:fld-free-on-basis, since any function on $B$ extends to a linear map.
2. Each vector is a combination of a finite subset $S$ of a basis $B$. There are $|B|$ finite subsets, since $B$ is infinite, and each gives at most $\max(|F|, \aleph_0)$ vectors. So $|V| \le |B| \cdot \max(|F|, \aleph_0) = \max(|F|, |B|)$. Conversely $V$ contains $B$, and it contains the multiples $cb$ of one basis vector, so $|V| \ge \max(|F|, |B|)$.
3. Let $a_1, \dots, a_k$ be distinct, and let $\sum_j c_j u_{a_j} = 0$. The first $k$ coordinates give a linear system whose matrix is the Vandermonde matrix of the $a_j$. It is invertible, so all $c_j = 0$. Hence $\dim F^B \ge |F|$. The unit sequences are independent too, so $F^B$ has infinite dimension. By part 2, $|F^B| = \max(|F|, \dim F^B) = \dim F^B$. But $|F^B| = |F|^{\aleph_0}$, so $\dim V^{*} = \dim F^B = |F|^{\aleph_0} \ge 2^{\aleph_0} > \aleph_0 = \dim V$.
:::

::: solution exr:dual-trace-form-field
1. Multiplication by $c = a + b\sqrt 2$ sends $1$ to $a + b\sqrt 2$ and $\sqrt 2$ to $2b + a\sqrt 2$. Its matrix is $\begin{pmatrix} a & 2b \\ b & a \end{pmatrix}$, with the trace $2a$.
2. For $c = u + v\sqrt 2$ and $x = a + b\sqrt 2$, the product $cx$ has the rational part $ua + 2vb$, so $\operatorname{Tr}(cx) = 2ua + 4vb$. The map $c \mapsto \operatorname{Tr}(c \, \cdot)$ from $K$ to its dual is linear. It is one to one: if $\operatorname{Tr}(cx) = 0$ for all $x$, then $x = 1$ gives $u = 0$ and $x = \sqrt 2$ gives $v = 0$. Both spaces have dimension 2, so it is an isomorphism. For the functional $a + b\sqrt 2 \mapsto b$ we need $2u = 0$ and $4v = 1$, so $c = \frac{\sqrt 2}{4}$.
3. Multiplication by $s$ has the matrix $\begin{pmatrix} 0 & t \\ 1 & 0 \end{pmatrix}$ in the basis $1, s$, with the trace 0. Multiplication by $a$ in $F$ has the trace $2a = 0$, since $2 = 0$ in $F$. So $\operatorname{Tr}$ is zero on $K$, and $x \mapsto \operatorname{Tr}(cx)$ is zero for every $c$. The nonzero functionals of $K$ are not of this form. Fields where this happens are called inseparable extensions.
:::
