---
title: Solutions
---

## Check yourself

::: answer chk:cup-examples
1. For $T^2$ and $W$ the complex is $\mathbb{Z} \xleftarrow{0} \mathbb{Z}^2 \xleftarrow{0} \mathbb{Z}$.
2. By @prop:cell-surfaces, $M_2$ has $H_0 \cong \mathbb{Z}$, $H_1 \cong \mathbb{Z}^4$ and $H_2 \cong \mathbb{Z}$. By @eq:exc-wedge the wedge of four circles and one sphere has the same groups.
3. A $0$-simplex is a point $x$, and its front and back $0$-faces are both $x$. So the product is $\varphi(x) \psi(x)$.
:::

::: answer chk:cup-product
1. $(\varphi \smile \psi)(\sigma) = \varphi(\sigma | [v_0, v_1]) \, \psi(\sigma | [v_1, v_2])$ and $(\psi \smile \varphi)(\sigma) = \psi(\sigma | [v_0, v_1]) \, \varphi(\sigma | [v_1, v_2])$. Let $\sigma$ be the affine simplex $[0, e_1, e_1 + e_2]$ in $\mathbb{R}^2$. Let $\varphi$ be $1$ on the edge $\sigma | [v_0, v_1]$ and $0$ on all other $1$-simplices, and $\psi$ be $1$ on $\sigma | [v_1, v_2]$ only. Then the values are $1$ and $0$.
2. Let $\sigma$ run from $x_0$ to $x_1$. Then $\delta(\varphi \psi)(\sigma) = \varphi(x_1) \psi(x_1) - \varphi(x_0) \psi(x_0)$. The right side of @eq:cup-leibniz is $(\varphi(x_1) - \varphi(x_0)) \psi(x_1) + \varphi(x_0) (\psi(x_1) - \psi(x_0))$, the same.
3. $\varepsilon_0, \ldots, \varepsilon_4 = 1, -1, -1, 1, 1$. For $p = q = 1$: $\varepsilon_2 = -1 = (-1)^1 \varepsilon_1 \varepsilon_1$.
:::

::: answer chk:cup-computations
1. $(\alpha + \beta)(\alpha - \beta) = \alpha^2 - \alpha \beta + \beta \alpha - \beta^2 = - 2 \gamma$, and $(\alpha + \beta)^2 = \alpha \beta + \beta \alpha = 0$.
2. On $\sigma$ the factors read $c$ and $b$, and on $\tau$ they read $b$ and $a$. Since $\varphi(b) = 0$, both values are $0$.
3. $H^*(S^1 \vee S^2)$ has the basis $1$, $x$, $y$ in the degrees $0$, $1$, $2$. By @prop:cup-wedge, $x y = 0$, and $x^2 = r^*(u^2) = 0$ since $H^2(S^1) = 0$. So all products of $x$ and $y$ are $0$.
:::

::: answer chk:cup-kunneth
1. The basis is $1$, $x = u \times 1$, $y = 1 \times v$ and $x y = u \times v$ in the degrees $0$, $2$, $4$, $6$, with $x^2 = 0$ and $y^2 = 0$. The sphere $S^6$ has no classes in the degrees $2$ and $4$.
2. The first two factors give $\alpha_1 \alpha_2 + \alpha_1 \alpha_3 + \alpha_2 \alpha_3$. Multiplying by $\alpha_1 + \alpha_3$ leaves $\alpha_1 \alpha_2 \alpha_3 + \alpha_2 \alpha_3 \alpha_1 = 2 \alpha_1 \alpha_2 \alpha_3$.
3. Over the field $\mathbb{Z}/2$ the theorem applies. The ring is $\mathbb{Z}/2[a, b] / (a^3, b^3)$, with the dimensions $1, 2, 3, 2, 1$ in the degrees $0$ to $4$.
:::

::: answer chk:cup-projective
1. $\alpha^k \ne 0$ for $0 \le k \le 5$. $H^k(\mathbb{C}P^3) \ne 0$ for $k = 0, 2, 4, 6$.
2. $P = \{ z_2 = 0 \}$, $Q = \{ z_0 = 0 \}$, $\Pi = \{ z_1 = 0 \}$ and $x = [0 : 1 : 0]$.
3. $H^2(\mathbb{C}P^2) = \mathbb{Z} \alpha$, so $f^* \alpha = d \alpha$, and $f^*(\alpha^2) = (f^* \alpha)^2 = d^2 \alpha^2$.
:::

::: answer chk:cup-borsuk-ulam
1. $x^2 + y = x^2 - y$ gives $y = 0$, so the points are $(\pm 1, 0)$.
2. The inclusion of $S^{n-1}$ as the equator of $S^n$. The theorem forbids odd maps to a sphere of lower dimension only.
3. Yes, the inclusion. With three measurements, such as temperature, pressure and humidity, the theorem gives no pair.
:::

::: answer chk:cup-hopf
1. For $n = 1$ the cells of the dimensions $n$ and $2 n$ are neighbours. Then $C_f = S^1 \cup_d e^2$ has $H^2 \cong \mathbb{Z}/|d|$ for $d \ne 0$, with no generator $b$, and for $d = 2$ it is $\mathbb{R}P^2$.
2. $h(\lambda, 0) = [\lambda : 0] = [1 : 0]$, and $h(z_1, z_2) = [1 : 0]$ forces $z_2 = 0$ and $|z_1| = 1$. The fibre through $(0, 1)$ is $\{ (0, \lambda) : |\lambda| = 1 \}$.
3. Here $n = 3$ is odd, so part 1 applies.
:::

## Exercises

::: solution exr:cup-torus-table
1. $(x^* \smile y^*)(\sigma) = x^*(a) y^*(b)$ and $(x^* \smile y^*)(\tau) = x^*(b) y^*(a)$. So $a^* \smile b^* = \sigma^*$, $b^* \smile a^* = \tau^*$, and the other seven products are $0$.
2. $(a^* + c^*) \smile (b^* + c^*) = a^* \smile b^* = \sigma^*$, and in the same way $(b^* + c^*) \smile (a^* + c^*) = \tau^*$, while both squares are $0$.
3. No edge of a triangle is a front or a back edge equal to $c$. So each product with $c^*$ is $0$, although $\delta c^* = - \sigma^* - \tau^*$.
:::

::: solution exr:cup-s2xs2
1. The basis is $1$, $x$, $y$, $u \times u$, in the degrees $0$, $2$, $2$, $4$. By @prop:cup-cross-ring, $x^2 = u^2 \times 1 = 0$, $y^2 = 0$ and $x y = u \times u$, and $y x = x y$ since the degrees are even.
2. $(x + y)^2 = x^2 + x y + y x + y^2 = 2 \, u \times u$.
3. Both have $\mathbb{Z}$, $\mathbb{Z}^2$, $\mathbb{Z}$ in the degrees $0$, $2$, $4$. In the wedge each product of two classes of degree $2$ is $0$, by @prop:cup-wedge and $H^4(S^2) = 0$. In $S^2 \times S^2$, $x y \ne 0$.
:::

::: solution exr:cup-odd-square
1. By @thm:cup-commutative, $b a = (-1)^{p q} a b = - a b$. So $(a + b)^2 = a^2 + a b + b a + b^2 = a^2 + b^2$, and $(a b)^2 = a (b a) b = - a^2 b^2$.
2. $2 a^k = (2 a^2) a^{k-2} = 0$.
3. $2 \alpha^2 = 0$, and $H^2(T^n) \cong \mathbb{Z}^{\binom{n}{2}}$ is free, so $\alpha^2 = 0$. Directly, $(\sum c_i \alpha_i)^2 = \sum_{i < j} c_i c_j (\alpha_i \alpha_j + \alpha_j \alpha_i) = 0$.
:::

::: solution exr:cup-h0
1. A $0$-cocycle $\varphi$ has $\varphi(x_1) = \varphi(x_0)$ for each path from $x_0$ to $x_1$, so it is constant. There are no coboundaries in degree $0$.
2. The class $r$ is the constant cochain $r$, and $(r \smile \varphi)(\sigma) = r \varphi(\sigma)$.
3. The cocycles are the functions that are constant on each component. The identities hold pointwise.
:::

::: solution exr:cup-klein
1. For $x = s \alpha + t \beta$, $x^2 = s t (\alpha \beta + \beta \alpha) + t^2 \beta^2 = t [\sigma^*]$, since $[\sigma^*] = [\tau^*]$ and $2 = 0$. So $x^2 \ne 0$ exactly for $x = \beta$ and $x = \alpha + \beta$.
2. On the torus $x^2 = 0$ for each $x \in H^1(T^2; \mathbb{Z}/2)$ (@ex:cup-klein). A ring isomorphism would preserve the squares.
3. $(x + y)^2 = x^2 + y^2 + x y + y x$, and $x y + y x = 0$ by @thm:cup-commutative. The kernel is $\{ 0, \alpha \}$.
:::

::: solution exr:cup-genus
1. Write $x = \sum (s_i \alpha_i + t_i \beta_i)$. If $s_i \ne 0$, take $y = \beta_i$, with $x y = s_i \gamma$. If $t_i \ne 0$, take $y = \alpha_i$, with $x y = - t_i \gamma$.
2. Suppose $M_g \simeq X \vee Y$. By @prop:cup-wedge, $H^*(M_g)$ in positive degrees is $H^*(X) \oplus H^*(Y)$, and products across vanish. Since $H^2 \cong \mathbb{Z}$, one of $H^2(X)$, $H^2(Y)$ is $0$, say $H^2(Y) = 0$. Then $\tilde{H}^*(Y) = H^1(Y)$, and a class $x \ne 0$ there has $x \smile y \in H^2(Y) = 0$ for $y$ from $Y$, and $x \smile y = 0$ for $y$ from $X$. This contradicts part 1.
3. The map has the matrix of @prop:cup-surfaces, which has determinant $1$. So the rank is $2 g$.
:::

::: solution exr:cup-cpn-maps
1. Both have $\mathbb{Z}$ in the degrees $0, 2, 4, 6$. In $S^2 \times S^4$ the class $x = u \times 1$ of degree $2$ has $x^2 = 0$, but $\alpha^2 \ne 0$ in $\mathbb{C}P^3$.
2. $f^* \alpha \in H^2(S^4) = 0$, so $f^*(\alpha^2) = (f^* \alpha)^2 = 0$, and $\alpha^2$ generates $H^4$.
3. The pair $(\mathbb{C}P^2, \mathbb{C}P^1)$ is good and $H^3(\mathbb{C}P^1) = H^4(\mathbb{C}P^1) = 0$, so $q^*$ is an isomorphism on $H^4$, as in Section 10.5. If $q s \simeq 1$, then $s^* q^* = 1$ on $H^4(S^4) \cong \mathbb{Z}$. But $s^* = 0$ on $H^4$ by part 2.
:::

::: solution exr:cup-s1xs2
1. The basis is $1$, $x = u \times 1$, $y = 1 \times v$ and $x y = u \times v$, in the degrees $0, 1, 2, 3$, with $x^2 = y^2 = 0$.
2. Both have $\mathbb{Z}$ in each degree from $0$ to $3$, by @thm:cup-kunneth and @eq:exc-wedge.
3. In the wedge the product of the classes of degree $1$ and $2$ is $0$ by @prop:cup-wedge. Both fundamental groups are $\mathbb{Z}$, by @prop:fgrp-product, @prop:svk-wedge and @prop:fgrp-sphere.
:::

::: solution exr:cup-torus-degree
1. $f^* \gamma = f^* \alpha \smile f^* \beta = k n \, \alpha \beta + l m \, \beta \alpha = (k n - l m) \gamma$, using $\alpha^2 = \beta^2 = 0$.
2. Then $k = n = 1$ and $l = m = 0$.
3. The map $(z, w) \mapsto (z^5, w)$ has $f^* \alpha = 5 \alpha$ and $f^* \beta = \beta$.
:::

::: solution exr:cup-compute
1. `TestLeibniz` and `TestAssociativeUnit` in `cup_test.go` check the two identities on random cochains of all the running complexes, with $m = 0$, $2$ and $5$.
2. For the torus the tests find the antisymmetric matrix of rank $2$, and for $M_2$ the block matrix of @prop:cup-surfaces, modulo $2$ and $3$. Modulo $2$ they find the matrix $(1)$ for $\mathbb{R}P^2$ and a matrix of rank $2$ with a nonzero diagonal entry for the Klein bottle. The bases differ from Section 10.3, so the matrices are congruent to those of the text. Modulo $3$ both spaces have $H^2 = 0$ by @thm:coh-uct, since $H_2 = 0$ and $\operatorname{Ext}(\mathbb{Z}/2, \mathbb{Z}/3) = 0$, so `Table` finds no generator of $H^2$ and returns an error.
3. The matrix has rank $3$. The quotient map that collapses the two diagonals of the hexagon sends $N_3$ onto a wedge of three copies of $\mathbb{R}P^2$. As for $M_g$, the dual basis $x_1, x_2, x_3$ has $x_i^2$ the generator and $x_i x_j = 0$ for $i \ne j$, so the matrix is the identity.
:::

::: solution exr:cup-lean-square
The first statement is `ExteriorAlgebra.ι_sq_zero`. For the second, expand $(x + y)^2 = 0$ and drop the squares. This leaves $x y + y x = 0$.

```lean
import Mathlib.LinearAlgebra.ExteriorAlgebra.Basic

example {M : Type*} [AddCommGroup M] [Module ℤ M] (x : M) :
    ExteriorAlgebra.ι ℤ x * ExteriorAlgebra.ι ℤ x = 0 := by
  exact ExteriorAlgebra.ι_sq_zero x

example {M : Type*} [AddCommGroup M] [Module ℤ M] (x y : M) :
    ExteriorAlgebra.ι ℤ x * ExteriorAlgebra.ι ℤ y =
      -(ExteriorAlgebra.ι ℤ y * ExteriorAlgebra.ι ℤ x) := by
  have h := ExteriorAlgebra.ι_sq_zero (R := ℤ) (x + y)
  simp only [map_add, add_mul, mul_add, ExteriorAlgebra.ι_sq_zero, zero_add, add_zero] at h
  exact eq_neg_of_add_eq_zero_right h
```
:::

::: solution exr:cup-commutative-proof
1. $n(n+1)/2 - (n-1)n/2 = n$. With $j = n - i$, the term $i$ of $\partial \kappa \sigma$ has the sign $\varepsilon_n (-1)^i$, and the term $j$ of $\kappa \partial \sigma$ has $\varepsilon_{n-1} (-1)^{n-i}$. These agree since $(-1)^i = (-1)^{n} (-1)^{n-i}$ and $\varepsilon_n = (-1)^n \varepsilon_{n-1}$.
2. Expand: $(p+q)(p+q+1) = p(p+1) + q(q+1) + 2 p q$. The reversed simplex has the vertices $v_{p+q}, \ldots, v_0$. Its first $q + 1$ vertices are $v_{p+q}, \ldots, v_p$ and its last $p + 1$ are $v_p, \ldots, v_0$.
3. $D \sigma = \sigma_\sharp b$ is a chain on the image of $\sigma$, so it lies in $A$ when $\sigma$ does. Then $\kappa$, $D$ and the identity act on $C_\bullet(X) / C_\bullet(A)$, and the relative cochains are the duals of this quotient. Steps 3 and 4 hold word for word.
:::

::: solution exr:cup-rpn-proof
1. $\mathbb{R}P^n / \mathbb{R}P^{n-1} \cong S^n$ by @prop:cw-projective, so $H^k(\mathbb{R}P^n, \mathbb{R}P^{n-1}; \mathbb{Z}/2) = 0$ for $k < n$. For $k < n - 1$ the sequence of the pair gives the claim. For $k = n - 1$ it gives an injective map between groups $\mathbb{Z}/2$ (@prop:coh-rpn), hence a bijective one. As for $\mathbb{C}P^n$, it is enough to show that a product of generators in the degrees $i$ and $n - i$ is the generator in degree $n$.
2. With real coordinates, $P = \{ x_{i+1} = \cdots = x_n = 0 \}$ and $Q = \{ x_0 = \cdots = x_{i-1} = 0 \}$ meet in $x = [e_i]$. Let $A = X \setminus Q$, $B = X \setminus P$, $U = \{ x_i \ne 0 \} \cong \mathbb{R}^i \times \mathbb{R}^{n-i}$. The diagram is @eq:cup-projective-diagram with the degrees $i$, $n - i$, $n$ and $\mathbb{Z}/2$ coefficients.
3. The retractions by scaling hold as before, with $A \simeq \mathbb{R}P^{i-1}$, $B \simeq \mathbb{R}P^{n-i-1}$ and $X \setminus x \simeq \mathbb{R}P^{n-1}$, whose $\mathbb{Z}/2$ cohomology vanishes above their dimensions. So the vertical maps are isomorphisms by the same arguments. The proof of @lem:cup-local works with $\mathbb{Z}/2$ coefficients, since @thm:cup-kunneth holds over the field $\mathbb{Z}/2$. So $\alpha^i \alpha^{n-i}$ generates $H^n$.
:::

::: solution exr:cup-borsuk-ulam-proof
1. An odd map $g \colon S^n \to S^{n-1} \subseteq \mathbb{R}^n$ would have a point with $g(x) = g(-x) = -g(x)$, so $g(x) = 0$, which is not on the sphere.
2. Part 2 gives $x$ with $f(x) = f(-x)$. If $d(x, F_i) = 0$ for some $i \le n$, then $x$ and $-x$ both lie in the closed set $F_i$. Otherwise neither lies in $F_1, \ldots, F_n$, so both lie in $F_{n+1}$.
3. Part 2 gives $g(x) = g(-x) = -g(x)$, so $g(x) = 0$.
:::

::: solution exr:cup-ham-sandwich
1. The sets $A_i \cap S_u$ and $A_i \cap S_v$ differ by a subset of $A_i \cap (S_u \triangle S_v)$.
2. Let $u' \ne 0$. For $|x| \le r$ the value $v' \cdot x - v_0$ tends to $u' \cdot x - u_0$ uniformly, so the symmetric difference lies in a slab $|u' \cdot x - u_0| \le \eta$ for $v$ near $u$, with $\eta \to 0$. The slab meets the ball in a volume that tends to $0$. For $u = (1, 0)$, the ball lies in $S_v$ when $|v'| r < v_0$, which holds near $u$, so $f(v) = f(u)$. The case $(-1, 0)$ is the same with empty sets.
3. Put a disc of radius $\varepsilon$ round each point and apply the theorem for $n = 2$. As $\varepsilon \to 0$, a subsequence of the lines converges, since the lines meet a fixed disc. A point at a positive distance from the limit line lies on one side for small $\varepsilon$. So each open side contains at most half of the points of each set, and the points on the line can be assigned to make halves.
:::

::: solution exr:cup-tn-cover
1. By @prop:cup-tn, $\alpha_1 \cdots \alpha_n$ is the basis element $\alpha_S$ of $H^n(T^n) \cong \mathbb{Z}$ with $S = \{ 1, \ldots, n \}$, so it is not $0$. A product of $n + 1$ classes of positive degree has degree at least $n + 1$, and $H^k(T^n) = 0$ for $k > n$.
2. Let $i \colon U \to X$ be the inclusion and $c$ a constant map homotopic to it. By part 2 of @thm:cup-properties, $i^* = c^*$, which factors through the cohomology of a point, $0$ in degree $k \ge 1$. So $i^* a = 0$, and the exact sequence $H^k(X, U) \to H^k(X) \to H^k(U)$ of @thm:coh-cohomology-axioms gives the class.
3. Let $a_1, \ldots, a_m$ have positive degrees, and lift each $a_i$ to $b_i \in H^*(X, U_i; R)$ by part 2. By @eq:cup-relative applied $m - 1$ times, $b_1 \cdots b_m$ lies in $H^*(X, U_1 \cup \cdots \cup U_m; R) = H^*(X, X; R) = 0$. The relative product agrees with the absolute one after the maps $j^*$, so $a_1 \cdots a_m = 0$. For $T^n$ the product $\alpha_1 \cdots \alpha_n$ of $n$ classes is not $0$, by part 1.
:::

::: solution exr:cup-whitney1938b
1. Take the orders $0 < 1 < 2 < 3$ and $3 < 2 < 1 < 0$, and let $\varphi = \{ 0, 1 \}^*$ and $\psi = \{ 1, 2 \}^*$. For the first order, $(\varphi \smile \psi)(\{ 0, 1, 2 \}) = 1$. For the second, the triangle is $[2, 1, 0]$ with the front edge $\{ 1, 2 \}$ and the back edge $\{ 0, 1 \}$, and the value is $0$.
2. The orders give Delta complexes $X_1$ and $X_2$ with the same simplices. A simplex $s$ is $[w_0, \ldots, w_n]$ in $X_1$ and $[w_{\pi(0)}, \ldots, w_{\pi(n)}]$ in $X_2$, for a permutation $\pi = \pi_s$. The map $c(s) = \operatorname{sgn}(\pi_s) \, s$ is a chain isomorphism $C_\bullet(X_2) \to C_\bullet(X_1)$, since both complexes are the oriented chains of the same simplicial complex. So $c^\sharp$ identifies the cochain groups, with the signs $\operatorname{sgn}(\pi_s)$. The chain maps $\theta_2$ and $\theta_1 c$ to singular chains agree in degree $0$ and send $s$ to chains on $s$. As in Step 2 of @thm:cup-commutative, they are chain homotopic, so $\theta_2^* = c^* \theta_1^*$. By part 3 of @thm:cup-properties each $\theta_i^*$ carries the singular product to the product of its order, so $c^*$ carries the first product to the second in cohomology.
3. $\psi(\varphi \frown \sigma) = \varphi(\sigma | [v_0, \ldots, v_p]) \, \psi(\sigma | [v_p, \ldots, v_n])$, which is @eq:cup-cup.
:::

::: solution exr:cup-hopf1931
1. $h(z_1, z_2) = [1 : 0]$ means $z_2 = 0$, so $|z_1| = 1$. In the same way for $[0 : 1]$.
2. With $z_1 = x_1 + i x_2$ and $z_2 = x_3 + i x_4$, the projection from $(0, 0, -1, 0)$ is $(x_1, x_2, x_4) / (1 + x_3)$. It sends $C_1$ to the unit circle in the plane of the first two coordinates, and $C_2$ to the third axis. The axis meets the unit disc at its centre only.
3. On $S^3 \setminus C_1$, $z_2 \ne 0$. The maps $(z_1, z_2) \mapsto ((1 - t) z_1, z_2) / | \cdot |$ deformation retract it onto $C_2$. So $\pi_1(S^3 \setminus C_1) \cong \mathbb{Z}$, generated by $C_2$, and $C_2$ is not nullhomotopic there. Hopf's invariant of $h$ is the linking number $1$ of the two circles, and it agrees with $H(h) = \pm 1$ of @thm:cup-hopf-map.
:::
