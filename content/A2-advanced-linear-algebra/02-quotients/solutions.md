---
title: Solutions
---

## Check yourself

::: answer chk:quo-cosets
1. $(5, 5) - (3, 1) = (2, 4) = 2(1, 2)$ lies in $W$, so the first two cosets are equal. $(4, 4) - (3, 1) = (1, 3)$ is not a multiple of $(1, 2)$, so the last two are not.
2. They are the vertical lines $\{(a, b, t) : t \in \mathbb{R}\}$, one for each point $(a, b)$ of the plane $z = 0$.
3. The subspace has $2^2 = 4$ vectors, and the cosets split the 16 vectors of $\mathbb{F}_2^4$ into $16/4 = 4$ cosets of 4 vectors each.
:::

::: answer chk:quo-quotient-space
1. The line has the echelon basis $(1, 1, 1)$ with the pivot in column 1. The normal form is $(2, 3, 5) - 2(1, 1, 1) = (0, 1, 3)$, and $\dim \mathbb{R}^3/W = 3 - 1 = 2$.
2. By @prop:quo-coset-equal, $v + W = 0 + W$ exactly when $v - 0 = v$ lies in $W$, and $0 + W$ is the zero of $V/W$.
:::

::: answer chk:quo-first-isomorphism
1. $\ker T$ is the span of $(1, -1, 1)$. The cosets are the lines parallel to it. The isomorphism sends the line through $v$ to $T(v)$, and $T$ is onto $\mathbb{R}^2$ since $T(1, 0, 0) = (1, 0)$ and $T(0, 0, 1) = (0, 1)$. So $\mathbb{R}^3/\ker T \cong \mathbb{R}^2$.
2. When $W$ is the $y$-axis, $T$ is zero on $W$, so it factors through $\mathbb{R}^2/W$. When $W$ is the $x$-axis it does not, since $T(1, 0) = 1 \neq 0$.
:::

::: answer chk:quo-more-isomorphisms
1. $U \cap W$ is the span of $e_2$ and $U + W$ the span of $e_1, e_2, e_3$. Both sides have dimension $2 - 1 = 3 - 2 = 1$.
2. By @thm:quo-correspondence, the subspaces of $\mathbb{R}^3$ that contain $W$: the plane $W$ itself, which gives $\{0\}$, and $\mathbb{R}^3$, which gives the whole line $\mathbb{R}^3/W$.
:::

::: answer chk:quo-codimension
1. The map $p \mapsto (p(0), p'(0))$ to $\mathbb{R}^2$ is linear and onto, with $1 \mapsto (1, 0)$ and $x \mapsto (0, 1)$. Its kernel is the subspace, so the codimension is 2.
2. $x^4 + x + 1 = (x^2 + 1)(x^2 - 1) + x + 2$. The remainder is $x + 2$, so the coset is $2 \cdot (1 + (x^2 + 1)) + 1 \cdot (x + (x^2 + 1))$.
:::

::: answer chk:quo-exact-sequences
1. Yes. The first map is one to one, the second is onto, and the kernel of $(x, y) \mapsto x - y$ is the line $x = y$, which is the image of the first map.
2. $s(t) = (t, 0)$ and $s(t) = (0, -t)$. Both give $g(s(t)) = t$.
:::

## Exercises

::: solution exr:quo-cosets-r3
1. Yes: $(1, 2, 3) - (3, 2, 1) = (-2, 0, 2) = -2(1, 0, -1)$.
2. No: $(1, 0, 1)$ is not a multiple of $(1, 0, -1)$.
3. It is the line $\{(t, 1, -t)\}$, through $(0, 1, 0)$ and parallel to $W$. It is not a subspace, since it does not contain 0.
:::

::: solution exr:quo-equal-cosets
1. If $u + W = v + W$, then $u = u + 0$ lies in $v + W$. Conversely, if $u = v + w$, then $u - v = w$ lies in $W$, and @prop:quo-coset-equal gives $u + W = v + W$.
2. If $x$ lies in both, part 1 gives $x + W = u + W$ and $x + W = v + W$.
3. A subspace contains 0. If $0 \in v + W$, then part 1 gives $v + W = 0 + W = W$, so $v \in W$. Conversely, $v + W = W$ when $v \in W$.
:::

::: solution exr:quo-basis-r3
1. Subtracting the second row from the first gives $(1, 0, -1)$ and $(0, 1, 1)$, with pivots in columns 1 and 2.
2. $(1, 2, 3) - 1 \cdot (1, 0, -1) = (0, 2, 4)$, then $(0, 2, 4) - 2 \cdot (0, 1, 1) = (0, 0, 2)$.
3. Column 3 is not a pivot column, so $e_3 + W$ is a basis. The coordinate of $(1, 2, 3) + W$ is the third entry of its normal form, 2. Check: $(1, 2, 3) - (0, 0, 2) = (1, 1, 0) + (0, 1, 1)$ lies in $W$.
:::

::: solution exr:quo-affine
1. $W$ is the plane $x + 2y + z = 0$, and $v = (4, 0, 0)$ is one solution. By @thm:solution-structure the solutions are $v + W$.
2. If $Ax_0 = b$, then $Ax = b$ exactly when $A(x - x_0) = 0$, so the solution set is $x_0 + \ker A$. If $b$ and $b'$ give the same coset, an $x$ in it has $b = Ax = b'$.
:::

::: solution exr:quo-polynomials-mod-p
1. Modulo $x^3 - 2$, the coset of $x^3$ is that of 2, and $x^4$ that of $2x$. So the coset is that of $3 + 2x$, with coordinates $(3, 2, 0)$.
2. $x^2 \equiv -2x - 3$, so $x^3 \equiv -2x^2 - 3x \equiv -2(-2x - 3) - 3x = x + 6 = x + 1$. Check: $(x^2 + 2x + 3)(x - 2) = x^3 - x - 6 = x^3 - x - 1$ over $\mathbb{F}_5$.
3. By @prop:quo-polys-mod-p it has a basis of 2 cosets, so it has $5^2 = 25$ elements.
:::

::: solution exr:quo-induced-maps
1. The map $q \circ T \colon V \to V/W$ is linear, and it is zero on $W$, since $T(w) \in W$. By @thm:quo-universal it factors as $\bar{T} \circ q$, which is the formula.
2. $T(t, 0, 0) = (t, 0, 0)$, so $T(W) \subseteq W$. Next, $T(e_2) = (1, 1, 0) = e_2 + e_1$, so $\bar{T}(e_2 + W) = e_2 + W$, and $\bar{T}(e_3 + W) = 2e_3 + W$. The matrix is $\begin{bmatrix} 1 & 0 \\ 0 & 2 \end{bmatrix}$.
3. Here $e_1 + W = 0 + W$, but $T(e_1) + W = e_2 + W$ and $T(0) + W = W$ are different, so the formula gives no map.
:::

::: solution exr:quo-hamming
1. The columns 1, 2 and 4 of $H$ are $e_1$, $e_2$, $e_3$ (the binary digits from the low end), so $H$ has rank 3. Then $\dim C = 7 - 3 = 4$, and $C$ has $2^4 = 16$ codewords.
2. $H \colon \mathbb{F}_2^7 \to \mathbb{F}_2^3$ is onto with kernel $C$, so $\bar{H}$ is an isomorphism $\mathbb{F}_2^7 / C \cong \mathbb{F}_2^3$. The value $Hx$ names the coset $x + C$, and two vectors are in one coset exactly when $Hx = Hy$.
3. The vector 0 has syndrome 0, and $e_j$ has syndrome column $j$, the binary digits of $j$. These 8 syndromes are all different, and there are 8 cosets, so each coset holds exactly one of the 8 vectors.
4. If $c$ is sent and $c + e_j$ received, the syndrome is $H(c + e_j) = He_j$, the binary digits of $j$. So the syndrome is the position of the error, and adding $e_j$ corrects it.
:::

::: solution exr:quo-second-iso-example
1. $U \cap W$ is the span of $e_3$, and $U + W = \mathbb{R}^4$.
2. $e_1 + U \cap W$ and $e_2 + U \cap W$ form a basis of $U/(U \cap W)$, and $e_1 + W$, $e_2 + W$ a basis of $\mathbb{R}^4/W$. The isomorphism sends $e_i + U \cap W$ to $e_i + W$ for $i = 1, 2$.
:::

::: solution exr:quo-universal-unique
Apply the property of $Q$ to $T = q$, which is zero on $W$: there is one $\psi \colon Q \to V/W$ with $\psi \circ p = q$. By @thm:quo-universal applied to $p$, there is one $\varphi \colon V/W \to Q$ with $\varphi \circ q = p$. Then $\psi \circ \varphi \circ q = q$, and also $\mathrm{id} \circ q = q$, so the uniqueness of @thm:quo-universal gives $\psi \circ \varphi = \mathrm{id}$. In the same way $\varphi \circ \psi \circ p = p = \mathrm{id} \circ p$, and the property of $Q$ gives $\varphi \circ \psi = \mathrm{id}$. So $\varphi$ is an isomorphism. It is unique, since $\varphi \circ q = p$ fixes it on every coset.
:::

::: solution exr:quo-alternating-proof
Let $K_i = \ker f_i$, with $f_n$ the zero map on $V_n$, so $K_n = V_n$, and $K_1 = 0$. Exactness gives $\operatorname{im} f_i = K_{i+1}$. Rank-nullity gives $\dim V_i = \dim K_i + \dim K_{i+1}$ for $i < n$, and $\dim V_n = \dim K_n$. In the alternating sum each $\dim K_j$ with $2 \leq j \leq n$ appears twice, from $V_{j-1}$ and from $V_j$, with opposite signs. So the sum is $\pm \dim K_1 = 0$.
:::

::: solution exr:quo-continuous-mod-zero
1. The map $f \mapsto (f(0), f(1))$ is linear with kernel $W_1$. It is onto, since $f(x) = a + (b - a)x$ goes to $(a, b)$. So $\operatorname{codim} W_1 = 2$.
2. Restriction $R$ to $[0, \tfrac12]$ is linear with kernel $W_2$. It is onto: extend a continuous $g$ on $[0, \tfrac12]$ by the constant $g(\tfrac12)$. By @thm:quo-first-isomorphism, $V/W_2 \cong C[0, \tfrac12]$. That space holds the independent functions $1, x, x^2, \dots$, so it is infinite-dimensional.
:::

::: solution exr:quo-sequences-mod-finite
Suppose $\sum_{k=1}^m c_k a_{\ell_k}$ lies in $W$ for distinct primes $\ell_1, \dots, \ell_m$, and $c_1 \neq 0$. The term at $n = \ell_1^j$ is $c_1$ for every $j \geq 1$, since $\ell_1^j$ is a multiple of $\ell_1$ and of no other $\ell_k$. So the sequence has infinitely many nonzero terms, a contradiction. Hence all $c_k = 0$. There are infinitely many primes, so $V/W$ is infinite-dimensional.
:::

::: solution exr:quo-correspondence-count
By @thm:quo-correspondence, $W \mapsto W/U$ is a bijection from the subspaces $W \supseteq U$ to the subspaces of $\mathbb{F}_q^n / U$. By @thm:quo-dimension, $\dim W/U = m - k$, and $\mathbb{F}_q^n/U \cong \mathbb{F}_q^{n-k}$. For $q = 2$, $n = 4$, $k = 1$, $m = 2$ we count the lines of $\mathbb{F}_2^3$: $(2^3 - 1)/(2 - 1) = 7$ planes of $\mathbb{F}_2^4$ contain a given line.
:::

::: solution exr:quo-cardinal-dimension
1. Extend a basis $(w_j)_{j \in J}$ of $W$ to a basis of $V$ with new vectors $(v_k)_{k \in K}$ (@thm:fld-basis-exists). By @thm:quo-dimension the $v_k + W$ are a basis of $V/W$, so $\dim V = |J| + |K| = \dim W + \dim V/W$.
2. If $\dim V/W$ is finite and $\dim V$ is infinite, then $\dim W$ is infinite. For an infinite cardinal $\kappa$ and a finite $n$, $\kappa + n = \kappa$, so $\dim V = \dim W + n = \dim W$.
3. The even polynomials $W$, spanned by $1, x^2, x^4, \dots$. The odd powers give a basis $x + W, x^3 + W, \dots$ of $V/W$, and both dimensions are countable.
:::

::: solution exr:quo-modules
The definitions of the coset, the quotient and $q$ use only sums and multiples, so they carry over. The proofs of @thm:quo-universal, @thm:quo-first-isomorphism and of the second and third isomorphism theorems use only the kernel, the image and the closure of a submodule. None uses an inverse of a scalar, so they hold for modules. @thm:quo-dimension fails. The submodule $2\mathbb{Z}$ has the basis $\{2\}$, which is not part of any basis of $\mathbb{Z}$, since every basis of $\mathbb{Z}$ is $\{1\}$ or $\{-1\}$. Also $\mathbb{Z}/2\mathbb{Z}$ has two elements but no basis at all, since $2x = 0$ for each of its elements $x$. @prop:quo-split fails for $0 \to 2\mathbb{Z} \to \mathbb{Z} \to \mathbb{Z}/2\mathbb{Z} \to 0$. A section $s$ would send the class of 1 to an integer $n$ with $2n = s(0) = 0$, so $n = 0$. Then $g(s(1)) = 0 \neq 1$.
:::

::: solution exr:quo-normal-form-compute
The echelon form has the rows $(1, 0, 1, 2)$ and $(0, 1, 1, 1)$, with pivots in columns 1 and 2. A normal form is $(0, 0, a, b)$, and all 25 such vectors occur. So there are 25 cosets of 25 vectors each, and $25 = 5^{4 - 2}$, as @thm:quo-dimension says.
:::

::: solution exr:quo-lean-first-iso
```lean
import Mathlib

variable {K V W : Type*} [Field K] [AddCommGroup V] [Module K V]
  [AddCommGroup W] [Module K W]

example (f : V →ₗ[K] W) :
    Nonempty ((V ⧸ LinearMap.ker f) ≃ₗ[K] LinearMap.range f) :=
  ⟨f.quotKerEquivRange⟩

example (f : V →ₗ[K] W) (v : V) :
    f.quotKerEquivRange (Submodule.Quotient.mk v) = ⟨f v, LinearMap.mem_range_self f v⟩ :=
  rfl

example [FiniteDimensional K V] (U : Submodule K V) :
    Module.finrank K (V ⧸ U) + Module.finrank K U = Module.finrank K V :=
  Submodule.finrank_quotient_add_finrank U
```

The first example gives the isomorphism itself. The second holds by `rfl`: Mathlib defines `quotKerEquivRange` by the formula of @thm:quo-first-isomorphism. The third is @eq:quo-dimension, with the terms in another order.
:::
