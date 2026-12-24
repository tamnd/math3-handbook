---
title: Exercises
---

::: exercise exr:brc-rational-degree {level=1}
Let $f(z) = (z^3 - 1)/(z^2 + 1)$ on $\mathbb{P}^1$.

1. Find $\deg f$ with @prop:brc-rational-degree.
2. Find the fibre $f^{-1}(\infty)$ and the multiplicities on it, and check that they add to $\deg f$.
:::

::: exercise exr:brc-joukowski {level=1}
Let $f(z) = z + 1/z$ on $\mathbb{P}^1$.

1. Find $\deg f$, its ramification points and its branch points.
2. Check @eq:brc-riemann-hurwitz for $f$.
:::

::: exercise exr:brc-sextic {level=1}
Let $X$ be the surface of $y^2 = x^6 - 1$. Find the branch points of $x \colon X \to \mathbb{P}^1$, the points of $X$ over $\infty$, and the genus of $X$.
:::

::: exercise exr:brc-degree-one {level=1}
1. Show that a holomorphic map of degree $1$ of compact Riemann surfaces is biholomorphic.
2. Show that there is no nonconstant holomorphic map from $\mathbb{P}^1$ to a torus $\mathbb{C} / \Lambda$.
:::

::: exercise exr:brc-fibre-count {level=2}
Let $f \colon X \to Y$ be a branched covering of degree $n$.

1. Show that the fibre over $q$ has $n - \sum_{p \in f^{-1}(q)} (e_p - 1)$ points.
2. Show that each $q \in Y$ has a neighbourhood $V$ such that each fibre over $V$ has at least as many points as the fibre over $q$.
:::

::: exercise exr:brc-trigonal {level=2}
Let $X$ be the surface of $y^3 = x^4 - 1$. Find the multiplicities of $x \colon X \to \mathbb{P}^1$ over the four roots of $x^4 = 1$ and over $\infty$, and show that $X$ has genus $3$.
:::

::: exercise exr:brc-fermat-quotient {level=2}
Let $C_d$ be the Fermat curve $x^d + y^d = z^d$, and let $G$ be the group of the maps $(x : y : z) \mapsto (a x : b y : z)$ with $a^d = b^d = 1$.

1. Show that $G$ has order $d^2$ and acts on $C_d$, and that $(x : y : z) \mapsto (x^d : z^d)$ is constant on its orbits.
2. Find the points of $C_d$ with a nontrivial stabilizer, and the signature of the action.
3. Find the genus of $C_d$ with @eq:brc-quotient-rh.
:::

::: exercise exr:brc-cubic-monodromy {level=2}
Let $f(z) = z^3 - 3z$ on $\mathbb{P}^1$.

1. Find the ramification points of $f$, with their multiplicities, and its branch points.
2. With the basepoint $0$, show that the local monodromies at the two finite branch points are transpositions, and that their product is a $3$-cycle. Which permutation is $\sigma_\infty$?
:::

::: exercise exr:brc-wp-prime {level=2}
Let $E = \mathbb{C}/\Lambda$, and view $\wp'$ as a map $E \to \mathbb{P}^1$.

1. Show that $\deg \wp' = 3$, and find $e_0$.
2. Show with @eq:brc-riemann-hurwitz that the other ramification points add $4$ to the sum, and that they are the zeros of $\wp''$, with $e_p - 1$ the order of the zero.
:::

::: exercise exr:brc-equal-genus {level=2}
Let $f \colon X \to Y$ be a branched covering of compact Riemann surfaces of genus $g$.

1. Show that if $g \ge 2$, then $f$ is biholomorphic.
2. Show that if $g = 1$, then $f$ has no ramification points.
3. Give a map with $g = 0$ and $\deg f = 2$.
:::

::: exercise exr:brc-cells {level=3}
This exercise proves @thm:brc-riemann-hurwitz a second way, with G5 in place of a lifted triangulation. Let $D_b$ be small disjoint closed discs round the branch points $b \in B$, as in @eq:brc-over-disc.

1. Let $Y'$ be $Y$ minus the interiors of the $D_b$, and $X' = f^{-1}(Y')$. Show that $f \colon X' \to Y'$ is a covering with $n$ sheets.
2. Show that $\chi(Y') = 2 - 2h - |B|$ and $\chi(X') = 2 - 2g - |f^{-1}(B)|$.
3. Use @prop:cell-covering-euler to prove @eq:brc-riemann-hurwitz.
:::

::: exercise exr:brc-plane-curve {level=3}
Fill in the details of the proof of @prop:brc-plane-curve-genus.

1. Show that $O$ and the coordinates can be chosen so that $O \notin C$ and $(1 : 0)$ is not a branch point of $\pi$.
2. Show that $G = F_y / z^{d-1}$ is a meromorphic function on $C$ with a pole of order $d - 1$ at each point over $(1 : 0)$.
3. Show that at a point $p$ of $C$ with $z \ne 0$, the order of $G$ is $e_p - 1$.
4. Explain why $G$ has as many zeros as poles, counted with order.
:::

::: exercise exr:brc-genus-two {level=3}
Let $X$ have genus $2$.

1. Show that an automorphism of $X$ of prime order $p$ has at most $2 + 4/(p - 1)$ fixed points, so at most $6$.
2. Let $X$ be the surface of $y^2 = x(x^4 - 1)$, and $\varphi(x, y) = (i x, e^{\pi i / 4} y)$. Show that $\varphi$ is an automorphism of $X$ of order $8$, with $\varphi^4 = \iota$.
3. Find the signature of the action of $\langle \varphi \rangle$, and check @eq:brc-quotient-rh.
:::

::: exercise exr:brc-hurwitz-next {level=3}
Let $G$ act on a surface of genus $g \ge 2$ with $|G| < 84 (g - 1)$. Show that $|G| \le 48 (g - 1)$, and find the signatures with $|G| = 48 (g - 1)$ and $|G| = 40 (g - 1)$.
:::

::: exercise exr:brc-hurwitz1891 {level=4 source=hurwitz1891a}
Hurwitz counted the branched coverings of $\mathbb{P}^1$ with given branch points by counting lists of permutations.

1. Let $B$ be finite and not empty. Show that a branched covering of degree $2$ with branch locus exactly $B$ exists if and only if $|B|$ is even, and that it is unique.
2. Let $B$ have four points. Count the lists of four transpositions in $S_3$ with product $1$ that generate a transitive group. Show that, up to isomorphism, there are $4$ coverings of degree $3$ with a simple ramification point over each point of $B$.
3. Find the genus of these coverings.
:::

::: exercise exr:brc-macbeath1965 {level=4 source=macbeath1965}
A Hurwitz group is a finite group $G \ne 1$ generated by $a$ and $b$ with $a^2 = b^3 = (ab)^7 = 1$.

1. Show that a Hurwitz group equals its commutator subgroup.
2. Use @thm:brc-existence to show that a Hurwitz group $G$ acts on a compact Riemann surface of genus $1 + |G|/84$.
3. The group $\operatorname{PSL}(2, \mathbb{F}_8)$ is a Hurwitz group of order $504$. Find the genus of its surface.
:::

::: exercise exr:brc-compute {level=2 compute=true}
With the Go package `monodromy`, follow the roots of $y^2 = x^5 - 1$ and of $x^4 + y^4 = 1$ along standard loops round their branch points. Report the local monodromies, check that their product is $1$, and compute the genera with @alg:brc-genus.
:::

::: exercise exr:brc-lean-klein {level=2 lean=true}
The Klein quartic has $168$ automorphisms, and over the three branch points of the quotient lie $84$, $56$ and $24$ points with $e = 2$, $3$ and $7$. Check the Riemann-Hurwitz count $2 \cdot 3 - 2 = 168 \cdot (-2) + 84 \cdot 1 + 56 \cdot 2 + 24 \cdot 6$ in Lean with `norm_num`.

```lean
import Mathlib.Tactic.NormNum

example : (2 * 3 - 2 : ℤ) = 168 * (-2) + 84 * 1 + 56 * 2 + 24 * 6 := by
  sorry
```
:::
