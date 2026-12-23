---
title: Exercises
---

::: exercise exr:mrse-cosines {level=1}
Let $f(x, y) = \cos x + \cos y$ on the torus $(\mathbb{R}/2\pi\mathbb{Z})^2$.

1. Find the critical points, their values and their indices. Check @eq:mrse-euler.
2. What are the sublevel manifolds $M_{-1}$ and $M_1$? How many cells does @thm:mrse-cell attach at the level $0$?
:::

::: exercise exr:mrse-cusp {level=1}
Let $f(x, y) = x^2 + y^3$ on $\mathbb{R}^2$.

1. Show that $f$ is not a Morse function.
2. Find the critical points of $f - \varepsilon y$ and their indices for $\varepsilon > 0$ and for $\varepsilon < 0$.
3. What is the sum of $(-1)^\lambda$ over the critical points in the two cases?
:::

::: exercise exr:mrse-genus {level=1}
1. How many critical points must a Morse function on the closed orientable surface $M_g$ of genus $g$ have at least?
2. Answer the same question for the surface $N_h$ with $h$ cross-caps. Which field gives the better bound, $\mathbb{Q}$ or $\mathbb{Z}/2$?
:::

::: exercise exr:mrse-negative {level=1}
Let $f$ be a Morse function on a manifold $M$ of dimension $n$ without boundary, and let $p$ be a critical point of index $\lambda$.

1. What is the index of $p$ for $-f$?
2. Let $\varphi \colon \mathbb{R} \to \mathbb{R}$ be smooth with $\varphi' > 0$. Compare the critical points of $f$ and of $\varphi \circ f$, and their indices.
3. Let $f$ have no zero. Is $f^2$ a Morse function, and which indices does it have? What goes wrong at a zero of $f$?
:::

::: exercise exr:mrse-one-variable {level=2}
Let $f$ be smooth on an open interval that contains $0$, with $f(0) = f'(0) = 0$ and $f''(0) > 0$.

1. Show that $f(x) = x^2 g(x)$ with $g(x) = \int_0^1 (1 - t) f''(tx) \, dt$, and that $y = x\sqrt{g(x)}$ is a coordinate near $0$ with $f = y^2$.
2. Which other coordinates near $0$ satisfy $f = y^2$?
3. Find $y$ for $f(x) = 1 - \cos x$ and for $f(x) = \cosh x - 1$ by a short formula. On which interval around $0$ is $y$ a coordinate?
:::

::: exercise exr:mrse-odd {level=2}
Let $f$ be a Morse function on a closed manifold $M$ of dimension $n$.

1. Compare the numbers of critical points of $f$ and of $-f$. Deduce $\chi(M) = 0$ for odd $n$ without Poincaré duality.
2. Show that for odd $n$ the number of critical points is even.
3. For which closed surfaces is the number of critical points odd?
:::

::: exercise exr:mrse-product {level=2}
Let $f$ and $g$ be Morse functions on closed manifolds $M$ and $N$, with the numbers $c_i(f)$ and $c_j(g)$ of critical points. Let $h(x, y) = f(x) + g(y)$ on $M \times N$.

1. Show that $h$ is a Morse function with $c_k(h) = \sum_{i + j = k} c_i(f) \, c_j(g)$. Deduce $\chi(M \times N) = \chi(M)\chi(N)$.
2. Let $f$ and $g$ be perfect over a field $F$. Show that $h$ is perfect over $F$.
3. How many critical points does each Morse function on the torus $T^n = (S^1)^n$ have at least?
:::

::: exercise exr:mrse-spheres {level=2}
Let $p, q \geq 1$, and let $f(x, y) = x_0 + 2y_0$ on $S^p \times S^q$, where $x_0$ and $y_0$ are the first coordinates of the unit vectors $x \in \mathbb{R}^{p+1}$ and $y \in \mathbb{R}^{q+1}$.

1. Find the critical points of $f$, their values and their indices.
2. For which $p$ and $q$ does @cor:mrse-lacunary give the homology?
3. Find $H_k(S^p \times S^q; \mathbb{Z})$ for all $p, q \geq 1$. The projections to the factors help.
:::

::: exercise exr:mrse-three {level=2}
Let $M$ be a closed surface that has a Morse function with exactly three critical points.

1. Show that $M$ is connected.
2. Show that the indices are $0$, $1$ and $2$.
3. Show that $M$ is homeomorphic to $\mathbb{R}P^2$. Give a function on $\mathbb{R}P^2$ with three critical points.
:::

::: exercise exr:mrse-focal {level=2}
Let $M \subseteq \mathbb{R}^N$ be a submanifold without boundary, $\nu_M = \{ (x, v) : x \in M, v \perp T_xM \}$ its normal bundle, and $E \colon \nu_M \to \mathbb{R}^N$ the map $E(x, v) = x + v$. Let $L_p(x) = |x - p|^2$.

1. Show that $x$ is a critical point of $L_p$ on $M$ exactly if $(x, p - x) \in \nu_M$.
2. Show that this critical point is degenerate exactly if $(x, p - x)$ is a critical point of $E$. Deduce from Sard's theorem that $L_p$ is a Morse function for almost every $p$.
3. Let $M$ be a curve in the plane, and let $x(s)$ be a parametrization by arc length with $x''(s) = \kappa(s) n(s)$ for a unit normal vector $n(s)$ and $\kappa(s) \neq 0$. For $p = x(s) + \rho n(s)$ find the Hessian of $L_p$ at $x(s)$. For which $\rho$ is it degenerate, and where is the index $1$?
4. Let $M$ be the parabola $y = x^2$ and $p = (0, t)$. Find the critical points of $L_p$ and their indices for each $t$ for which $L_p$ is a Morse function.
:::

::: exercise exr:mrse-strong {level=3}
Let $c_0, c_1, \dots$ and $b_0, b_1, \dots$ be integers, and let $c_k = b_k = 0$ for $k > n$.

1. Suppose that the strong inequalities @eq:mrse-strong hold for all $k \geq 0$. Deduce the weak inequalities $c_k \geq b_k$ and the formula $\sum (-1)^k c_k = \sum (-1)^k b_k$.
2. Show that the strong inequalities hold for all $k$ exactly if there are integers $r_k \geq 0$ with @eq:mrse-polynomial.
3. Let $f$ be a Morse function as in @thm:mrse-cw with $c_{k-1} = c_{k+1} = 0$. Show $c_k = b_k$.
4. Let $f$ be a Morse function as in @thm:mrse-cw on a connected manifold. Show $c_1 \geq c_0 - 1$.
:::

::: exercise exr:mrse-grassmannian {level=3}
Let $X$ be the set of the complex subspaces $S \subset \mathbb{C}^4$ of dimension $2$. It is a closed manifold of real dimension $8$: the charts are those of @def:smf-grassmannian with complex linear maps $A$. For $S \in X$ let $P_S$ be the matrix of the orthogonal projection onto $S$, and let $f(S) = \operatorname{tr}(DP_S)$ with $D = \operatorname{diag}(1, 2, 3, 4)$.

1. Let $Y$ be a skew-Hermitian matrix, $Y^* = -Y$. Differentiate $f(e^{tY}S)$ at $t = 0$. Show that at a critical point $P_S$ commutes with $D$, and find the six subspaces for which this holds.
2. Let $S_0$ be the span of $\mathbf{e}_i$ for $i \in I$, and let $J$ be the complement of $I$ in $\{1, 2, 3, 4\}$. Show that near $S_0$, for the graph $S$ of $A = (a_{ji})$ with $j \in J$ and $i \in I$,
$$ f(S) = f(S_0) + \sum_{i \in I, \, j \in J} (j - i) \, |a_{ji}|^2 + O(|A|^3) . $$
3. Find the indices, the homology of $X$ with integer coefficients, and $\chi(X)$.
4. Let $X'$ be the real Grassmannian $\mathrm{Gr}(2, \mathbb{R}^4)$. What do the same computations give for $X'$?
:::

::: exercise exr:mrse-orthogonal {level=3}
Let $D$ be a real $3 \times 3$ matrix and $f(X) = \operatorname{tr}(DX)$ on the group $O(3)$, which has two components.

1. By the singular value decomposition $D = U\Sigma V$ with $U, V \in O(3)$ and $\Sigma = \operatorname{diag}(\sigma_1, \sigma_2, \sigma_3)$, $0 \leq \sigma_1 \leq \sigma_2 \leq \sigma_3$. Show that it is enough to study $D = \Sigma$.
2. Show that $f$ is a Morse function exactly if the three numbers $\sigma_i$ are different.
3. In this case find all critical points on $O(3)$ and their indices. Compare the two components.
4. State the result for $O(n)$. How many critical points of each index does the component $SO(4)$ have?
:::

::: exercise exr:mrse-fundamental-group {level=3}
Let $M$ be a closed connected manifold and $f$ a Morse function on it with $c_k$ critical points of index $k$.

1. Show that $\pi_1(M)$ has a presentation with $c_1 - c_0 + 1$ generators and $c_2$ relations. In particular $\pi_1(M)$ is finitely presented.
2. Show that $M$ is simply connected if $f$ has one local minimum and no critical point of index $1$.
3. Let $\dim M = 3$, and let $f$ have one local minimum and one local maximum. Show that $\pi_1(M)$ has a presentation with as many relations as generators.
:::

::: exercise exr:mrse-hypersurface {level=3}
1. Let $V \subset \mathbb{C}^3$ be a nonsingular affine hypersurface. Show $H_3(V; \mathbb{Z}) = H_4(V; \mathbb{Z}) = 0$ and that $H_2(V; \mathbb{Z})$ is free.
2. Let $g$ be a polynomial in $z_1$ and $z_2$ that is not constant, and let $U = \{ (z_1, z_2) : g(z_1, z_2) \neq 0 \}$. Show that $U$ is diffeomorphic to the hypersurface $w\,g(z_1, z_2) = 1$ in $\mathbb{C}^3$. What follows for the homology of $U$?
3. Show with $g = z_1z_2$ that $H_2(U)$ can be different from $0$. Show that $\mathbb{C}^2 \setminus \{ \mathbf{0} \}$ is not of the form $U$ for any polynomial $g$.
4. The real hypersurface $x_1^2 + x_2^2 + x_3^2 = 1$ in $\mathbb{R}^3$ is a closed subset given by a polynomial. It has $H_2 \neq 0$, although $n = 2$ is its dimension and not half of it. Which step of the proof of @prop:mrse-half-index has no real form?
:::

::: exercise exr:mrse-lefschetz {level=4 source=andreottifrankel1959}
Let $W \subset \mathbb{C}P^N$ be a closed submanifold of real dimension $2n$, $P$ a hyperplane, for example $z_0 = 0$, and $A = W \cap P$. Suppose that $V = W \setminus P$ is a nonsingular affine variety of dimension $n$ in $\mathbb{C}P^N \setminus P = \mathbb{C}^N$, and that $A$ is a submanifold of $W$. Prove the hyperplane section theorem of Lefschetz: $H_k(W, A; \mathbb{Z}) = 0$ for $k < n$. So $H_k(A) \to H_k(W)$ is an isomorphism for $k < n - 1$, and it is surjective for $k = n - 1$.

1. Let $L_p$ be a proper Morse function on $V$, and $W_a = A \cup \{ x \in V : L_p(x) \geq a \}$. Show that $W_a$ is a closed subset of $W$ and a neighbourhood of $A$, and that each neighbourhood of $A$ contains $W_a$ for large $a$.
2. Which indices can the critical points of $-L_p$ have? Deduce with @thm:mrse-cell and excision that $H_k(W, W_a) = 0$ for $k < n$, if $a$ is larger than all critical values.
3. Let $T$ be a closed tube around $A$ (@thm:tubn-tubular). Find $a < a'$ with $W_{a'} \subseteq T \subseteq W_a$. Show that the inclusions $A \to T$ and $W_{a'} \to W_a$ are homotopy equivalences, and deduce that $H_k(A) \to H_k(W_a)$ is an isomorphism for all $k$.
4. Finish the proof. Check the theorem for a linear subspace $W = \mathbb{C}P^n$ that is not contained in $P$. What does it say for the surface $z_0z_3 = z_1z_2$ in $\mathbb{C}P^3$, which is diffeomorphic to $\mathbb{C}P^1 \times \mathbb{C}P^1$, and a conic $A$ in it?
:::

::: exercise exr:mrse-random {level=2 compute=true}
Take random trigonometric polynomials on the torus: sums of $a_{jk}\cos(jx + ky + \varphi_{jk})$ over the pairs $(j, k) \neq (0, 0)$ with $|j|, |k| \leq 2$, with one term for each two opposite pairs. The amplitudes $a_{jk}$ are normally distributed, and the phases $\varphi_{jk}$ are uniform.

1. Find all critical points of $200$ such functions with @alg:mrse-critical-points, and test the Morse inequalities.
2. How many critical points occur, and how often? Why is the number always even?
3. Compare the mean numbers of minima, saddle points and maxima. Explain what you see.
:::

::: exercise exr:mrse-lean {level=3 lean=true}
Prove the lemma of Morse in one variable in Lean: a smooth $f$ with $f(0) = f'(0) = 0$ and $f''(0) > 0$ is the square of a smooth function $y$ near $0$ with $y(0) = 0$ and $y'(0) > 0$. By the inverse function theorem $y$ is then a local coordinate.

```lean
import Mathlib.Analysis.Calculus.ContDiff.Deriv
import Mathlib.Analysis.Calculus.ParametricIntervalIntegral
import Mathlib.Analysis.SpecialFunctions.Sqrt
import Mathlib.MeasureTheory.Integral.IntervalIntegral.FundThmCalculus

open scoped ContDiff Topology

example (f : ℝ → ℝ) (hf : ContDiff ℝ ∞ f) (h0 : f 0 = 0) (h1 : deriv f 0 = 0)
    (h2 : 0 < deriv (deriv f) 0) :
    ∃ y : ℝ → ℝ, ContDiffAt ℝ ∞ y 0 ∧ y 0 = 0 ∧ 0 < deriv y 0 ∧
      ∀ᶠ x in 𝓝 0, f x = y x ^ 2 := by
  sorry
```
:::

## Talk about it

- Take a cup with a handle in your hand and turn it. The height is a function on the surface of the cup, which is a torus. In which positions does it have many critical points, and what is the smallest possible number? Can you find a position in which the height is not a Morse function?
- On a map of an island a friend counts the peaks, the passes and the lowest points of the basins. He finds as many passes as peaks, and no basins. The coast is a closed curve on which the height is $0$ and does not have a critical point. What is wrong with the count, or which assumption is not satisfied?
- Two people have different Morse functions on the same manifold. One function has $4$ critical points and the other has $30$. What do both people know about the manifold, and what does only the first one know?

*Project.* Take a grid of heights of a real region of the earth, for example a part of a free digital elevation model. Join its border to one new vertex that is lower than all others, so that the surface becomes a sphere. Compute a discrete gradient with @alg:mrse-discrete-gradient, and count the critical vertices, edges and squares. How many of them belong to real peaks and passes, and how many come from the noise of the data? Smooth the heights and count again.
