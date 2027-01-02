---
title: Exercises
---

::: exercise exr:dsrg-join-quaternion {level=1}
Find the line of $\mathbf{P}^2(\mathbb{H})$ through $[1 : j : 0]$ and $[0 : i : 1]$. Which of the points $[k : i : 0]$ and $[k : -i : 0]$ lies on it?
:::

::: exercise exr:dsrg-one-plus-one {level=1}
Work in the chart $z = 1$ of $\mathbf{P}^2(\mathbb{F}_3)$, with the $x$-axis for $m$, the line $z = 0$ for $l$, and $O = (0, 0)$, $I = (1, 0)$, $P = (0, 1)$. Draw $1 + 1$ with @eq:dsrg-sum, and then add $1$ to the result. Give the points $Q$ and $S$ of both drawings.
:::

::: exercise exr:dsrg-gamma-five {level=1}
Let $l$ be the line $z = 0$ of $\mathbf{P}^2(\mathbb{F}_5)$. Write down the elements of $\Gamma(C, l)$ for $C = [1 : 0 : 0]$ and for $C = [0 : 0 : 1]$. How many central collineations does the plane have in all?
:::

::: exercise exr:dsrg-square {level=1}
Let $F$ be a field. Find the three diagonal points of the quadrangle $(0, 0)$, $(1, 0)$, $(1, 1)$, $(0, 1)$ of the chart $z = 1$ of $\mathbf{P}^2(F)$, for $F = \mathbb{R}$, for $F = \mathbb{F}_3$ and for $F = \mathbb{F}_4$. When do they lie on one line?
:::

::: exercise exr:dsrg-groups {level=2}
Let $D$ be a division ring, and let $C$ be a point and $l$ a line of $\mathbf{P}^2(D)$.

1. Let $C$ be on $l$. Show that $\Gamma(C, l)$ is isomorphic to the group $D$ with addition.
2. Let $C$ not be on $l$. Show that $\Gamma(C, l)$ is isomorphic to the group $D^\times$ of the nonzero elements with multiplication.
:::

::: exercise exr:dsrg-quaternion-dual {level=2}
For $q = a + bi + cj + dk$ in $\mathbb{H}$ let $\bar q = a - bi - cj - dk$. Then $\overline{qr} = \bar r \bar q$. For a column $u = (x, y, z)$ of $\mathbb{H}^3$ let $u^*$ be the row $(\bar x, \bar y, \bar z)$.

1. Show that $\mathbf{P}^2(\mathbb{H})$ is isomorphic to its dual plane.
2. For a point $[u]$ let $\pi([u])$ be the line $u^* v = 0$. Show that $\pi$ is a bijection from the points to the lines, and that $[v]$ is on $\pi([u])$ if and only if $[u]$ is on $\pi([v])$.
3. Show that no point $[u]$ lies on its line $\pi([u])$.
:::

::: exercise exr:dsrg-dual-desargues {level=2}
Show that a projective plane is Desarguesian if and only if its dual plane is Desarguesian.
:::

::: exercise exr:dsrg-flags {level=2}
Let $D$ be a division ring, and let $G$ be the group of the collineations of $\mathbf{P}^2(D)$.

1. Let $P$ be a point on a line $k$, and $P'$ a point on a line $k'$. Show that some $\alpha \in G$ has $\alpha(P) = P'$ and $\alpha(k) = k'$.
2. Let $P, Q, R, O$ be four points without three on a line, and let $P', Q', R', O'$ be four such points as well. Show that some $\alpha \in G$ maps the first four points to the second four, in this order.
:::

::: exercise exr:dsrg-commute-figure {level=2}
Let $\Pi$ be a Pappian plane, with $m$, $l$, $O$ as in @sec:dsrg-drawing. Draw the sum $S$ of $A$ and $B$ with the helping point $P$ and the points $Y$, $Q$, $Z$ of @eq:dsrg-sum. Let $A$, $B$ and $S$ be different from $O$, and let $P_2 = OZ \cap PX$.

1. Show that $P_2$ is an allowed helping point.
2. Apply the theorem of Pappus to the table with the rows $O, A, S$ and $Q, P, P_2$, and show that the sum of $B$ and $A$ with the helping point $P_2$ is $S$.
:::

::: exercise exr:dsrg-count-figures {level=2 compute=true}
A figure of Desargues is a point $C$ with two triangles in perspective from $C$, where the order of the two triangles does not matter.

1. Use `CountDesargues` of examples/G25/desargues to count the figures in the planes of orders $2$, $3$, $4$ and $5$ over fields. Do all of them close?
2. Show that each plane of order $n$, Desarguesian or not, has
$$ \tfrac12 (n^2 + n + 1) \binom{n + 1}{3} n^2 (n - 1)(n - 2)(n^2 - 2n + 2) $$
figures.
:::

::: exercise exr:dsrg-third-centre {level=2}
Let $A \ne B$ be points of a line $l$ of a projective plane $\Pi$. Let $\Pi$ be $(A, l)$-transitive and $(B, l)$-transitive. Show that $\Pi$ is $(C, l)$-transitive for each point $C$ of $l$.
:::

::: exercise exr:dsrg-unit-coordinates {level=2}
The norm of $q = a + bi + cj + dk$ is $|q| = \sqrt{a^2 + b^2 + c^2 + d^2}$, and $|qr| = |q| |r|$. A unit column is $(x, y, z) \in \mathbb{H}^3$ with $|x|^2 + |y|^2 + |z|^2 = 1$.

1. Show that each point of $\mathbf{P}^2(\mathbb{H})$ is $[u]$ for a unit column $u$, and that two unit columns $u$ and $v$ give the same point if and only if $v = u \lambda$ with $|\lambda| = 1$.
2. Find a unit column for $[1 : i : 0]$ that has no real entry except $0$.
3. Let $q \ne 0$. Show that $[v] \mapsto [qv]$ is a collineation, and that it fixes $[1 : i : 0]$ if and only if $qi = iq$. For which $q$ is it the identity?
:::

::: exercise exr:dsrg-abelian-homologies {level=2}
Let $\Pi$ be a Desarguesian plane, and let $O$ be a point that is not on the line $l$. Show that $\Pi$ is Pappian if and only if the group $\Gamma(O, l)$ is abelian.
:::

::: exercise exr:dsrg-lean-quaternions {level=2 lean=true}
Mathlib writes the quaternions over $\mathbb{R}$ as `Quaternion ℝ`. The element `⟨a, b, c, d⟩` is $a + bi + cj + dk$. Prove in Lean that two quaternions do not commute. By @thm:rpp-pappus-commutative the theorem of Pappus then fails in $\mathbf{P}^2(\mathbb{H})$.

```lean
import Mathlib

theorem quaternions_not_commutative :
    ∃ a b : Quaternion ℝ, a * b ≠ b * a := by
  sorry
```

Two quaternions are equal if and only if their four coefficients are equal. The lemma `Quaternion.imK_mul` gives the coefficient of $k$ in a product.
:::

::: exercise exr:dsrg-prime-power {level=3}
Let $\Pi$ be a plane of finite order $n$ that is $(C, l)$-transitive for each point $C$ of a line $l$. Show that $n$ is a prime power. Do not use the kernel $K$.
:::

::: exercise exr:dsrg-converse {level=3}
Let $\Pi$ be a Desarguesian plane. Let $PQR$ and $P'Q'R'$ be two triangles with $P \ne P'$, $Q \ne Q'$, $R \ne R'$, and let their sides satisfy $PQ \ne P'Q'$, $PR \ne P'R'$ and $QR \ne Q'R'$. Suppose that the points $X$, $Y$, $Z$ of @eq:dsrg-meets are different and lie on a line $l$, and that no vertex is on $l$. Show that $PP'$, $QQ'$ and $RR'$ go through one point. Use the theorem of Desargues for the triangles $P P' Y$ and $Q Q' Z$.
:::

::: exercise exr:dsrg-order-four {level=3}
Let $\Pi$ be any projective plane of order $4$, and let $A, B, C, D$ be a quadrangle of $\Pi$.

1. Show that exactly two points $U$ and $V$ of $\Pi$ are on none of the six lines that join two of the four points.
2. Show that the line $UV$ contains the three diagonal points.
3. Show that no three of the six points $A, B, C, D, U, V$ lie on one line.
:::

::: exercise exr:dsrg-both-kinds {level=3}
Let $X$ be the Fano plane together with an eighth point $E$ that lies on no line of $X$. Let $\Pi = F(X)$ be the free completion.

1. Show that $\Pi$ is a projective plane, and that it has a quadrangle whose diagonal points lie on one line.
2. Let $A, B, C$ be points of the Fano plane that are not on one line. Show that $A, B, C, E$ is a quadrangle of $\Pi$, and that its diagonal points do not lie on one line.
3. Deduce that $\Pi$ is not Desarguesian.
:::

## Talk about it

- A friend says that numbers come first and that points are pairs of numbers. What does @thm:dsrg-coordinates say to this? Which steps of its proof use a choice, and which do not?
- The theorem of Desargues has a proof in space without coordinates, but in a plane it can fail. Why is it then natural to ask for it as an axiom of a plane?
- In a finite plane Desargues gives Pappus, and our proof goes through Wedderburn's theorem. What would you try, if you wanted a proof that uses only points and lines?
- *Teach it.* Draw a line with the points $0$ and $1$ on a board, and let two listeners add $2$ and $3$ with different helping points. Then draw the bent lines of Moulton's plane and let them add $2$ and $-1$.
- Project: Write a program that finds the figures of Pappus in the plane over $\mathbb{H}$ with points of small integer coordinates, and count how many of them close.
