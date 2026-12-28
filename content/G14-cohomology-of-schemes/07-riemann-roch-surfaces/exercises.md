---
title: Exercises
---

In these exercises $k$ is an algebraically closed field, and $X$ is a surface over $k$ with a canonical divisor $K$. By $X_r$ we mean the plane with $r$ different points $P_1, \dots, P_r$ blown up, with the classes $L, E_1, \dots, E_r$ of @sec:rrsf-blow-up. The text says it if something else holds.

::: exercise exr:rrsf-quadric {level=1}
Let $C$ be a divisor of type $(2, 3)$ and $D$ a divisor of type $(1, 4)$ on the quadric.

1. Find $C \cdot D$, $C^2$ and $D^2$.
2. Find $p_a(C)$, $p_a(D)$ and $p_a(C + D)$ for effective $C$ and $D$. Explain why $p_a(C + D) = p_a(C) + p_a(D) + C \cdot D - 1$ on every surface.
:::

::: exercise exr:rrsf-canonical {level=1}
Let $\widetilde{X}$ be the blow-up of $X$ in $r$ different points.

1. Find $K_{\widetilde{X}}^2$.
2. The plane blown up in $r$ points is isomorphic to the quadric blown up in $s$ points. What is $s$?
3. Find classes $F, G, E$ on $X_2$ with $F^2 = G^2 = 0$, $F \cdot G = 1$, $E^2 = -1$ and $F \cdot E = G \cdot E = 0$. Write $K$ in terms of them.
:::

::: exercise exr:rrsf-sextic {level=1}
A plane curve of degree $6$ has one point of multiplicity $3$ and $n$ points of multiplicity $2$. After one blow-up at each of these points it is smooth.

1. Find the genus of the smooth curve and its self-intersection number.
2. Find an upper bound for $n$.
:::

::: exercise exr:rrsf-fibre {level=1}
Let $f : X \to T$ be a surjective morphism to a smooth projective connected curve, $P \in T$ a closed point and $F = f^\ast P$.

1. Show that $F^2 = 0$. Find $K \cdot F$ if $F$ is a smooth connected curve of genus $g$.
2. Let $F = A + B$ with two different curves $A$ and $B$ that meet. Find $A^2$ and $B^2$ in terms of $A \cdot B$.
3. Let $F = mA$ with a curve $A$ and $m \geq 1$. Show that $p_a(F) - 1 = m(p_a(A) - 1)$.
:::

::: exercise exr:rrsf-generated {level=1}

1. Show that $L$ and $L - E_1$ are globally generated on $X_r$ for $r \geq 1$.
2. Conclude that $3L - E_1 - \dots - E_r$ is globally generated for $r = 1, 2, 3$.
3. Let $r = 3$, and let the three points be on a line. Which curve does the morphism of $3L - E_1 - E_2 - E_3$ send to a point?
:::

::: exercise exr:rrsf-degree-genus {level=2}
Let $C$ be a smooth connected curve of genus $g$ and degree $d$ on the smooth quadric $X \subset \mathbb{P}^3_k$.

1. Show that $g \leq \frac{1}{4}(d - 2)^2$.
2. Which genera does the adjunction formula leave for $d = 6$ and for $d = 7$?
3. Show that each $g \geq 0$ belongs to the class of some effective divisor of degree $g + 3$.
:::

::: exercise exr:rrsf-pencil {level=2}
Let $X \subset \mathbb{P}^3_k$ be a smooth surface of degree $d \geq 2$ that contains a line $M$, and let $H$ be a plane section.

1. Find $M^2$, $(H - M)^2$, $(H - M) \cdot M$ and the arithmetic genus of the divisors in the class $H - M$.
2. Let $X$ have the equation $l_1q_1 + l_2q_2 = 0$, where $l_1 = l_2 = 0$ is the line $M$. Show that the divisors $C_1$ and $C_2$ that the planes $l_1 = 0$ and $l_2 = 0$ cut out besides $M$ are disjoint.
3. Conclude that there is a morphism $X \to \mathbb{P}^1_k$ whose fibres are plane curves of degree $d - 1$. What is its degree on $M$?
:::

::: exercise exr:rrsf-rigid {level=2}
Let $C_1, \dots, C_m$ be different curves on $X$ such that the matrix $(C_i \cdot C_j)$ is negative definite, and let $n_1, \dots, n_m \geq 0$. Show that $\sum_i n_iC_i$ is the only effective divisor in its numerical class. Conclude that $h^0(\sum_i n_iC_i) = 1$. What does this say about one curve with $C^2 < 0$?
:::

::: exercise exr:rrsf-roots {level=2}
Let $R$ be the set of the classes $D$ on $X_6$ with $D^2 = -2$ and $D \cdot K = 0$.

1. Show that $R$ has $72$ elements.
2. For $D \in R$ let $s_D(x) = x + (x \cdot D)D$. Show that $s_D$ is an automorphism of $\operatorname{Pic} X_6$ that preserves the pairing and $K$. So it permutes the $27$ classes of @prop:rrsf-six-points.
3. What does $s_D$ do with the $27$ classes for $D = 2L - \sum_i E_i$?
:::

::: exercise exr:rrsf-meeting-lines {level=2}
Let $M_1, \dots, M_m$ be different lines on a smooth surface $X \subset \mathbb{P}^3_k$ of degree $d \geq 2$, and let any two of them meet.

1. Use the index theorem to show that $m \leq d$.
2. Show that $\sum_i M_i \equiv H$ for $m = d$, where $H$ is a plane section.
3. What follows for the lines through one point of a smooth cubic surface?
:::

::: exercise exr:rrsf-trivial-canonical {level=2}
Let $K \sim 0$ and $q = 0$, for example a smooth quartic surface in $\mathbb{P}^3_k$. Let $C$ be a smooth connected curve of genus $g$ on $X$.

1. Show that $\mathcal{O}_X(C)|_C \cong \omega_C$, $C^2 = 2g - 2$ and $h^0(\mathcal{O}_X(C)) = g + 1$.
2. Let $g = 1$. Show that there is a morphism $X \to \mathbb{P}^1_k$ with $C$ as a fibre.
:::

::: exercise exr:rrsf-rational-point {level=2}
Here all curves are smooth, projective and geometrically integral over $\mathbb{F}_q$.

1. Show that a curve of genus $1$ over $\mathbb{F}_q$ has a point with values in $\mathbb{F}_q$.
2. For which $q$ does the Weil bound give such a point on each curve of genus $2$?
3. Show that the curve $y^2 = -(x^3 - x)^2 - 1$ over $\mathbb{F}_3$, with its two points over $k$ at infinity, has genus $2$ and no point with values in $\mathbb{F}_3$.
:::

::: exercise exr:rrsf-count {level=2 compute=true}
Write a program that finds the number $N(a, b)$ of points of $y^2 = x^3 + ax + b$ over $\mathbb{F}_7$ for each pair $(a, b)$ with $4a^3 + 27b^2 \neq 0$.

1. How many pairs are there, and how often does each value occur? Compare with the Weil bound.
2. Explain the number of pairs and the symmetry in the table.
:::

::: exercise exr:rrsf-lean {level=2 lean=true}
Prove the inequality of @cor:rrsf-hodge-inequality in Lean. The hypothesis `index` is the first claim of the index theorem.

```lean
import Mathlib.Algebra.Module.Hom
import Mathlib.Tactic.Linarith

theorem index_inequality {V : Type*} [AddCommGroup V] (B : V →+ V →+ ℤ)
    (symm : ∀ x y, B x y = B y x) (h : V) (pos : 0 < B h h)
    (index : ∀ y, B y h = 0 → B y y ≤ 0) (x : V) :
    B x x * B h h ≤ B x h ^ 2 := by
  sorry
```

Apply `index` to `B h h • x - B x h • h`, and look for `map_sub` and `map_zsmul`.
:::

::: exercise exr:rrsf-del-pezzo {level=3}
Let $r \leq 6$ and $D = 3L - E_1 - \dots - E_r$ on $X_r$. Show that $D$ is ample if and only if no three of the points are on a line and, for $r = 6$, not all six are on a conic.
:::

::: exercise exr:rrsf-genus-bound {level=3}

1. Let $C$ be a curve of degree $d$ on a smooth surface $X \subset \mathbb{P}^3_k$ of degree $s$. Show that $2p_a(C) - 2 \leq \frac{d^2}{s} + (s - 4)d$.
2. Let $s = 3$. Show that equality holds if and only if $C \sim mH$ for a plane section $H$ and some $m \geq 1$.
3. Find the largest value that part 1 allows for $s = 3$ and $d = 5$, and a class on $X_6$ with this degree and this arithmetic genus.
:::

::: exercise exr:rrsf-two-maps {level=3}
Let $Y$, $C$, $C'$ be smooth projective connected curves over $k$ of the genera $g$, $c$, $c'$. Let $f : Y \to C$ and $f' : Y \to C'$ be finite of degrees $n$ and $n'$, and let $(f, f')$ be birational onto its image in $C \times C'$.

1. Show that $g \leq nc + n'c' + (n - 1)(n' - 1)$.
2. Let $g \geq 2$. Show that two morphisms $f, f' : Y \to \mathbb{P}^1_k$ of degree $2$ differ by an automorphism of $\mathbb{P}^1_k$.
:::

::: exercise exr:rrsf-zeta {level=3}
Let $C$ be a smooth projective geometrically integral curve of genus $2$ over $\mathbb{F}_q$. Let $N_n$ be the number of its points over $\mathbb{F}_{q^n}$, let $A_n$ be the number of effective divisors of degree $n$ on $C$, and $Z(T) = \sum_{n \geq 0} A_nT^n$.

1. Show that $Z(T) = \exp\bigl(\sum_{n \geq 1} N_n\frac{T^n}{n}\bigr)$, so $A_1 = N_1$ and $A_2 = \frac{1}{2}(N_1^2 + N_2)$.
2. Use the Weil bound to show that $C$ has a divisor of degree $1$. Let $h$ be the number of classes of degree $0$. Show that $A_2 = h + q$, and that $A_n = h\frac{q^{n-1} - 1}{q - 1}$ for $n \geq 3$.
3. Show that $(1 - T)(1 - qT)Z(T) = 1 + aT + bT^2 + qaT^3 + q^2T^4$ with $a = N_1 - q - 1$ and $b = 2q - (q + 1)N_1 + h$. So $N_1$ and $N_2$ determine all $N_n$.
4. Find $N_3$ and $N_4$ for $y^2 = x^5 + 1$ over $\mathbb{F}_3$, which has $N_1 = 4$ and $N_2 = 10$.
:::

::: exercise exr:rrsf-exceptional {level=3}
An *exceptional curve* on $X$ is a curve $E \cong \mathbb{P}^1_k$ with $E^2 = -1$.

1. Show that a curve $E$ is exceptional if and only if $E^2 < 0$ and $K \cdot E < 0$.
2. Let $h^0(nK) > 0$ for some $n \geq 1$. Show that there are only finitely many exceptional curves on $X$ and that any two of them are disjoint.
3. Show that the hypothesis in part 2 is needed.
:::

::: exercise exr:rrsf-contraction {level=4 source=stacksproject2026}
Let $E$ be an exceptional curve on $X$. Prove Castelnuovo's contraction theorem [@stacksproject2026, Tag 0C2I]: there is a surface $Y$ with a closed point $y$ such that $X$ is the blow-up of $Y$ in $y$, and $E$ is the curve over $y$.

1. Let $H$ be very ample with $H^1(X, \mathcal{O}_X(H)) = 0$, let $m = H \cdot E$ and $M = H + mE$. Show that $H^1(X, \mathcal{O}_X(H + iE)) = 0$ for $0 \leq i \leq m$ and that $M$ is globally generated.
2. Let $\varphi : X \to \mathbb{P}^N_k$ be the morphism of all sections of $M$ and $p = \varphi(E)$. Show that $\varphi$ is a closed immersion $X \setminus E \to \mathbb{P}^N_k \setminus \{p\}$.
3. Let $Y$ be the finite scheme over $\mathbb{P}^N_k$ with the sheaf of algebras $\varphi_\ast\mathcal{O}_X$, let $y$ be the image of $E$ in $Y$, and $A = \mathcal{O}_{Y, y}$. On $X_A = X \times_Y \operatorname{Spec} A$ show that $H^1(X_A, \mathcal{O}(-nE)) = 0$ for all $n \geq 0$. Conclude that the maximal ideal of $A$ has two generators.
4. Finish the proof.
:::

## Talk about it

1. The number $C^2$ is computed without moving $C$. For which curves on a surface that you know can you move $C$, and what do you count then?
2. The index theorem holds in every characteristic, and its proof uses no topology. What replaces the topology?
3. The proof of the Weil bound is about the surface $C \times C$. Which information on $C$ is on this surface and is hard to see on the curve?

Project: find with a program all classes with $D^2 = -1$ and $K \cdot D = -1$ on $X_7$ and $X_8$, and draw the graph of their products. The package `examples/G14/surfaces` has the numbers $56$ and $240$ in a test.
