---
title: Solutions
---

## Check yourself

::: answer chk:coh-examples
1. The values are $\delta g([0,1]) = 2$, $\delta g([1,2]) = -1$, $\delta g([0,2]) = 1$, $\delta g([3,4]) = 2$, $\delta g([4,5]) = -3$ and $\delta g([3,5]) = -1$. Around the inner triangle the sum is $2 - 3 + 1 = 0$, as for every coboundary.
2. It says nothing. The graph has no triangles, so there are no $2$-cochains, and $\delta f = 0$ holds for every function $f$ on the edges.
3. Let the vertices be $0, 1, 2, 3$, and let $f$ be a $1$-cocycle. Put $g(0) = 0$ and $g(i) = f([0, i])$ for $i = 1, 2, 3$. For $0 < i < j$ the cocycle condition on the triangle $[0, i, j]$ reads $f([i, j]) - f([0, j]) + f([0, i]) = 0$, so $f([i, j]) = g(j) - g(i)$. Also $f([0, i]) = g(i) - g(0)$. So $f = \delta g$.
:::

::: answer chk:coh-coefficients
1. By @lem:coh-tensor-rules, $\mathbb{Z}/4 \otimes \mathbb{Z}/6 \cong \mathbb{Z}/\gcd(4, 6) = \mathbb{Z}/2$, and $(\mathbb{Z} \oplus \mathbb{Z}/3) \otimes \mathbb{Z}/6 \cong \mathbb{Z}/6 \oplus \mathbb{Z}/3$.
2. Under $\mathbb{Z} \otimes \mathbb{Z}/2 \cong \mathbb{Z}/2$, $k \otimes b \mapsto k b$, the element $2 \otimes 1$ goes to $0$, so it is $0$. The group $2 \mathbb{Z}$ is isomorphic to $\mathbb{Z}$ by $2 k \mapsto k$, and this sends $2 \otimes 1$ to $1 \otimes 1$, which is not $0$. So the inclusion $2 \mathbb{Z} \to \mathbb{Z}$ is injective, but its tensor product with $\mathbb{Z}/2$ is $0$.
3. The chains with coefficients in $\mathbb{Z}/2$ are $\mathbb{Z}/2$ in degrees $0$ and $1$. The boundary of the edge is $v - v = 0$. So $H_0(S^1; \mathbb{Z}/2) \cong H_1(S^1; \mathbb{Z}/2) \cong \mathbb{Z}/2$, and the other groups are $0$.
:::

::: answer chk:coh-ext
1. By @prop:coh-ext-cyclic and @prop:coh-tor-cyclic, $\operatorname{Ext}(\mathbb{Z}/6 \oplus \mathbb{Z}, \mathbb{Z}/4) \cong \mathbb{Z}/\gcd(6, 4) \oplus 0 = \mathbb{Z}/2$, and $\operatorname{Tor}(\mathbb{Z}/6 \oplus \mathbb{Z}, \mathbb{Z}/4) \cong \mathbb{Z}/2$.
2. $\operatorname{Ext}(\mathbb{Z}/n, \mathbb{Q}) \cong \mathbb{Q}/n \mathbb{Q} = 0$, since each rational number is $n$ times another. $\operatorname{Tor}(\mathbb{Z}/n, \mathbb{Q})$ is the set of $x \in \mathbb{Q}$ with $n x = 0$, so it is $0$.
3. The map $\mathbb{Z} \to \mathbb{Z}/2 \oplus \mathbb{Z}/3$, $1 \mapsto (1, 1)$, is onto, since $(1, 1)$ has order $6$. Its kernel is $6 \mathbb{Z}$. So $0 \to \mathbb{Z} \xrightarrow{6} \mathbb{Z} \to \mathbb{Z}/2 \oplus \mathbb{Z}/3 \to 0$ is a free resolution.
:::

::: answer chk:coh-cohomology
1. The cochains are $\mathbb{Z}$ in degrees $0$ and $1$, and $\delta v^*$ is $v^*(\partial e) = v^*(v - v) = 0$ on the edge $e$. So $H^0(S^1) \cong H^1(S^1) \cong \mathbb{Z}$, and the other groups are $0$.
2. A $0$-cocycle is a function that is constant on each path component (@exr:coh-h0). So $H^0(X; \mathbb{Z}/3) \cong (\mathbb{Z}/3)^2$.
3. By @eq:coh-rp2-delta, $\delta (a^* + c^*) = (- \sigma^* + \tau^*) + (\sigma^* + \tau^*) = 2 \tau^*$. This is not $0$ with integer coefficients, so $a^* + c^*$ is not a cocycle. With coefficients in $\mathbb{Z}/2$ it is $0$, so $a^* + c^*$ is a cocycle.
:::

::: answer chk:coh-uct
1. By @eq:coh-uct-space, $H^0 \cong \mathbb{Z}$, $H^1 \cong \operatorname{Hom}(\mathbb{Z}^2 \oplus \mathbb{Z}/3, \mathbb{Z}) \cong \mathbb{Z}^2$, $H^2 \cong \operatorname{Hom}(\mathbb{Z}/4, \mathbb{Z}) \oplus \operatorname{Ext}(\mathbb{Z}^2 \oplus \mathbb{Z}/3, \mathbb{Z}) \cong \mathbb{Z}/3$ and $H^3 \cong \operatorname{Ext}(\mathbb{Z}/4, \mathbb{Z}) \cong \mathbb{Z}/4$. The groups $H^n$ for $n \ge 4$ are $0$.
2. With $G = \mathbb{Z}/2$, the cohomology is $\mathbb{Z}/2$, $(\mathbb{Z}/2)^2$, $\mathbb{Z}/2 \oplus 0$ and $\operatorname{Ext}(\mathbb{Z}/4, \mathbb{Z}/2) \cong \mathbb{Z}/2$ in degrees $0$ to $3$. By @thm:coh-uct-homology the homology is $\mathbb{Z}/2$, $(\mathbb{Z}/2)^2$, $\mathbb{Z}/4 \otimes \mathbb{Z}/2 \cong \mathbb{Z}/2$ and $\operatorname{Tor}(\mathbb{Z}/4, \mathbb{Z}/2) \cong \mathbb{Z}/2$ in degrees $0$ to $3$. The $\mathbb{Z}/3$ disappears in both.
3. Step 1 needs $B_{n-1}$ to be free, so that @eq:coh-uct-split splits and its dual is exact. Without free groups the theorem fails. The complex with $\mathbb{Z}/2$ in degree $0$ and $0$ elsewhere has $H_0 = \mathbb{Z}/2$, but its cochains with values in $\mathbb{Z}$ are all $0$. So $H^1 = 0$, while the formula gives $\operatorname{Ext}(\mathbb{Z}/2, \mathbb{Z}) \cong \mathbb{Z}/2$.
:::

::: answer chk:coh-computations
1. By @eq:coh-rpn, $H^k(\mathbb{R}P^5)$ is $\mathbb{Z}, 0, \mathbb{Z}/2, 0, \mathbb{Z}/2, \mathbb{Z}$ for $k = 0, \dots, 5$, and $H^k(\mathbb{R}P^6)$ is $\mathbb{Z}, 0, \mathbb{Z}/2, 0, \mathbb{Z}/2, 0, \mathbb{Z}/2$ for $k = 0, \dots, 6$. All higher groups are $0$.
2. By @exr:coh-lens with $d = \gcd(6, 4) = 2$, the groups are $\mathbb{Z}/4, \mathbb{Z}/2, \mathbb{Z}/2, \mathbb{Z}/4$ in degrees $0$ to $3$, and $0$ above.
3. By @eq:coh-uct-z, $H^1(N_3) \cong \mathbb{Z}^2$ and $H^2(N_3) \cong \mathbb{Z}/2$.
:::

::: answer chk:coh-circle-maps
1. The sphere $S^2$ is simply connected, so $H^1(S^2) \cong \operatorname{Hom}(\pi_1(S^2), \mathbb{Z}) = 0$ by @prop:coh-h1-hom. By @thm:coh-circle-maps the set $[S^2, S^1]$ has one element.
2. The map is $f_{3, -1}$ of @eq:coh-torus-map. Its winding along $a$ is $3$ and along $b$ is $-1$, so $\Theta[f]$ is the class that takes the values $3$ on $a$ and $-1$ on $b$.
3. $H^1(S^1 \vee S^1) \cong \mathbb{Z}^2$, so there are countably many classes, one for each pair of integers. A class is given by the degrees of the map on the two circles.
:::

## Exercises

::: solution exr:coh-tensor-zero
In any tensor product $a \otimes 0 = a \otimes (0 + 0) = 2 (a \otimes 0)$, so $a \otimes 0 = 0$, and in the same way $0 \otimes b = 0$. In $\mathbb{Z}/2 \otimes \mathbb{Z}/3$,
$$ a \otimes b = 3 (a \otimes b) - 2 (a \otimes b) = a \otimes 3 b - 2 a \otimes b = a \otimes 0 - 0 \otimes b = 0 . $$
The elements $a \otimes b$ generate the group, so it is $0$. For $\gcd(m, n) = 1$ choose integers $s$, $t$ with $s m + t n = 1$. Then $a \otimes b = s (m a \otimes b) + t (a \otimes n b) = 0$ for $a \in \mathbb{Z}/m$ and $b \in \mathbb{Z}/n$.
:::

::: solution exr:coh-h0
There are no $(-1)$-cochains, so $H^0(X; G)$ is the group of $0$-cocycles. A $0$-cochain is a function $\varphi$ from the points of $X$ to $G$. For a singular $1$-simplex $\sigma$, a path, $(\delta \varphi)(\sigma) = \varphi(\sigma(1)) - \varphi(\sigma(0))$. So $\varphi$ is a cocycle if and only if it takes the same value at the two ends of each path, that is, if it is constant on each path component.

The space $X = \{ 0 \} \cup \{ 1/k : k \ge 1 \}$ is countable, and a path in it is constant, since its image is connected. So each point is a path component. Then $H_0(X)$ is free on the countable set $X$, so it is countable. But $H^0(X; \mathbb{Z})$ is the group of all functions $X \to \mathbb{Z}$, and already the functions with values in $\{ 0, 1 \}$ form an uncountable set.
:::

::: solution exr:coh-delta-squared
Write $g_i = g(i)$. Then $\delta g$ takes the values $g_1 - g_0$ on $[0, 1]$, $g_2 - g_1$ on $[1, 2]$ and $g_2 - g_0$ on $[0, 2]$. On the triangle,
$$ \delta \delta g ([0, 1, 2]) = (g_2 - g_1) - (g_2 - g_0) + (g_1 - g_0) = 0 . $$
In general, $\delta \delta \varphi = \varphi \circ \partial \circ \partial = \varphi \circ 0 = 0$ for each cochain $\varphi$.
:::

::: solution exr:coh-lean-hom
The element $1 \in \mathbb{Z}/2$ satisfies $1 + 1 = 0$. So $2 f(x) = f(x + x) = f(0) = 0$ in $\mathbb{Z}$ for each $x$, and $f(x) = 0$.

```lean
import Mathlib.Data.ZMod.Basic
import Mathlib.Tactic

example (f : ZMod 2 →+ ℤ) : f = 0 := by
  apply AddMonoidHom.ext
  intro x
  have hx : x + x = 0 := by
    revert x
    decide
  have h : f x + f x = 0 := by
    rw [← map_add, hx, map_zero]
  rw [AddMonoidHom.zero_apply]
  omega
```
:::

::: solution exr:coh-sphere-wedge
The space $S^2 \vee S^4$ has a CW structure with one cell in each of the dimensions $0$, $2$ and $4$. No two cells are in adjacent dimensions, so all cellular boundaries are $0$. By @thm:cell-cellular-singular, $H_n(S^2 \vee S^4)$ is $\mathbb{Z}$ for $n = 0, 2, 4$ and $0$ otherwise. By @prop:coh-free-case, $H^n(S^2 \vee S^4)$ is $\mathbb{Z}$ for $n = 0, 2, 4$ and $0$ otherwise. The torus has $H_n = \mathbb{Z}, \mathbb{Z}^2, \mathbb{Z}$ for $n = 0, 1, 2$ (@prop:cell-surfaces), so $H^n(S^1 \times S^1)$ is $\mathbb{Z}, \mathbb{Z}^2, \mathbb{Z}$.

By @prop:cell-cpn, $\mathbb{C}P^2$ also has one cell in each of the dimensions $0$, $2$, $4$, and the same groups. So the cohomology groups do not tell the two spaces apart. They are not homotopy equivalent, but the proof needs the product on cohomology of the next chapter.
:::

::: solution exr:coh-ext-tor-cyclic
Use the resolution $0 \to \mathbb{Z} \xrightarrow{m} \mathbb{Z} \to \mathbb{Z}/m \to 0$. By the proof of @prop:coh-ext-cyclic, $\operatorname{Ext}(\mathbb{Z}/m, \mathbb{Z}/n) \cong (\mathbb{Z}/n) / m (\mathbb{Z}/n)$. The subgroup $m (\mathbb{Z}/n)$ is generated by $d$, so the quotient is cyclic of order $d$. It is generated by the class of the homomorphism $F_1 = \mathbb{Z} \to \mathbb{Z}/n$ with $1 \mapsto 1$. By @prop:coh-tor-cyclic, $\operatorname{Tor}(\mathbb{Z}/m, \mathbb{Z}/n)$ is the set of $x \in \mathbb{Z}/n$ with $m x = 0$. These are the multiples of $n/d$, a cyclic group of order $d$ generated by $n/d$.

For the second part, write $A \cong \mathbb{Z}^b \oplus \mathbb{Z}/t_1 \oplus \cdots \oplus \mathbb{Z}/t_s$ (@thm:fab-structure). By @prop:coh-tor-cyclic, $\operatorname{Tor}(\mathbb{Z}, \mathbb{Q}/\mathbb{Z}) = 0$, and $\operatorname{Tor}(\mathbb{Z}/t, \mathbb{Q}/\mathbb{Z})$ is the set of $x \in \mathbb{Q}/\mathbb{Z}$ with $t x = 0$. This set is generated by the class of $1/t$, and it is cyclic of order $t$. So $\operatorname{Tor}(A, \mathbb{Q}/\mathbb{Z}) \cong \mathbb{Z}/t_1 \oplus \cdots \oplus \mathbb{Z}/t_s$, which is the torsion subgroup of $A$.
:::

::: solution exr:coh-klein
With coefficients in $\mathbb{Z}/2$ the signs disappear. Each of $\delta a^*$, $\delta b^*$ and $\delta c^*$ is $\sigma^* + \tau^*$, and $\delta v^* = 0$. So $H^0(K; \mathbb{Z}/2) \cong \mathbb{Z}/2$. The cochain $x a^* + y b^* + z c^*$ is a cocycle when $x + y + z = 0$ in $\mathbb{Z}/2$. These cocycles form a group of order $4$, and there are no coboundaries in degree $1$. So $H^1(K; \mathbb{Z}/2) \cong (\mathbb{Z}/2)^2$, with the basis $a^* + c^*$, $a^* + b^*$. In degree $2$ the coboundaries are $0$ and $\sigma^* + \tau^*$, so $H^2(K; \mathbb{Z}/2) \cong \mathbb{Z}/2$, generated by the class of $\sigma^*$.

By @thm:coh-uct with $H_0(K) = \mathbb{Z}$, $H_1(K) = \mathbb{Z} \oplus \mathbb{Z}/2$ and $H_2(K) = 0$:
$$ H^1(K; \mathbb{Z}/2) \cong \operatorname{Hom}(\mathbb{Z} \oplus \mathbb{Z}/2, \mathbb{Z}/2) \cong (\mathbb{Z}/2)^2 , \qquad H^2(K; \mathbb{Z}/2) \cong \operatorname{Ext}(\mathbb{Z} \oplus \mathbb{Z}/2, \mathbb{Z}/2) \cong \mathbb{Z}/2 . $$
The two ways agree.
:::

::: solution exr:coh-lens
The cellular cochain complex of Section 9.6 with coefficients in $\mathbb{Z}/k$ is
$$ \mathbb{Z}/k \xrightarrow{0} \mathbb{Z}/k \xrightarrow{m} \mathbb{Z}/k \xrightarrow{0} \mathbb{Z}/k . $$
So $H^0$ and $H^3$ are $\mathbb{Z}/k$. $H^1$ is the kernel of multiplication by $m$ on $\mathbb{Z}/k$, the multiples of $k/d$, a group of order $d$. $H^2$ is $(\mathbb{Z}/k) / m (\mathbb{Z}/k)$, and $m (\mathbb{Z}/k)$ is generated by $d$, so $H^2 \cong \mathbb{Z}/d$. By @prop:coh-cellular these are the singular groups.

With @thm:coh-uct and $H_* = \mathbb{Z}, \mathbb{Z}/m, 0, \mathbb{Z}$: $H^1 \cong \operatorname{Hom}(\mathbb{Z}/m, \mathbb{Z}/k) \cong \mathbb{Z}/d$ (@prop:modh-hom-cyclic), $H^2 \cong \operatorname{Ext}(\mathbb{Z}/m, \mathbb{Z}/k) \cong \mathbb{Z}/d$, and $H^3 \cong \operatorname{Hom}(\mathbb{Z}, \mathbb{Z}/k) \cong \mathbb{Z}/k$.
:::

::: solution exr:coh-hom-z2-z
A homomorphism $f \colon \mathbb{Z}/2 \to \mathbb{Z}$ satisfies $2 f(1) = f(0) = 0$, so $f(1) = 0$ and $f = 0$. A homomorphism $\mathbb{Z}/2 \to \mathbb{Q}/\mathbb{Z}$ sends $1$ to an element $x$ with $2 x = 0$, that is, to $0$ or to the class of $1/2$. Both choices give homomorphisms, so $\operatorname{Hom}(\mathbb{Z}/2, \mathbb{Q}/\mathbb{Z}) \cong \mathbb{Z}/2$.

Here $H_0(\mathbb{R}P^2) = \mathbb{Z}$, $H_1(\mathbb{R}P^2) = \mathbb{Z}/2$ and $H_2(\mathbb{R}P^2) = 0$ (@prop:shom-rp2). In degree $1$, @thm:coh-uct gives the exact sequence $0 \to \operatorname{Ext}(\mathbb{Z}, \mathbb{Z}) \to H^1(\mathbb{R}P^2) \xrightarrow{\operatorname{ev}} \operatorname{Hom}(\mathbb{Z}/2, \mathbb{Z}) \to 0$. Both outer groups are $0$, the first since $\mathbb{Z}$ is free. So $H^1(\mathbb{R}P^2) = 0$. In degree $2$ the map $\operatorname{ev}$ goes to $\operatorname{Hom}(H_2(\mathbb{R}P^2), \mathbb{Z}) = 0$, so $H^2(\mathbb{R}P^2) \cong \operatorname{Ext}(\mathbb{Z}/2, \mathbb{Z}) \cong \mathbb{Z}/2$ by @prop:coh-ext-cyclic. With $G = \mathbb{Q}/\mathbb{Z}$, @thm:coh-uct gives $H^0 \cong \mathbb{Q}/\mathbb{Z}$ and
$$ H^1(\mathbb{R}P^2; \mathbb{Q}/\mathbb{Z}) \cong \operatorname{Hom}(\mathbb{Z}/2, \mathbb{Q}/\mathbb{Z}) \cong \mathbb{Z}/2 , \qquad H^2(\mathbb{R}P^2; \mathbb{Q}/\mathbb{Z}) \cong \operatorname{Ext}(\mathbb{Z}/2, \mathbb{Q}/\mathbb{Z}) . $$
The last group is $(\mathbb{Q}/\mathbb{Z}) / 2 (\mathbb{Q}/\mathbb{Z}) = 0$, since each element of $\mathbb{Q}/\mathbb{Z}$ is twice another. So with these coefficients the torsion appears in degree $1$, where $\operatorname{ev}$ detects it.
:::

::: solution exr:coh-mv-torus
Each of $A$, $B$ is an annulus, so it is homotopy equivalent to $S^1$, with $H^0 \cong H^1 \cong \mathbb{Z}$. The intersection is two annuli, with $H^0 \cong H^1 \cong \mathbb{Z}^2$. All $H^2$ of these spaces are $0$. The sequence of @thm:coh-cohomology-axioms reads
$$ 0 \to H^0(T) \to \mathbb{Z}^2 \xrightarrow{\alpha} \mathbb{Z}^2 \to H^1(T) \to \mathbb{Z}^2 \xrightarrow{\beta} \mathbb{Z}^2 \to H^2(T) \to 0 . $$
The map $\alpha$ is the difference of the two restrictions, $(x, y) \mapsto (x - y, x - y)$. The core circle of each component of $A \cap B$ is homotopic in $A$ to the core of $A$, and in $B$ to the core of $B$. With these cores oriented the same way, $\beta$ is also $(x, y) \mapsto (x - y, x - y)$. So $\ker \alpha \cong \mathbb{Z}$, $\operatorname{coker} \alpha \cong \mathbb{Z}$, $\ker \beta \cong \mathbb{Z}$ and $\operatorname{coker} \beta \cong \mathbb{Z}$. This gives $H^0(T) \cong \mathbb{Z}$ and $H^2(T) \cong \mathbb{Z}$, and a short exact sequence $0 \to \mathbb{Z} \to H^1(T) \to \mathbb{Z} \to 0$. It splits since the right group is free, so $H^1(T) \cong \mathbb{Z}^2$. This agrees with @prop:coh-free-case and $H_*(T) = \mathbb{Z}, \mathbb{Z}^2, \mathbb{Z}$.
:::

::: solution exr:coh-ext-compute
The package `examples/G5/cohomology` has the functions `Coker` and `ExtZ`, which apply the Smith normal form to $P$ and to $P^T$. Its functions `Ext` and `Tor` apply the gcd rules of @prop:coh-ext-cyclic and @prop:coh-tor-cyclic to each cyclic summand.

For $P$ with rows $(2, 4)$ and $(6, 8)$, the gcd of the entries is $2$ and the determinant is $-8$, so the Smith form is $\operatorname{diag}(2, 4)$. Then $A \cong \mathbb{Z}/2 \oplus \mathbb{Z}/4$, and $\operatorname{Ext}(A, \mathbb{Z}) \cong \operatorname{Ext}(A, \mathbb{Z}/4) \cong \operatorname{Tor}(A, \mathbb{Z}/4) \cong \mathbb{Z}/2 \oplus \mathbb{Z}/4$.

For $P$ with rows $(2, 0)$, $(0, 3)$ and $(0, 0)$, $A \cong \mathbb{Z}/2 \oplus \mathbb{Z}/3 \oplus \mathbb{Z}$, and $\operatorname{Ext}(A, \mathbb{Z}) \cong \mathbb{Z}^2 / P^T \mathbb{Z}^3 \cong \mathbb{Z}/2 \oplus \mathbb{Z}/3$. With $q = 4$, $\operatorname{Ext}(A, \mathbb{Z}/4) \cong \operatorname{Tor}(A, \mathbb{Z}/4) \cong \mathbb{Z}/2$, since $\gcd(3, 4) = 1$ and the free part contributes nothing.
:::

::: solution exr:coh-cohomology-compute
The method `Cohomology` of the package `examples/G5/cohomology` follows @alg:coh-coboundary, and `CohomologyModP` does the same with ranks over $\mathbb{Z}/p$. The function `UCT` follows @alg:coh-uct. The test `TestTwoMethods` runs both on the torus, $\mathbb{R}P^2$, the Klein bottle and $S^1 \vee S^1$ with the coefficients $\mathbb{Z}$, $\mathbb{Z}/2$, $\mathbb{Z}/3$ and $\mathbb{Z}/5$. The results are the table of Section 9.5. For the coefficients $\mathbb{Z}/3$ and $\mathbb{Z}/5$, the two nonorientable surfaces lose their torsion: $\mathbb{R}P^2$ gives $\mathbb{Z}/p, 0, 0$, and the Klein bottle gives $\mathbb{Z}/p, \mathbb{Z}/p, 0$. The same test compares the two methods on $\mathbb{R}P^5$, $\mathbb{R}P^6$, the cellular complexes of $L(4, r)$ and $L(5, r)$, and the test `TestProjective` checks @eq:coh-rpn for all $n \le 6$ from the cochains.
:::

::: solution exr:coh-uct-proof
Write $Z_n$, $B_n$ as in the proof of @thm:coh-uct. The sequence @eq:coh-uct-split splits, so $C_{n+1} = Z_{n+1} \oplus D_{n+1}$, and $\partial$ maps $D_{n+1}$ isomorphically onto $B_n$. By the Smith normal form (@thm:snf-smith) applied to the inclusion $B_n \subseteq Z_n$ of free groups of finite rank, there is a basis $z_1, \dots, z_k$ of $Z_n$ and integers $d_1, \dots, d_r \ge 1$ such that $d_1 z_1, \dots, d_r z_r$ is a basis of $B_n$. Let $c_i \in D_{n+1}$ be the element with $\partial c_i = d_i z_i$. Then the $c_i$ form a basis of $D_{n+1}$. Doing this in each degree writes $C$ as a direct sum of the complexes $\mathbb{Z} z_i$ for $i > r$, with $\mathbb{Z}$ in degree $n$, and $\mathbb{Z} c_i \xrightarrow{d_i} \mathbb{Z} z_i$ for $i \le r$.

For $\mathbb{Z}$ in degree $n$, the homology is $\mathbb{Z}$ in degree $n$, and the cohomology is $G = \operatorname{Hom}(\mathbb{Z}, G)$ in degree $n$. The theorem holds. For $\mathbb{Z} \xrightarrow{d} \mathbb{Z}$ in degrees $n + 1$ and $n$, the homology is $\mathbb{Z}/d$ in degree $n$. The cochains are $G \xrightarrow{d} G$ in degrees $n$ and $n + 1$. So $H^n = \{ g : d g = 0 \} \cong \operatorname{Hom}(\mathbb{Z}/d, G)$ and $H^{n+1} = G / d G \cong \operatorname{Ext}(\mathbb{Z}/d, G)$ by @prop:coh-ext-cyclic. The theorem holds again.

Homology, cohomology, $\operatorname{Hom}(\cdot, G)$ and $\operatorname{Ext}(\cdot, G)$ take finite direct sums to direct sums (@prop:coh-ext-cyclic for $\operatorname{Ext}$). So @eq:coh-uct holds for $C$.
:::

::: solution exr:coh-hom-ext-sequence
Since $F_0$ and $F_1$ are free, a homomorphism from $F_i$ is a free choice of values on a basis. So $\operatorname{Hom}(F_i, \cdot)$ takes the short exact sequence $0 \to G' \to G \to G'' \to 0$ to a short exact sequence. Regard $\operatorname{Hom}(F_0, G) \xrightarrow{r^*} \operatorname{Hom}(F_1, G)$ as a cochain complex in degrees $0$ and $1$. Then we have a short exact sequence of cochain complexes
$$ 0 \to \operatorname{Hom}(F, G') \to \operatorname{Hom}(F, G) \to \operatorname{Hom}(F, G'') \to 0 . $$
Its cohomology in degree $1$ is $\operatorname{Ext}(A, \cdot)$ by @def:coh-ext. In degree $0$ it is $\ker r^*$. A map $F_0 \to G$ that vanishes on $r(F_1) = \ker q$ factors through $q$, in one way. So $\ker r^* \cong \operatorname{Hom}(A, G)$. The long exact sequence @eq:coh-long-exact is the six-term sequence, and it ends with $0$ since the complexes are $0$ in degree $2$.

For a second resolution, @thm:coh-ext-well-defined with $\alpha = 1$ gives maps $f_0$, $f_1$. They induce a cochain map between the two complexes, for each coefficient group, and these maps commute with the maps of the coefficients. By the naturality of @eq:coh-long-exact the two six-term sequences match. By the theorem the maps on $\operatorname{Ext}$ are isomorphisms that do not depend on the choices, so the maps of the sequence do not depend on the resolution.

For $0 \to \mathbb{Z} \xrightarrow{n} \mathbb{Z} \to \mathbb{Z}/n \to 0$ the sequence reads
$$ 0 \to \operatorname{Hom}(A, \mathbb{Z}) \xrightarrow{n} \operatorname{Hom}(A, \mathbb{Z}) \to \operatorname{Hom}(A, \mathbb{Z}/n) \to \operatorname{Ext}(A, \mathbb{Z}) \xrightarrow{n} \operatorname{Ext}(A, \mathbb{Z}) \to \operatorname{Ext}(A, \mathbb{Z}/n) \to 0 . $$
For $A = \mathbb{Z}/m$ and $d = \gcd(m, n)$ it is $0 \to 0 \to 0 \to \mathbb{Z}/d \to \mathbb{Z}/m \xrightarrow{n} \mathbb{Z}/m \to \mathbb{Z}/d \to 0$.
:::

::: solution exr:coh-h1-direct
Let $\varphi$ be a $1$-cocycle. Three facts about singular simplices give the claims.

1. A constant $1$-simplex $\kappa_1$ is the boundary of the constant $2$-simplex $\kappa_2$, since $\partial \kappa_2 = \kappa_1 - \kappa_1 + \kappa_1$. So $\varphi(\kappa_1) = (\delta \varphi)(\kappa_2) = 0$.
2. A homotopy of paths with fixed ends, from $\lambda$ to $\lambda'$, is a map of a square. Cutting the square into two triangles gives a $2$-chain with boundary $\lambda - \lambda'$ plus constant $1$-simplices. So $\varphi(\lambda) = \varphi(\lambda')$.
3. For paths $\lambda$ and $\mu$ with $\lambda(1) = \mu(0)$ there is a singular $2$-simplex $\tau$ with the faces $\mu$, $\lambda \cdot \mu$ and $\lambda$, so that $\partial \tau = \mu - \lambda \cdot \mu + \lambda$. Then $\varphi(\lambda \cdot \mu) = \varphi(\lambda) + \varphi(\mu)$. With items 1 and 2, $\varphi(\bar{\lambda}) = - \varphi(\lambda)$ for the reverse path.

By items 2 and 3, $[\gamma] \mapsto \varphi(\gamma)$ is a well defined homomorphism $\pi_1(X, x_0) \to \mathbb{Z}$. If $\varphi = \delta g$, then $\varphi(\gamma) = g(x_0) - g(x_0) = 0$ for each loop, so the homomorphism depends only on the class of $\varphi$.

Choose for each $x \in X$ a path $\alpha_x$ from $x_0$ to $x$, with $\alpha_{x_0}$ constant. Suppose $\varphi(\gamma) = 0$ for all loops. For a path $\sigma$ from $x$ to $y$, the loop $\alpha_x \cdot \sigma \cdot \bar{\alpha}_y$ gives $\varphi(\sigma) = \varphi(\alpha_y) - \varphi(\alpha_x)$. So $\varphi = \delta g$ with $g(x) = \varphi(\alpha_x)$, and the map is injective. For onto, let $\psi \colon \pi_1(X, x_0) \to \mathbb{Z}$ be a homomorphism, and put $\varphi(\sigma) = \psi[\alpha_{\sigma(0)} \cdot \sigma \cdot \bar{\alpha}_{\sigma(1)}]$. For a singular $2$-simplex $\tau$, the three loops of its faces compose to a loop that is nullhomotopic through $\tau$, so $(\delta \varphi)(\tau) = 0$. For a loop $\gamma$ at $x_0$, $\varphi(\gamma) = \psi[\gamma]$.
:::

::: solution exr:coh-circle-graphs
Write $w(f) = (\deg (f \circ \gamma_e))_e$. A homotopy of maps gives a homotopy of the loops $f \circ \gamma_e$, so $w$ is defined on classes (@prop:fgrp-circle-classes). It is a homomorphism by @eq:coh-degree-product.

*Onto.* Given integers $n_e$, let $f = 1$ on $T$, and on the edge $e$ let $f$ wind $n_e$ times, as in step 1 of the proof of @thm:coh-circle-maps. Then $w(f) = (n_e)$.

*Injective.* Let $w(f) = 0$. By @thm:svk-graph-free each loop at $x_0$ is homotopic to a product of the loops $\gamma_e$ and their inverses. So $f \circ \gamma$ has degree $0$ for each loop $\gamma$, and it is nullhomotopic. A graph is path-connected and locally path-connected, so by @thm:covr-lifting-criterion $f$ lifts to $\tilde{f} \colon X \to \mathbb{R}$. Then $F_s = \exp \circ ((1 - s) \tilde{f})$ is a homotopy from $f$ to the constant map $1$.

The cochains of the graph are $\mathbb{Z}^V$ and $\mathbb{Z}^E$. Since $X$ is connected, $\ker \delta^0$ is the constants, so $\delta^0$ has rank $V - 1$. By @thm:coh-uct, $H^1(X) \cong \operatorname{Hom}(H_1(X), \mathbb{Z})$ is free, and its rank is $E - (V - 1)$. So both sides of @thm:coh-circle-maps are $\mathbb{Z}^{E - V + 1}$.
:::

::: solution exr:coh-alexander
If $\varphi$ and $\varphi'$ vanish on the small tuples of the covers $\mathcal{U}$ and $\mathcal{U}'$, then $\varphi + \varphi'$ vanishes on the small tuples of the cover by the sets $U \cap U'$. Each face of a $\mathcal{U}$-small tuple is $\mathcal{U}$-small, so $\delta \varphi$ is locally zero too. So the locally zero functions form a subcomplex.

A locally zero $0$-cochain vanishes at each point, since each point lies in a set of the cover. So the quotient in degree $0$ is $\bar{C}^0$, and $H^0_{AS}$ is the group of $\varphi \colon X \to G$ with $\delta \varphi$ locally zero. That means that there is an open cover $\mathcal{U}$ with $\varphi(x_1) = \varphi(x_0)$ whenever $x_0$ and $x_1$ lie in one set of $\mathcal{U}$. This holds exactly when $\varphi$ is locally constant.

On $X = \{ 0 \} \cup \{ 1/k \}$ a locally constant function is constant near $0$, so it takes the value $\varphi(0)$ at $1/k$ for all large $k$. Such a function is given by finitely many values, so $H^0_{AS}(X; \mathbb{Z})$ is countable. By @exr:coh-h0, $H^0(X; \mathbb{Z})$ is uncountable. The theory of Alexander sees the limit point $0$, and singular cohomology does not.
:::

::: solution exr:coh-group-extensions
Write the extension as $0 \to G \xrightarrow{i} E \xrightarrow{p} A \to 0$ and the resolution as $0 \to F_1 \xrightarrow{r} F_0 \xrightarrow{q} A \to 0$.

*The class.* Since $F_0$ is free, $q$ lifts to $f_0 \colon F_0 \to E$ with $p f_0 = q$ (@thm:modh-free-universal). Then $p f_0 r = q r = 0$, so $f_0 r = i f_1$ for one $f_1 \colon F_1 \to G$. Another lift is $f_0 + i g$ with $g \colon F_0 \to G$, and it changes $f_1$ to $f_1 + g r = f_1 + r^* g$. So the class of $f_1$ in $\operatorname{Ext}(A, G)$ is well defined. An equivalence of extensions carries lifts to lifts, so equivalent extensions give the same class. For the split extension $E = G \oplus A$ the lift $f_0 = (0, q)$ gives $f_1 = 0$.

*Onto.* Given $\phi \colon F_1 \to G$, let $E_\phi$ be the quotient of $G \oplus F_0$ by the elements $(\phi(x), - r(x))$. Let $i(g)$ be the class of $(g, 0)$, and let $p$ send the class of $(g, y)$ to $q(y)$. The map $p$ is well defined and onto. If $q(y) = 0$, then $y = r(x)$, and $(g, r(x))$ has the class of $(g + \phi(x), 0)$, so $\ker p = i(G)$. If $(g, 0) = (\phi(x), - r(x))$, then $r(x) = 0$, so $x = 0$ and $g = 0$, and $i$ is injective. The lift $f_0$ that sends $y$ to the class of $(0, y)$ gives $f_0 r = i \phi$. So $E_\phi$ has the class of $\phi$.

*Injective.* Given an extension $E$ with the lift $f_0$ and the map $f_1$, the map $E_{f_1} \to E$ that sends the class of $(g, y)$ to $i(g) + f_0(y)$ is well defined, since $i f_1 (x) - f_0 r(x) = 0$. It is the identity on $G$ and on $A$, so it is an isomorphism by @prop:exc-five-lemma. If two extensions have the same class, we can choose their lifts with the same $f_1$, so both are equivalent to $E_{f_1}$.

For $A = G = \mathbb{Z}/p$ and the resolution $\mathbb{Z} \xrightarrow{p} \mathbb{Z}$, take $\phi(1) = k$. For $k = 0$ the extension splits. For $k \ne 0$ the class $y$ of $(0, 1)$ has $p y$ equal to the class of $(0, p)$, which is $i(k) \ne 0$, so $E_\phi \cong \mathbb{Z}/p^2$. The $p$ extensions are the split one and, for $j = 1, \dots, p - 1$, the sequences $0 \to \mathbb{Z}/p \to \mathbb{Z}/p^2 \to \mathbb{Z}/p \to 0$ with the first map $1 \mapsto j p$ and the second map the reduction. They are not equivalent to each other, though their middle groups are isomorphic.
:::
