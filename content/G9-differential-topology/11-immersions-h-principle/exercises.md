---
title: Exercises
---

::: exercise exr:hpri-limacon {level=1}
Let $c(t) = (\cos t + 2 \cos 2t, \ \sin t + 2 \sin 2t)$, a curve with period $2\pi$. Show that $c$ is regular, find its turning number, and find the point through which it goes twice.
:::

::: exercise exr:hpri-one-double-point {level=1}
A regular closed curve in the plane goes through one point twice, with two different tangent lines, and through every other point at most once. Show that its turning number is $0$, $2$ or $-2$, and that all three numbers occur. Use the theorem of G3 on simple closed curves: the tangent turns by $2\pi$ or $-2\pi$ in total, where a corner counts with its outer angle between $-\pi$ and $\pi$.
:::

::: exercise exr:hpri-det-ample {level=1}
Let $M$ and $N$ be surfaces.

1. Describe the slices of the relation $\det L \neq 0$ in coordinates. Is the relation ample?
2. Is the relation $L \neq 0$ ample?
3. What does @thm:hpri-ample say about part 2 for maps from a closed surface to $\mathbb{R}^2$? Give a solution for the sphere $S^2$.
:::

::: exercise exr:hpri-half-circle {level=1}
Let $B = \{e^{i\theta} : |\theta| \leq \pi/2\}$ be a half circle.

1. A loop runs along $B$ from $-i$ to $i$ and back, with constant speed. Find its mean.
2. Find all points that are means of loops in $B$.
:::

::: exercise exr:hpri-eight-disc {level=2}
Let $\overline{D} \subset \mathbb{R}^2$ be the closed unit disc, and let $f \colon \overline{D} \to \mathbb{R}^2$ be the restriction of an immersion of a neighbourhood of $\overline{D}$. Let $c(s) = f(e^{2\pi i s})$.

1. Show that $c$ is regular and that $\operatorname{tn}(c) = 1$ or $\operatorname{tn}(c) = -1$. So the figure eight is not the boundary of an immersed disc.
2. Let $p$ be a point that is not on $c$. Show that the winding number of $c$ around $p$ is the number of the points of $f^{-1}(p)$, or the negative of this number, with the same sign for all $p$.
3. Show that $c(\theta) = (\cos \theta, \sin 3\theta)$ has turning number $1$, and that it is not the boundary of an immersed disc.
:::

::: exercise exr:hpri-rank-ample {level=2}
1. Let $S \subset \mathbb{R}^n$ be a union of finitely many affine subspaces of codimension at least $2$. Show that $\mathbb{R}^n \setminus S$ is connected and that its convex hull is $\mathbb{R}^n$.
2. Let $1 \leq r \leq \min(m, n)$. Show that the relation $\operatorname{rank} L \geq r$ for maps from $M$ to $N$ is open, and that it is ample exactly if $r < n$.
:::

::: exercise exr:hpri-genus-two {level=2}
1. Let $\Sigma$ be a closed oriented surface of genus $2$, and let $q \in \Sigma$. Construct an immersion of $\Sigma \setminus \{q\}$ in the plane from the immersion of @ex:hpri-torus-point.
2. Show that the open Möbius band has no immersion in the plane. Which hypothesis on the formal side fails?
:::

::: exercise exr:hpri-loop-plane {level=2}
Let $\Omega \subseteq \mathbb{R}^2$ be open and connected, $b \in \Omega$ and $g \in \operatorname{conv} \Omega$. Prove @lem:hpri-loop in this case, for one loop and without a change of speed, as follows. A closed polygon in $\Omega$ from $b$ passes through finitely many points $q_1, \dots, q_r$. The loop runs along the polygon in a short time $\varepsilon$, and it *waits* at each $q_i$ for a time $\tau_i$.

1. Choose the $q_i$, and compute the mean from the $\tau_i$ and $\varepsilon$.
2. Show that $\varepsilon$ and the $\tau_i$ can be chosen so that the mean is $g$.
3. Make the loop smooth without changing its mean.
4. Where does the proof use that $\Omega$ is connected, and where that it is open?
:::

::: exercise exr:hpri-torus-curves {level=2}
Let $T = \mathbb{R}^2 / \mathbb{Z}^2$. The bundle $TT$ is trivial by the coordinates of $\mathbb{R}^2$.

1. Show that the homotopy classes of formal immersions $S^1 \to T$ correspond to the elements of $\mathbb{Z}^2 \times \mathbb{Z}$.
2. Deduce the classes of immersions $S^1 \to T$ up to regular homotopy.
3. Give two immersions that are homotopic as loops in $T$ and are not regularly homotopic. Find an immersion for the class $(a, b, k)$ with $k \neq 0$ and $(a, b) = (0, 0)$, and for $k = 0$ and $(a, b) \neq (0, 0)$.
:::

::: exercise exr:hpri-diffeo-turning {level=2}
Let $\psi \colon \mathbb{R}^2 \to \mathbb{R}^2$ be a diffeomorphism, and let $c$ be a regular closed curve. Show that $\operatorname{tn}(\psi \circ c) = \operatorname{tn}(c)$ if $\det d\psi > 0$, and that $\operatorname{tn}(\psi \circ c) = -\operatorname{tn}(c)$ if $\det d\psi < 0$.

*Hint.* Show first that $\psi_t(x) = \bigl( \psi(tx) - \psi(\mathbf{0}) \bigr)/t$ extends smoothly to $t = 0$.
:::

::: exercise exr:hpri-frames {level=2 compute=true}
The maps $F_{t,1}$ of @prop:hpri-explicit with $|t| \leq 3/2$ are the central part of the eversion. A *triple point* of $F_{t,1}$ is a point of space that is the image of three or more points of the sphere.

1. Let $F_{t,1} = E \circ C \circ G_{t,1}$. Show that the triple points of $F_{t,1}$, except the images of the poles, correspond to the triple points of $G_{t,1}$. Show that $-t$ has as many as $t$.
2. Show that for $t = 0$ the origin of the $(w, z)$ space is the image of four points of the cylinder.
3. Write a program that finds the triple points of $G_{t,1}$ by Newton's method from many starting points. Run it for the $100$ values $t = 0.015 \, i$ with $i = 1, \dots, 100$ and for $t = 0$. How many points do you find? What does the program prove, and what does it not prove?
:::

::: exercise exr:hpri-lean-loop {level=2 lean=true}
Let $g \in \mathbb{R}^3$. Prove in Lean that there is a smooth loop with the mean $g$ in the complement of the third axis. (This is @ex:hpri-line-complement without the condition on the starting point.)

```lean
import Mathlib.Analysis.SpecialFunctions.Integrals.Basic
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Deriv

open Real

example (g : ℝ × ℝ × ℝ) : ∃ γ : ℝ → ℝ × ℝ × ℝ,
    ContDiff ℝ ⊤ γ ∧ (∀ s, γ (s + 1) = γ s) ∧
    (∀ s, (γ s).1 ≠ 0 ∨ (γ s).2.1 ≠ 0) ∧
    ∫ s in (0 : ℝ)..1, (γ s).1 = g.1 ∧
    ∫ s in (0 : ℝ)..1, (γ s).2.1 = g.2.1 ∧
    ∫ s in (0 : ℝ)..1, (γ s).2.2 = g.2.2 := by
  sorry
```
:::

::: exercise exr:hpri-space-classes {level=3}
1. Use @thm:hpri-smale-hirsch to show that all immersions $S^1 \to \mathbb{R}^n$ are regularly homotopic for each $n \geq 3$.
2. Let $N$ be a parallelizable manifold of dimension $n \geq 3$. Show that two immersions $S^1 \to N$ are regularly homotopic if and only if they are homotopic as loops, with a base point that may move. Show that each loop in $N$ is homotopic to an immersion.
3. How many classes of immersions of $S^1$ are there in $S^3$, in $SO(3)$ and in $S^1 \times \mathbb{R}^2$?
:::

::: exercise exr:hpri-sphere-two-classes {level=3}
Two regular closed curves on $S^2$ are regularly homotopic if and only if they have the same sign $\varepsilon$ of @ex:hpri-sphere-curves. Prove this in the following steps. Let $\psi(z) = \bigl( 2z, |z|^2 - 1 \bigr) / (|z|^2 + 1)$ be the inverse of the stereographic projection from the north pole.

1. Show that $\psi(1/z)$ is the image of $\psi(z)$ under a rotation of the sphere. Conclude that for a regular closed curve $c$ in $\mathbb{C} \setminus \{0\}$ the curves $\psi \circ c$ and $\psi \circ (1/c)$ are regularly homotopic on the sphere.
2. Show that $\operatorname{tn}(1/c) = \operatorname{tn}(c) - 2w$, where $w$ is the winding number of $c$ around $0$.
3. Let $|k| \geq 2$. Find a curve with turning number $k$ and winding number $1$ around $0$, and one with turning number $k$ and winding number $-1$.
4. Finish the proof. What do you do with curves that pass through the north pole?
:::

::: exercise exr:hpri-twice-dimension {level=3}
Let $M$ be a manifold of dimension $m \geq 1$ without boundary, compact or not. Let $f \colon M \to \mathbb{R}^{2m}$ be smooth and let $\delta \colon M \to (0, \infty)$ be continuous.

1. Let $M$ be compact. Which result of Chapter 2 gives immersions near $f$, and in which distance?
2. Show that $M$ has some immersion $g_0$ in $\mathbb{R}^{2m}$. Take $M \subseteq \mathbb{R}^K$ and restrict linear maps $\mathbb{R}^K \to \mathbb{R}^{2m}$ to $M$.
3. Deduce from @thm:hpri-ample that there is an immersion $g$ with $|g - f| < \delta$.
4. Let $f \colon S^1 \to \mathbb{C}$ be smooth, let $k$ be an integer and $\varepsilon > 0$. Show that there is a regular closed curve $c$ with $|c - f| < \varepsilon$ and $\operatorname{tn}(c) = k$. Why is this no contradiction to part 1, if $f$ is regular with another turning number?
:::

::: exercise exr:hpri-corrugation-constant {level=3}
In the situation of @prop:hpri-corrugation let $\chi = 1$, and suppose that $|\gamma_q(s)| \leq \ell$ for all $q \in K$ and all $s$.

1. Show that $|\Gamma(q, u)| \leq \frac{1}{2} \int_0^1 |\gamma_q(s) - \partial_jf(q)| \, ds$ for all $u$.
2. Deduce that $|f_N(q) - f(q)| \leq \frac{1}{2N} \sqrt{\ell^2 - |\partial_jf(q)|^2}$.
3. Show with a sequence of smooth loops in $\mathbb{R}$ that the number $\frac{1}{2}$ in part 2 cannot be replaced by a smaller one.
4. Apply part 2 to the circle with $\ell = 6\pi$ in @ex:hpri-long-curve and compare it with the table. For which $N$ is the curve $c_N$ certainly within the distance $0.01$ of the circle?
:::

::: exercise exr:hpri-stable-range {level=3}
Let $M$ be a manifold of dimension $m \geq 1$ without boundary, and let $n \geq 2m + 1$. Show that any two immersions $f_0, f_1 \colon M \to \mathbb{R}^n$ are regularly homotopic, without the theorem of Smale and Hirsch. In particular, this holds for $M = S^m$, and for $m = 1$, $n = 3$ it gives a second proof of @prop:hpri-space-curves.

*Hint.* Take $M \subseteq \mathbb{R}^K$ and look at $f_t(x) = (1 - t)f_0(x) + tf_1(x) + t(1 - t)Bx$ for linear maps $B \colon \mathbb{R}^K \to \mathbb{R}^n$. Then show with $m = 1$ that $2m + 1$ cannot be replaced by $2m$.
:::

::: exercise exr:hpri-boy {level=4 source=francismorin1980}
Boy found an immersion of the projective plane $\mathbb{RP}^2 = S^2/\{\pm 1\}$ in $\mathbb{R}^3$ in 1903 [@boy1903].

1. For $x \in S^2$ and $v \in T_xS^2$ let $A_x(v) = x \times v$. Show that $A$ gives a formal immersion of $\mathbb{RP}^2$ in $\mathbb{R}^3$. Conclude that $\mathbb{RP}^2$ has an immersion $b$ in $\mathbb{R}^3$.
2. Let $g \colon S^2 \to \mathbb{R}^3$ be the composition of the projection $S^2 \to \mathbb{RP}^2$ with $b$. Let $H_t$ be a regular homotopy from the inclusion $\iota$ to $g$. Make from $H_t$ a sphere eversion that has $g$ in the middle.
3. Let $\nu$ be the unit normal vector of $g$ from @eq:hpri-normal. Show that $\nu(-x) = -\nu(x)$. Show that for small $|\varepsilon|$ the map $g_\varepsilon = g + \varepsilon \nu$ is an immersion with $g_\varepsilon(-x) = g_{-\varepsilon}(x)$. Describe what the two sheets of $g_\varepsilon$ do when $\varepsilon$ goes from a positive to a negative number.
4. The eversion of @prop:hpri-explicit also has a symmetric middle. Compare the symmetry there with the one in part 2.
:::

## Talk about it

- A friend says: "The circle in the plane cannot be turned inside out. If you cut the sphere by a plane you see a circle, so the sphere in space cannot either." What is wrong with this argument? What does an immersed sphere look like when a plane cuts it?
- Take a thin rope that is closed to a ring and lies on a table. Which moves of the rope are regular homotopies, and what does friction or a sharp bend add to the rules? Try to change the figure eight into a circle on the table, and then with one part lifted from the table.
- Which conditions in your own subject have formal solutions that everybody can see and true solutions that are hard to find? Does a small wave help there?

*Project.* Make a film of the eversion of @sec:hpri-computing: draw the $100$ frames of @exr:hpri-frames, or print some of the stages. Find a colour rule that makes the triple points and the quadruple point visible. Then compare your film with the first half of an eversion from another source, and list the frames in which the number of the double curves changes.
