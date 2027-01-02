---
title: Exercises
---

::: exercise exr:ndpl-near-field-solve {level=1}
In the near-field of @def:ndpl-nine, solve $(1 + i) \circ x = i$ and $x \circ (1 + i) = i$.
:::

::: exercise exr:ndpl-ternary-field {level=1}
Let $F$ be a field. In $\mathbf{P}^2(F)$ take $O = [0 : 0 : 1]$, $X = [1 : 0 : 0]$, $Y = [0 : 1 : 0]$ and $J = [1 : 1 : 1]$. Show that the planar ternary ring of @thm:ndpl-ternary is $F$ with $T(m, x, b) = mx + b$.
:::

::: exercise exr:ndpl-spread-lines {level=1}
Let $\Sigma$ be a spread of $\mathbb{F}_3^4$ whose members have dimension $2$. How many members does $\Sigma$ have? How many lines has the affine plane of @thm:ndpl-spread, and how many its completion?
:::

::: exercise exr:ndpl-octonion-product {level=1}
Compute $(e_1 + e_2)(e_4 + e_7)$ in $\mathbb{O}$ with @eq:ndpl-octonion-rules, and check part 2 of @thm:ndpl-doubling for this product.
:::

::: exercise exr:ndpl-square-rule {level=2}
Let $q$ be odd and $E = \mathbb{F}_{q^2}$.

1. Show that $b^q$ is a square in $E$ if and only if $b$ is one.
2. Define $a \star b = a b^q$ if $a$ is a square and $a \star b = ab$ otherwise, the rule of @eq:ndpl-near-field the other way round. Show that $1$ is not a unit for $\star$ and that $\star$ is not associative.
:::

::: exercise exr:ndpl-moulton-laws {level=2}
In Moulton's plane with the ternary operation @eq:ndpl-moulton, let $m \circ x = T(m, x, 0)$. Show that $\circ$ is associative and that $1$ is a unit. Show that both distributive laws fail. Which properties of @def:ndpl-quasifield hold?
:::

::: exercise exr:ndpl-dual-translation {level=2}
Let $Q$ be a quasifield in which also $(x + y) \circ a = x \circ a + y \circ a$ holds. Show that the shears $(x, y) \mapsto (x, y + a \circ x)$, with $(m) \mapsto (m + a)$, are collineations of $\Pi(Q)$ in $\Gamma((\infty), [0])$. Deduce that $\Pi(Q)$ is $((\infty), l)$-transitive for each line $l$ through $(\infty)$, so that the dual plane of $\Pi(Q)$ is a translation plane.
:::

::: exercise exr:ndpl-opposite-regulus {level=2}
In $\mathbf{P}^3(F)$, with $F = \mathbb{F}_q$, let $H$ be the set of the points $[x_0 : x_1 : x_2 : x_3]$ with $x_0 x_3 = x_1 x_2$. For $[s : t] \in \mathbf{P}^1(F)$ let $r_{s, t}$ be the set of the points $[su : sv : tu : tv]$, and for $[u : v]$ let $r'_{u, v}$ be the set of the same points with $[s : t]$ free. Show that the $q + 1$ sets $r_{s, t}$ are pairwise skew lines, and that so are the sets $r'_{u, v}$. Show also that each $r_{s, t}$ meets each $r'_{u, v}$ in one point, and that both families cover the same $(q + 1)^2$ points, the set $H$.
:::

::: exercise exr:ndpl-regulus-spreads {level=2 compute=true}
Let $\Sigma_0$ be the spread of the lines $y = mx$ and $x = 0$ of $\mathbb{F}_9^2$, seen as $\mathbb{F}_3^4$, and $R$ its regulus of the members with $m^4 = 1$. Find with a program all spreads of $\mathbb{F}_3^4$ that contain the four members of $R$, and the kernel of each.
:::

::: exercise exr:ndpl-quasifield-order {level=2}
Let $Q$ be a finite quasifield. Show that for $a \ne 0$ the map $x \mapsto a \circ x$ is an automorphism of $(Q, +)$ that maps $1$ to $a$. Deduce that all elements $\ne 0$ have the same additive order, that this order is a prime $p$, and that $|Q|$ is a power of $p$.
:::

::: exercise exr:ndpl-octonion-norm {level=2}
Show that the norm of $x = \sum_{s = 0}^{7} x_s e_s$ in $\mathbb{O}$, with $e_0 = 1$, is $x_0^2 + \dots + x_7^2$. Deduce that $\mathbb{O}$ has no zero divisors, and that a product of two sums of eight squares of real numbers is a sum of eight squares.
:::

::: exercise exr:ndpl-two-elements {level=2}
Let $u \in \mathbb{H}$ with $\bar u = -u$ and $u \ne 0$, let $b \in \mathbb{H}$, $b \ne 0$, and let $f = (0, b)$ in $\mathbb{O}$. Show that $e = (u, 0)$ and $f$ satisfy $e^2 = -N(u)$, $f^2 = -N(b)$ and $fe = -ef$. Find $e(ef)$, $(ef)f$, $(ef)e$, $f(ef)$ and $(ef)^2$, and show that $1$, $e$, $f$, $ef$ span a subalgebra that is a quaternion algebra. Deduce that $(a, 0)$ and $(0, b)$ lie in an associative subalgebra for all $a, b \in \mathbb{H}$.
:::

::: exercise exr:ndpl-quaternion-group {level=3}
Show that the nonzero elements of the near-field of @def:ndpl-nine form the quaternion group of order $8$ under $\circ$. Use $I = i$ and $J = 1 + i$.
:::

::: exercise exr:ndpl-fano-count {level=3 compute=true}
A subplane of order $2$ is a set of $7$ points and $7$ lines that is a Fano plane. Count the subplanes of order $2$ in each of the four planes of order $9$. Use that a subplane of order $2$ is determined by each of its quadrangles.
:::

::: exercise exr:ndpl-two-translation-lines {level=3}
Let $l_1 \ne l_2$ be translation lines of a projective plane, and $P$ their common point. Let $Q \ne P$ be a point of $l_1$ and $R \ne P$ a point of $l_2$. Show that the elations with the centre $Q$ and the axis $l_1$ map $l_2$ onto each line through $P$ other than $l_1$. Deduce that each line through $P$ is a translation line.
:::

::: exercise exr:ndpl-hughes-dual {level=3 compute=true}
Show with a program that the Hughes plane of order $9$ is isomorphic to its dual plane: find a bijection from its points to its lines that maps collinear points to concurrent lines.
:::

::: exercise exr:ndpl-lean-nine {level=2 lean=true}
Prove in Lean that the product of @def:ndpl-nine does not distribute from the right. Model $\mathbb{F}_9$ as pairs of elements of `ZMod 3`, and let `decide` check one instance.

```lean
import Mathlib

abbrev F9 := ZMod 3 × ZMod 3

def fmul (x y : F9) : F9 := (x.1 * y.1 - x.2 * y.2, x.1 * y.2 + x.2 * y.1)

def all9 : List F9 := [(0, 0), (0, 1), (0, 2), (1, 0), (1, 1), (1, 2), (2, 0), (2, 1), (2, 2)]

def isSq (a : F9) : Bool := a != 0 && all9.any (fun b => fmul b b == a)

def nmul (a b : F9) : F9 :=
  if a = 0 ∨ isSq a = true then fmul a b else fmul a (fmul b (fmul b b))

theorem nmul_not_right_distrib : ∃ x y c : F9, nmul (x + y) c ≠ nmul x c + nmul y c := by
  sorry
```
:::

## Talk about it

- A friend says that a plane is its coordinates. After this chapter, which coordinates belong to a plane, and which depend on the four points that you chose?
- The near-field plane of order $9$ and the Hall plane of order $9$ came from different ideas and are the same plane. What would you check first, if you had two planes of order $25$ and wanted to know whether they are isomorphic?
- Each plane of this chapter that is not Desarguesian is either infinite or has a line that is not a translation line. Why can the octonions not give a finite example?
- *Teach it.* Give a listener the table of the nine numbers of Section 6.1 and the seven points of @ex:ndpl-nine-figure. Let them draw the figure of Desargues and find that it does not close.
- Project: Write a program that builds the Hughes plane of order $25$ from @def:ndpl-hughes and tests P1 and P2. Then look for a figure of Desargues that does not close.
