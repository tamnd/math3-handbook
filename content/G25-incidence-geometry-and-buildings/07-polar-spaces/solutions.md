---
title: Solutions
---

## Check yourself

::: answer chk:shlt-opening
1. Here $a = 0$, $b = 1$ and $c = 0$, so the conditions of @ex:shlt-tower-lines are $d_1^2 + d_2^2 = 1$ and $d_2 = 0$. So $d_1 = \pm 1$, and the lines are $(t, 1, t)$ and $(-t, 1, t)$. Both lie on the surface, since $t^2 + 1 = t^2 + 1$.
2. By @ex:shlt-grid there are $6^2 = 36$ points and $2 \cdot 6 = 12$ lines. The conic at infinity has $6$ points, so $30$ points have $w \ne 0$.
3. All points of $L$. The line $L$ itself joins $p$ to each of its points.
:::

::: answer chk:shlt-axioms
1. Exactly one. The grid has $4$ rows and $4$ columns, and the points collinear with $p$ are the points of its row and of its column. These are $4 + 4 - 1 = 7$ points, with $p$ itself.
2. P1 holds, since each line has $3$ points. P2 holds, since any two points are collinear, so each point sees all points of each line. P3 fails for the same reason.
3. It is a subspace by part 1 of @lem:shlt-span. It need not be singular. In the grid it is the line $xy$, which is singular. For $x_1 y_1 + x_2 y_2 + x_3 y_3$ on $F^6$, let $x = \langle e_1 \rangle$ and $y = \langle e_2 \rangle$. Then $\{x, y\}^\perp$ is the set of the singular points of $\langle e_1, e_2, e_3, f_3 \rangle$, by part 2 of @thm:shlt-forms. It contains $\langle e_3 \rangle$ and $\langle f_3 \rangle$, and $B(e_3, f_3) = 1$, so these two points are not collinear.
:::

::: answer chk:shlt-forms
1. On $\langle e_1, e_2 \rangle$ only $x_1$ and $x_2$ can be nonzero, so $Q = x_1 y_1 + x_2 y_2 = 0$. On $\langle e_1, f_2 \rangle$ only $x_1$ and $y_2$ can be nonzero, and again $Q = 0$. So both subspaces are totally singular of dimension $2$, and they are lines. They share the point $\langle e_1 \rangle$.
2. The pairs disjoint from $14$ are the pairs of $\{2, 3, 5, 6\}$. The lines are $\{14, 23, 56\}$, $\{14, 25, 36\}$ and $\{14, 26, 35\}$.
3. Take $w = f_1$. Then $B(e_1, f_1) = 1$ and $Q(f_1) = 0$, so $\alpha = -Q(w) = 0$ and $y = f_1$.
:::

::: answer chk:shlt-singular
1. The point $c$ lies on $L$ and on $M$, so $c$ is collinear with each point of $L$ and of $M$. But $u \not\sim c$.
2. Two points. The row of $x$ meets the column of $y$ in one point, and the column of $x$ meets the row of $y$ in one point. These points are different, since $x \not\sim y$. No other point is collinear with both.
3. The point $w$ lies in $Y = X^\perp \cap y^\perp$, so $w \sim X$. Also $w \sim h$ by the choice of $w$. If $w \in Xh$, then $w \perp Xh$ by the convention. Otherwise $w$ is collinear with the two points $X$ and $h$ of the line $Xh$, and P2 gives $w \perp Xh$.
:::

::: answer chk:shlt-maximal
1. The point $13$ is disjoint from $56$ only, so $H = \{56\}$. The line $W$ through $13$ and $56$ is $\{13, 24, 56\}$.
2. For example $\{13, 25, 46\}$. None of its pairs is $12$, $34$ or $56$.
3. By @prop:shlt-residue the residue of a point $p$ is a polar space of rank $2$. A singular plane is a projective plane with three points on each line, so it has three lines through $p$. So each line of the residue has $3$ points, and $s = 2$. Each point of the residue, a line through $p$, lies on exactly three planes, so $t = 2$. By @ex:shlt-small the residue has $3 \cdot 5 = 15$ points. So $15$ lines go through $p$.
:::

::: answer chk:shlt-counts
1. Here $n = 2$ and $e = 1$. There are $(9 - 1)(9 + 1)/2 = 40$ points and $(3 + 1)(9 + 1) = 40$ lines. Each line has $4$ points, so $40 \cdot 4 / 40 = 4$ lines go through a point.
2. The map $\sigma$ must be an automorphism of order $2$ of $\mathbb{F}_q$. The group of the automorphisms of $\mathbb{F}_{p^k}$ is cyclic of order $k$, and it has an element of order $2$ only if $k$ is even. So $q = p^k$ is a square.
3. With $e = 0$ the formula gives $M_n = (1 + 1)(q + 1)(q^2 + 1) \cdots (q^{n - 1} + 1)$. For $n = 2$ this is $2(q + 1)$, the number of rows and columns of the grid.
:::

::: answer chk:shlt-klein
1. Each of the $3$ points of $L$ lies on $7$ lines, and one of them is $L$. So $3 \cdot 6 = 18$ lines meet $L$ in one point. In the Klein quadric, the lines through the point $\kappa(L)$ are the points of its residue. By @ex:shlt-residue-grid there are $9$ of them, and each has $2$ points other than $\kappa(L)$. This gives $9 \cdot 2 = 18$ points collinear with $\kappa(L)$, and by part 2 of @thm:shlt-klein they are the images of the lines that meet $L$.
2. The bilinear form is $B(x, x') = x_{12} x'_{34} + x_{34} x'_{12} - x_{13} x'_{24} - x_{24} x'_{13} + x_{14} x'_{23} + x_{23} x'_{14}$. So $B(e_{12}, e_{13}) = 0$ and $B(e_{12}, e_{34}) = 1$. The vectors give the lines $\langle e_1, e_2 \rangle$, $\langle e_1, e_3 \rangle$ and $\langle e_3, e_4 \rangle$. The first two meet in $\langle e_1 \rangle$, the last two meet in $\langle e_3 \rangle$, and the first and the last are skew.
3. $\mathcal{M} = \{\langle e_1 \rangle, \langle f_1 \rangle\}$. Here $c(\langle e_1 \rangle, \langle f_1 \rangle) = 1$ is odd, so the classes are $\{\langle e_1 \rangle\}$ and $\{\langle f_1 \rangle\}$. This agrees with part 4, since $n = 1$ is odd.
4. A plane meets $U$ in a line if and only if $c = 1$, so it is in the other family. By part 3 of @thm:shlt-two-families each line of $U$ lies in exactly one such plane, and different lines give different planes. The plane $U$ over $\mathbb{F}_3$ has $13$ lines, so $13$ planes meet $U$ in a line.
:::

::: answer chk:shlt-classification
1. The alternating family is symplectic. The two Hermitian families are unitary. The hyperbolic, parabolic and elliptic families are orthogonal.
2. The grid has rank $2$, and the theorem needs rank at least $4$.
3. Each element $x + \sigma(x) = 2x$ is $0$, so $K_0 = \{0\}$.
:::

## Exercises

::: solution exr:shlt-tower-point
Here $a = b = c = 1$, so the conditions of @ex:shlt-tower-lines are $d_1^2 + d_2^2 = 1$ and $d_1 + d_2 = 1$. Put $d_2 = 1 - d_1$ into the first one. This gives $2 d_1^2 - 2 d_1 = 0$, so $d_1 = 0$ or $d_1 = 1$. The lines are $(1, 1 + t, 1 + t)$ and $(1 + t, 1, 1 + t)$. For the first one, $1 + (1 + t)^2 = (1 + t)^2 + 1$, and the second one is the same with $x$ and $y$ exchanged.
:::

::: solution exr:shlt-grid-two
1. The points of $\mathbf{P}^1(\mathbb{F}_2)$ are $(1 : 0)$, $(0 : 1)$ and $(1 : 1)$. The image of $((a : b), (c : d))$ is $(ac : bd : ad : bc)$. The rows are:

    - for $(a : b) = (1 : 0)$: $(1 : 0 : 0 : 0)$, $(0 : 0 : 1 : 0)$, $(1 : 0 : 1 : 0)$;
    - for $(a : b) = (0 : 1)$: $(0 : 0 : 0 : 1)$, $(0 : 1 : 0 : 0)$, $(0 : 1 : 0 : 1)$;
    - for $(a : b) = (1 : 1)$: $(1 : 0 : 0 : 1)$, $(0 : 1 : 1 : 0)$, $(1 : 1 : 1 : 1)$.

    The columns are:

    - for $(c : d) = (1 : 0)$: $(1 : 0 : 0 : 0)$, $(0 : 0 : 0 : 1)$, $(1 : 0 : 0 : 1)$;
    - for $(c : d) = (0 : 1)$: $(0 : 0 : 1 : 0)$, $(0 : 1 : 0 : 0)$, $(0 : 1 : 1 : 0)$;
    - for $(c : d) = (1 : 1)$: $(1 : 0 : 1 : 0)$, $(0 : 1 : 0 : 1)$, $(1 : 1 : 1 : 1)$.

2. The point $p$ is on the first row and on the first column. With $B$ as in @ex:shlt-grid, $B(p, X') = v'_1$, so a point of the quadric is collinear with $p$ if and only if its coordinate $v_1$ is $0$. On the second row this is $(0 : 0 : 0 : 1)$, on the third row $(1 : 0 : 0 : 1)$, on the second column $(0 : 0 : 1 : 0)$, and on the third column $(1 : 0 : 1 : 0)$. In each case exactly one point, as in the grid property.
:::

::: solution exr:shlt-symmetric-char-two
1. Since $x_i^2 = x_i$ in $\mathbb{F}_2$, we have $B(x, x) = x_1 + x_2$. So the vectors are $(0, 0)$ and $(1, 1)$. They form a subspace, and $B((1, 1), (1, 1)) = 0$.
2. In characteristic $2$ we have $B(x + y, x + y) = B(x, x) + 2 B(x, y) + B(y, y) = B(x, x) + B(y, y)$, and $B(\lambda x, \lambda x) = \lambda^2 B(x, x)$. So sums and multiples of such vectors are such vectors, and they form a subspace. On it $B(x, x) = 0$ for each $x$, and this is the definition of an alternating form.
:::

::: solution exr:shlt-anisotropic
1. $Q(1, 0) = 1$, $Q(0, 1) = 1$ and $Q(1, 1) = 1 + 1 + 1 = 1$. The bilinear form is $B((x, y), (x', y')) = 2 x x' + x y' + x' y + 2 y y' = x y' + x' y$. A vector $(x, y)$ with $B((x, y), V) = 0$ has $y = B((x, y), (1, 0)) = 0$ and $x = B((x, y), (0, 1)) = 0$.
2. A polynomial of degree $2$ is irreducible if and only if it has no root. Here $0^2 + 0 + 1 = 1$ and $1^2 + 1 + 1 = 1$.
3. The coordinates split $V$ into the two hyperbolic planes of $x_1 y_1$ and $x_2 y_2$ and the plane $W_0$ of $x_0, y_0$, and $W_0$ has no singular vector other than $0$. By part 3 of @lem:shlt-split, applied twice, the rank is $2$. So $m = 6 = 2n + 2$, and the form is elliptic with $e = 2$. It is the form of the program with $a = b = 1$. By @thm:shlt-counts it has $(4 - 1)(8 + 1) = 27$ singular points and $(4 + 1)(8 + 1) = 45$ lines.
:::

::: solution exr:shlt-odd-char
1. If $Q(U) = 0$, then $B(u, u') = Q(u + u') - Q(u) - Q(u') = 0$ for $u, u' \in U$. Conversely, $B(u, u) = Q(2u) - 2 Q(u) = 2 Q(u)$. So $B(U, U) = 0$ gives $Q(u) = B(u, u) / 2 = 0$.
2. If $B(x, V) = 0$, then $Q(x) = B(x, x) / 2 = 0$. So "no $x \ne 0$ has $Q(x) = 0$ and $B(x, V) = 0$" says the same as "no $x \ne 0$ has $B(x, V) = 0$".
:::

::: solution exr:shlt-count-p5
Here $n = 3$, $e = 0$ and $q = 3$. By @thm:shlt-counts there are $(27 - 1)(9 + 1)/2 = 130$ singular points and $(1 + 1)(3 + 1)(9 + 1) = 80$ singular planes. The lines through a point $\langle x \rangle$ correspond to the singular points of $W$, as in @sec:shlt-counts, and $W$ is the grid over $\mathbb{F}_3$ with $16$ points. So $16$ lines go through each point. Each line has $4$ points, so there are $130 \cdot 16 / 4 = 520$ lines. Each plane has $13$ lines, and each line lies in exactly two planes by part 1 of @thm:shlt-two-families. So there are $80 \cdot 13 / 2 = 520$ lines again.
:::

::: solution exr:shlt-alternating-even
We apply @lem:shlt-split as often as possible. Each application is possible while there is a singular vector $x \ne 0$, and it splits off a hyperbolic plane. We get $V = P_1 \oplus \dots \oplus P_r \oplus W_0$, where $r$ is the largest dimension of a totally singular subspace, by part 3 of the lemma. By part 2 the form on $W_0$ is again alternating, and $W_0$ has no singular vector other than $0$. But for an alternating form each vector is singular. So $W_0 = 0$ and $m = 2r$.
:::

::: solution exr:shlt-hermitian-line
1. We have $B(x, x) = N(x_1) + N(x_2)$ with $N(t) = t^{s + 1}$. If $x_2 = 0$, then $N(x_1) = 0$ and $x = 0$. So each singular point has a vector with $x_2 = 1$, and it is singular if and only if $N(x_1) = -1$. By @sec:shlt-counts the map $N$ is a homomorphism from $\mathbb{F}_q^\times$ onto $\mathbb{F}_s^\times$, and $-1 \in \mathbb{F}_s^\times$. So it takes the value $-1$ exactly $(q - 1)/(s - 1) = s + 1$ times. So there are $s + 1$ singular points. The theorem with $n = 1$ and $e = \frac{1}{2}$ gives $(q - 1)(q^{1/2} + 1)/(q - 1) = s + 1$.
2. For $q = 4$ we have $s = 2$ and $N(t) = t^3 = 1$ for each $t \ne 0$, and $-1 = 1$. So the singular points are $\langle (t, 1) \rangle$ with $t \ne 0$. These are the $3$ points $\langle (1, 1) \rangle$, $\langle (\omega, 1) \rangle$ and $\langle (\omega^2, 1) \rangle$, where $\omega^2 = \omega + 1$.
:::

::: solution exr:shlt-line-count
1. Let $\langle x \rangle$ be a singular point, and take $y$ and $W$ as in @lem:shlt-split. A line through $\langle x \rangle$ is a totally singular subspace $U$ of dimension $2$ with $x \in U$, so $U \subseteq x^\perp = \langle x \rangle \oplus W$. As in the proof of @thm:shlt-counts, with $2$ in the place of $n$, the map $U \mapsto \pi(U)$ is a bijection onto the totally singular subspaces of dimension $1$ of $W$. The form on $W$ has the rank $n - 1$ and the same $e$, so $W$ has $P_{n - 1}$ singular points.
2. We count the pairs of a singular point and a line through it. Each line has $q + 1$ points, so the number $L$ of lines satisfies $L (q + 1) = P_n P_{n - 1}$.
3. Here $q = 2$, $n = 3$ and $e = 1$. So $P_3 = (8 - 1)(8 + 1) = 63$, $P_2 = (4 - 1)(4 + 1) = 15$, there are $63 \cdot 15 / 3 = 315$ lines, and there are $(2 + 1)(4 + 1)(8 + 1) = 135$ singular planes.
:::

::: solution exr:shlt-dual-basis
1. $U + U'$ has the dimension $n + n - 0 = 2n$, so it is $V$, and the sum is direct.
2. The map $\varphi : U' \to U^*$ with $\varphi(u')(u) = B(u, u')$ is linear. If $\varphi(u') = 0$, then $u' \in U^\perp = U$, so $u' \in U \cap U' = 0$. So $\varphi$ is one-to-one, and it is onto, since both spaces have the dimension $n$. Let $u'_j$ be the preimage of the $j$-th vector of the dual basis of $u_1, \dots, u_n$.
3. Let $v = \sum_i a_i u_i + \sum_j b_j u'_j$. Then
$$ Q(v) = Q\Big( \sum_i a_i u_i \Big) + Q\Big( \sum_j b_j u'_j \Big) + B\Big( \sum_i a_i u_i, \sum_j b_j u'_j \Big) = 0 + 0 + \sum_i a_i b_i. $$
:::

::: solution exr:shlt-four-lines
1. With $u = (1, 0, 0, 1)$ and $v = (0, 1, -1, 0)$ the coordinates $y_{ij} = u_i v_j - u_j v_i$ are
$$ y_{12} = 1, \quad y_{13} = -1, \quad y_{14} = 0, \quad y_{23} = 0, \quad y_{24} = -1, \quad y_{34} = 1. $$
The bilinear form of @eq:shlt-klein is $B(x, y) = x_{12} y_{34} + x_{34} y_{12} - x_{13} y_{24} - x_{24} y_{13} + x_{14} y_{23} + x_{23} y_{14}$. So $B(e_{12}, y) = y_{34} = 1$ and $B(e_{34}, y) = y_{12} = 1$. For $\kappa(L_3) = e_{12} + e_{14} - e_{23} + e_{34}$ we get $B = y_{34} + y_{12} + y_{23} - y_{14} = 2$, and $2 \ne 0$. By part 2 of @thm:shlt-klein, $L_4$ is skew to the three lines.
2. By @ex:shlt-regulus the lines that meet $L_1$, $L_2$ and $L_3$ are the lines $M_{(s : t)}$, with $x_{13} = s^2$, $x_{14} = x_{23} = st$, $x_{24} = t^2$ and $x_{12} = x_{34} = 0$. Then
$$ B(\kappa(M_{(s : t)}), y) = - s^2 y_{24} - t^2 y_{13} + st (y_{23} + y_{14}) = s^2 + t^2. $$
So $M_{(s : t)}$ meets $L_4$ if and only if $s^2 + t^2 = 0$.
3. Over $\mathbb{R}$, $s^2 + t^2 = 0$ gives $s = t = 0$, so no line meets all four. Over $\mathbb{C}$ the solutions are $(s : t) = (1 : i)$ and $(1 : -i)$, and the two lines are $\langle e_1 + i e_2, e_3 + i e_4 \rangle$ and $\langle e_1 - i e_2, e_3 - i e_4 \rangle$.
:::

::: solution exr:shlt-compute-counts
The test `TestCounts` of examples/G25/polar makes these numbers, and they agree with @thm:shlt-counts.

| Family | $q$ | points, $n = 2$ | maximal, $n = 2$ | points, $n = 3$ | maximal, $n = 3$ |
| --- | --- | --- | --- | --- | --- |
| alternating | $3$ | $40$ | $40$ | $364$ | $1120$ |
| hyperbolic | $3$ | $16$ | $8$ | $130$ | $80$ |
| parabolic | $3$ | $40$ | $40$ | $364$ | $1120$ |
| elliptic | $3$ | $112$ | $280$ | $1066$ | $22960$ |
| Hermitian on $\mathbb{F}_q^{2n}$ | $4$ | $45$ | $27$ | $693$ | $891$ |
| Hermitian on $\mathbb{F}_q^{2n + 1}$ | $4$ | $165$ | $297$ | $2709$ | $38313$ |

For example, the elliptic quadric with $n = 3$ has $e = 2$, so $(27 - 1)(81 + 1)/2 = 1066$ points and $(9 + 1)(27 + 1)(81 + 1) = 22960$ maximal subspaces. The alternating and the parabolic family give the same numbers, because both have $e = 1$, and the formulas depend only on $q$, $n$ and $e$. Equal numbers do not give an isomorphism. @exr:shlt-perfect gives one for even $q$. For $q = 3$ this chapter does not decide the question.
:::

::: solution exr:shlt-lean-one-or-all
```lean
import Mathlib

theorem one_or_all {K V : Type*} [Field K] [AddCommGroup V] [Module K V]
    [FiniteDimensional K V] (h : Module.finrank K V = 2) (f : V →ₗ[K] K) :
    f = 0 ∨ Module.finrank K (LinearMap.ker f) = 1 := by
  by_cases hf : f = 0
  · exact Or.inl hf
  · right
    have hle : Module.finrank K (LinearMap.range f) ≤ 1 := by
      simpa using Submodule.finrank_le (LinearMap.range f)
    have hne : Module.finrank K (LinearMap.range f) ≠ 0 := by
      rw [Ne, Submodule.finrank_eq_zero, LinearMap.range_eq_bot]
      exact hf
    have hsum := LinearMap.finrank_range_add_finrank_ker f
    omega
```

The range of $f$ is a subspace of $K$, so its dimension is at most $1$. It is not $0$, since $f \ne 0$. So the range has the dimension $1$, and the sum of the dimensions of the range and of the kernel is $2$.
:::

::: solution exr:shlt-meet-of-maximal
We use two facts. If a point $z$ is collinear with each point of a set $X$, then $z$ is collinear with each point of $\langle X \rangle$, since $z^\perp$ is a subspace by @lem:shlt-span. And a singular subspace $M$ is maximal if and only if no point outside $M$ is collinear with all points of $M$, by part 2 of @lem:shlt-span.

1. A maximal singular subspace through $S$ contains only points that are collinear with all points of $S$. So it does not contain $p$.
2. Let $M'$ be a maximal singular subspace such that $M \cap M'$ has the smallest dimension. If $M \cap M'$ has a point, then the proof of part 4 of @thm:shlt-maximal gives a maximal $W$ such that $W \cap M$ is smaller than $M \cap M'$. In that proof $M$ stays fixed. This contradicts the choice of $M'$, so $M \cap M' = \emptyset$.
3. Let $T$ be a subspace of $M$ and $t \in M \setminus T$, and let $T' = \langle T, t \rangle$. By the first fact $f(T') = f(T) \cap t^\perp$. By @lem:shlt-perp-hyperplane this is $f(T)$ or a hyperplane of $f(T)$. So the dimension goes down by at most $1$. Now take a chain $\emptyset = T_0 \subset T_1 \subset \dots \subset T_n = M$ with $\dim T_i = i - 1$. Then $f(T_0) = M'$ has the dimension $n - 1$. Also $f(M) = \emptyset$: a point of $M'$ that is collinear with all points of $M$ lies in $M$, since $M$ is maximal, and $M \cap M' = \emptyset$. So in $n$ steps the dimension goes down from $n - 1$ to $-1$, and each step lowers it by exactly $1$. Each subspace $T$ of $M$ is a member of such a chain, so $\dim f(T) = n - 2 - \dim T$.
4. The subspace $\langle S, p \rangle$ is singular by @lem:shlt-span. Let $M$ be a maximal singular subspace that contains it, and let $M'$ be as in part 2. By part 3, $f(\langle S, p \rangle)$ has a smaller dimension than $f(S)$. So there is a point $x \in M'$ that is collinear with all points of $S$ and not with $p$. The subspace $\langle S, x \rangle$ is singular, and it lies in a maximal singular subspace $M''$. Then $S \subseteq M''$, and $p \notin M''$, since $p \not\sim x$.

So each point outside $S$ is outside one of the maximal singular subspaces through $S$.
:::

::: solution exr:shlt-planes-count
1. Let $U_1 \ne U_2$ be in one family. Then $c(U_1, U_2)$ is even, and it is not $0$, so it is $2$. So $U_1 \cap U_2$ has the dimension $1$, and it is a point.
2. By @prop:shlt-residue and the remark after @lem:shlt-split, the residue of $p$ is the polar space of the form on $W$. This is the grid over $\mathbb{F}_q$, with $q + 1$ rows and $q + 1$ columns. Its lines are the singular planes through $p$. Two different planes through $p$ meet in a line through $p$ or only in $p$. In the first case $c = 1$, and their lines in the residue meet. In the second case $c = 2$, and their lines in the residue are disjoint. So the planes through $p$ in the family of $U$ are the lines of the grid in the class of the line of $U$. There are $q$ of them other than $U$.
3. By part 1 each plane of the family of $U$ other than $U$ meets $U$ in exactly one point. By part 2 there are $q$ of them through each of the $q^2 + q + 1$ points of $U$. So the family of $U$ has $1 + q(q^2 + q + 1) = (q + 1)(q^2 + 1)$ planes. By @thm:shlt-counts there are $2(q + 1)(q^2 + 1)$ planes in all, so the other family has $(q + 1)(q^2 + 1)$ planes too. A plane of the other family has $c = 1$ or $c = 3$, so it meets $U$ in a line or not at all. By part 3 of @thm:shlt-two-families each of the $q^2 + q + 1$ lines of $U$ lies in exactly one of them, and different lines give different planes. So $q^2 + q + 1$ planes meet $U$ in a line, and $(q + 1)(q^2 + 1) - (q^2 + q + 1) = q^3$ planes are disjoint from $U$. For $q = 2$ this gives $7$ and $8$, and the family of $U$ has $14$ planes other than $U$, as in @ex:shlt-planes-meet.
:::

::: solution exr:shlt-three-points
We use part 1 of @prop:shlt-rank-two: a point off a line is collinear with exactly one point of it. Here $s = 2$, and by @ex:shlt-small there are $3(1 + 2t)$ points.

1. Each line through $x$ has exactly one point collinear with $y$, and it is not $x$. Different lines through $x$ give different points. Each point of $T$ is on such a line, so $|T| = t + 1$. The point $x$ is collinear with itself and with $2(t + 1)$ other points, so $|x^\perp| = 2t + 3$, and the same holds for $y$. So $|x^\perp \cup y^\perp| = 2(2t + 3) - (t + 1) = 3t + 5$, and $|V| = 6t + 3 - (3t + 5) = 3t - 2$.
2. Let $u \in T$. The lines $ux$ and $uy$ are different, since $x \not\sim y$. Let $K$ be one of the other $t - 1$ lines through $u$, and let $z \in K$ with $z \ne u$. If $z \sim x$, then $x \notin K$ is collinear with the two points $u$ and $z$ of $K$, which is not possible. So $z \not\sim x$, and in the same way $z \not\sim y$. The points of $ux$ and $uy$ are collinear with $x$ or with $y$. So exactly $2(t - 1)$ points of $V$ are collinear with $u$, and this gives the first sum.

    Now let $u \ne u'$ be points of $T$. If $u \sim u'$, then $x$ is collinear with two points of the line $uu'$, so $x \in uu'$, and in the same way $y \in uu'$. Then $x \sim y$, which is false. So $u \not\sim u'$, and by step 1 the set $\{u, u'\}^\perp$ has $t + 1$ points. Two of them are $x$ and $y$. Let $z$ be one of the others. If $z \sim x$, then $u$ is collinear with the two points $x$ and $z$ of the line $xz$, so $u \in xz$, and in the same way $u' \in xz$. Then $u \sim u'$, which is false. So $z \in V$. So each ordered pair $(u, u')$ gives $t - 1$ points $z \in V$, and the second sum counts the triples $(z, u, u')$.
3. The two sums give $\sum_z a_z^2 = (t + 1)(t - 1)(t + 2)$. So for $t \ge 2$
$$ 4 (t + 1)^2 (t - 1)^2 \le (3t - 2)(t + 1)(t - 1)(t + 2). $$
We divide by $(t + 1)(t - 1) > 0$ and get $4t^2 - 4 \le 3t^2 + 4t - 4$, so $t^2 \le 4t$ and $t \le 4$.

Cameron proves more: $t$ is $1$, $2$ or $4$, also without the assumption that $\mathcal{S}$ is finite, and for each value there is exactly one such space [@cameronpps, Theorem 7.3]. The grid over $\mathbb{F}_2$, @ex:shlt-doily and the elliptic quadric on $\mathbb{F}_2^6$ have $t = 1, 2, 4$.
:::

::: solution exr:shlt-perfect
The bilinear form of $Q$ is $B(v, v') = \sum_{i \ge 1} (x_i y'_i + x'_i y_i)$, since $2 x_0 x'_0 = 0$. It is alternating, since $B(v, v) = 2 Q(v) = 0$. The vectors $v$ with $B(v, V) = 0$ form the subspace $\langle e_0 \rangle$ of dimension $1$. Let $\pi : V \to \bar{V} = F^{2n}$ forget the coordinate $x_0$. Then $B(v, v') = \bar{B}(\pi(v), \pi(v'))$ for the nondegenerate alternating form $\bar{B} = \sum_i (x_i y'_i + x'_i y_i)$ on $\bar{V}$. The polar space of $\bar{B}$ has all points of $\mathbf{P}(\bar{V})$ as points.

Singular lifts. Let $\bar{v} \ne 0$ in $\bar{V}$ and $\pi(v) = \bar{v}$. Then $Q(v + \alpha e_0) = Q(v) + \alpha^2$, since $B(v, e_0) = 0$. Since $F$ is perfect, there is exactly one $\alpha$ with $\alpha^2 = Q(v)$. So $\bar{v}$ has exactly one singular preimage, and we call it $\lambda(\bar{v})$. We put $\lambda(0) = 0$.

The map on points. A singular vector $v \ne 0$ is not in $\langle e_0 \rangle$, since $Q(e_0) = 1$. So $\langle v \rangle \mapsto \langle \pi(v) \rangle$ is a map from the singular points of $Q$ to the points of $\mathbf{P}(\bar{V})$. It is onto, since $\langle \bar{v} \rangle$ is the image of $\langle \lambda(\bar{v}) \rangle$. It is one-to-one. Let $v$ and $v'$ be singular with $\pi(v) = \beta \pi(v')$ for a $\beta \ne 0$. Then $v$ and $\beta v'$ are singular preimages of $\pi(v)$, so $v = \beta v'$.

The lines. Let $U$ be a totally singular subspace of $Q$ of dimension $2$. Then $U \cap \langle e_0 \rangle = 0$, so $\pi(U)$ has the dimension $2$, and $\bar{B}$ is $0$ on it, since $B$ is $0$ on $U$. Conversely, let $\bar{U}$ have the dimension $2$ with $\bar{B}(\bar{U}, \bar{U}) = 0$. For $\bar{u}, \bar{w} \in \bar{U}$,
$$ Q(\lambda(\bar{u}) + \lambda(\bar{w})) = 0 + 0 + \bar{B}(\bar{u}, \bar{w}) = 0, $$
so $\lambda(\bar{u}) + \lambda(\bar{w})$ is the singular preimage of $\bar{u} + \bar{w}$. Also $\beta \lambda(\bar{u})$ is a singular preimage of $\beta \bar{u}$ for $\beta \in F$. So $\lambda$ is linear on $\bar{U}$, and $\lambda(\bar{U})$ is a totally singular subspace of dimension $2$ with $\pi(\lambda(\bar{U})) = \bar{U}$. So the bijection on points maps the lines of $Q$ onto the lines of $\bar{B}$.

For $F = \mathbb{F}_2$ and $n = 2$ this explains the example at the end of @sec:shlt-forms: the quadric on $\mathbb{F}_2^5$ has the $15$ points and $15$ lines of @ex:shlt-doily. If $F$ is not perfect, then some points of $\mathbf{P}(\bar{V})$ have no singular preimage, and the map is not onto.
:::
