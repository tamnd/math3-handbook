---
title: Exercises
---

::: exercise exr:lef-sphere-identity {level=1}
Let $n \ge 1$.

1. Compute $L(\mathrm{id})$ for $S^n$, and check that it is $\chi(S^n)$.
2. Compute $L(\mathrm{id})$ for $\mathbb{R}P^n$ and for $\mathbb{C}P^n$.
3. Explain why the identity of $S^n$ has fixed points even when $L(\mathrm{id}) = 0$.
:::

::: exercise exr:lef-antipodal {level=1}
Let $a$ be the antipodal map of $S^n$, $n \ge 1$.

1. Compute $L(a)$ with @eq:lef-sphere, for $n$ even and for $n$ odd.
2. For odd $n$, show directly that $a$ is homotopic to the identity, and compare with part 1.
3. Let $r$ be the reflection in one coordinate. Compute $L(r)$ and the set of fixed points of $r$.
:::

::: exercise exr:lef-power-map {level=1}
Let $f_d(z) = z^d$ on $S^1$.

1. Compute $L(f_d)$ by the Hopf trace formula, with a cellular structure on which $f_d$ is cellular.
2. Find a cellular structure with $|d - 1|$ vertices at the fixed points for $d \ge 2$, and the matrices of $f_d$ on it.
3. Show that each map homotopic to $f_d$ with $d \neq 1$ has a fixed point.
:::

::: exercise exr:lef-stars {level=1}
Let $\mathcal{K}$ be the complex of the closed triangle $\{ 0, 1, 2 \}$ with all its faces.

1. Describe $\operatorname{St} 0$, and show that $\operatorname{St} 0 \cap \operatorname{St} 1 \cap \operatorname{St} 2$ is the open triangle.
2. Show that the vertex map $0 \mapsto 0$, $1 \mapsto 0$, $2 \mapsto 1$ is a simplicial map $\mathcal{K} \to \mathcal{K}$, and describe its image.
3. Let $f$ be the simplicial map $0 \mapsto 1 \mapsto 2 \mapsto 0$. Show that $|f|$ has exactly one fixed point.
:::

::: exercise exr:lef-rp2 {level=2}
This exercise shows the fixed point property of $\mathbb{R}P^2$ in a second way.

1. Let $f \colon \mathbb{R}P^2 \to \mathbb{R}P^2$. Use the covering $p \colon S^2 \to \mathbb{R}P^2$ and $\pi_1(\mathbb{R}P^2) \cong \mathbb{Z}/2$ to show that $f p$ lifts to a map $\tilde{f} \colon S^2 \to S^2$.
2. By @prop:lef-sphere-degree, $\tilde{f}(x) = \pm x$ for some $x$. Deduce that $f$ has a fixed point.
3. Show that each $3 \times 3$ real matrix has a real eigenvector, and deduce the theorem for the maps induced by invertible matrices.
:::

::: exercise exr:lef-torus-matrix {level=2}
Let $A = \begin{pmatrix} 1 & 2 \\ 3 & 4 \end{pmatrix}$ on $T^2$.

1. Compute $L(f_A)$ with @thm:lef-torus.
2. List the fixed points of $f_A$.
3. Compute $L(f_A^2)$ and the number of fixed points of $f_A^2$.
:::

::: exercise exr:lef-free-z3 {level=2}
Let $n \ge 1$.

1. Show that $\mathbb{Z}/3$ has no free action on $S^{2n}$, by @prop:lef-free-action.
2. Prove the same with part 2 of @prop:lef-free-action, granting that the quotient is a finite CW complex.
3. Find a free action of $\mathbb{Z}/3$ on $S^1$ and on $S^3$, and compute $L(g)$ for a generator $g$.
:::

::: exercise exr:lef-contractible {level=2}
Let $X$ be a connected retract of a finite simplicial complex.

1. Show that each map $f \colon X \to X$ homotopic to a constant map has a fixed point.
2. Show that each map $f \colon X \to X$ that factors through a contractible space has a fixed point.
3. Let $f \colon S^n \to S^n$ be a map that is not onto. Show that $f$ has a fixed point.
:::

::: exercise exr:lef-klein {level=2}
Let $K$ be the Klein bottle, the square with the word $a b a b^{-1}$, with one vertex.

1. Show that $L(f) = 1 - t$ for a map $f$ that multiplies $H_1(K; \mathbb{Q}) \cong \mathbb{Q}$ by $t$.
2. The map of the square $(x, y) \mapsto (x + \frac{1}{2}, y)$, with $x$ along $a$, induces a map of $K$. Show that it has no fixed point, and find $t$.
3. Show that $L(f) = 0$ for each map $f$ homotopic to the identity, and find such a map without fixed points.
:::

::: exercise exr:lef-surface-maps {level=2}
Let $M_g$ be the closed orientable surface of genus $g \ge 1$ (@prop:cell-surfaces), and let $f \colon M_g \to M_g$ multiply $H_2(M_g) \cong \mathbb{Z}$ by $d$ and act on $H_1(M_g) \cong \mathbb{Z}^{2g}$ by a matrix $B$.

1. Show that $L(f) = 1 - \operatorname{tr} B + d$.
2. Place $M_g$ in $\mathbb{R}^3$ symmetric about a line that meets it in $2g + 2$ points, and let $f$ be the rotation by $\pi$ about this line. Granting that $f$ acts by $-1$ on $H_1(M_g)$, compute $L(f)$ and compare it with the number of fixed points.
3. Show that each map with $B = I$ and $d = 1$ has a fixed point when $g \ge 2$.
:::

::: exercise exr:lef-degree-square {level=2}
Use the triangle $\mathcal{S}$ and its subdivision of Section 12.3.

1. Show that the vertex map $k \mapsto -k$ modulo $3$ of $\operatorname{Sd} \mathcal{S}$, with $k$ the index of the angle $\frac{k}{6}$, is a simplicial approximation to $z \mapsto z^{-2}$.
2. Compute the degree by @eq:lef-degree-count.
3. Show that $z \mapsto z^3$ has a simplicial approximation $\operatorname{Sd}^r \mathcal{S} \to \mathcal{S}$ for $r = 3$, but not for $r \le 2$.
:::

::: exercise exr:lef-hopf-trace-proof {level=3}
This exercise proves @lem:lef-chain-trace over any field $F$ in place of $\mathbb{Q}$, and applies it modulo a prime.

1. In $C_k$ choose a basis of $B_k$, extend it to a basis of $Z_k$, and add vectors whose boundaries are the chosen basis of $B_{k-1}$. Show that this is a basis of $C_k$, that the matrix of $\varphi_k$ in it is block upper triangular, and identify the three diagonal blocks. Deduce @eq:lef-chain-trace over $F$.
2. Let $f$ be a cellular map of a finite CW complex, and $p$ a prime. Granting $H_k(X; \mathbb{Z}/p) \cong H_k(C^{\mathrm{CW}}(X) \otimes \mathbb{Z}/p)$, show that $\sum_k (-1)^k \operatorname{tr} f_*|_{H_k(X; \mathbb{Z}/p)} \equiv L(f)$ modulo $p$.
3. Check part 2 for the identity of $\mathbb{R}P^2$ and $p = 2$, where all three groups $H_k(\mathbb{R}P^2; \mathbb{Z}/2)$ with $k \le 2$ are $\mathbb{Z}/2$.
:::

::: exercise exr:lef-approximation-proof {level=3}
This exercise proves @thm:lef-simplicial-approximation in steps. Let $f \colon |\mathcal{K}| \to |\mathcal{L}|$ be a map.

1. Show that $x \mapsto x_v$ is continuous on $|\mathcal{K}|$, so that $\operatorname{St} v$ is open, and that the closure of $\operatorname{St} v$ is the union of the closed simplices that contain $v$.
2. Show that the sets $f^{-1}(\operatorname{St} w)$, for the vertices $w$ of $\mathcal{L}$, form an open cover of $|\mathcal{K}|$ with a Lebesgue number $\delta > 0$. Show that each subset of $|\mathcal{K}|$ of diameter less than $\delta$ lies in one set of the cover.
3. Use @lem:exc-diameter to find an $r$ with $\operatorname{mesh} \operatorname{Sd}^r \mathcal{K} < \delta$, and show that each larger $r$ works too.
4. For such an $r$, show that each open star $\operatorname{St} v$ of $\operatorname{Sd}^r \mathcal{K}$ lies in the ball $B(v, \delta)$. Deduce that a vertex map $g$ with $f(\operatorname{St} v) \subseteq \operatorname{St} g(v)$ exists, and finish the proof with @lem:lef-approximation-close.
5. Show that if $f$ already is the map $|g|$ of a simplicial map $g$, then $g$ is a simplicial approximation to $f$, with $r = 0$.
6. Let $\mathcal{K}$ be the edge $\{ 0, 1 \}$, with $|\mathcal{K}|$ identified with $[0, 1]$ by $x = x_1$, and let $f(x) = 4 x (1 - x)$. Find the least $r$ for which a simplicial approximation $\operatorname{Sd}^r \mathcal{K} \to \mathcal{K}$ to $f$ exists, and one approximation.
:::

::: exercise exr:lef-torus-proof {level=3}
This exercise checks @thm:lef-torus by hand.

1. For $n = 2$, show $\sum_S (-1)^{|S|} \det A_{S S} = 1 - \operatorname{tr} A + \det A = \det(I - A)$.
2. For $n = 3$, write out the sum over the $8$ sets $S$, and check it against $\det(I - A)$ for $A = \begin{pmatrix} 0 & 0 & 1 \\ 1 & 0 & 0 \\ 0 & 1 & 1 \end{pmatrix}$.
3. Show that if $\det(I - A) = 0$, then $f_A$ has infinitely many fixed points.
:::

::: exercise exr:lef-periodic-count {level=3}
Let $A = \begin{pmatrix} 2 & 1 \\ 1 & 1 \end{pmatrix}$, with the eigenvalues $\lambda$ and $\lambda^{-1}$, and let $N_n$ be the number of fixed points of $f_A^n$.

1. Show that $N_n = \lambda^n + \lambda^{-n} - 2$, and that $t_n = \operatorname{tr} A^n$ satisfies $t_{n+1} = 3 t_n - t_{n-1}$ with $t_0 = 2$ and $t_1 = 3$.
2. Compute $N_1, \ldots, N_6$.
3. Let $P_n$ be the number of points of least period $n$. Show that $N_n = \sum_{d \mid n} P_d$, and compute $P_1, \ldots, P_6$. Check that $n$ divides $P_n$.
:::

::: exercise exr:lef-lefschetz1926 {level=4 source=lefschetz1926}
Lefschetz proved his theorem for manifolds first, by counting the intersections of the graph of $f$ with the diagonal in $M \times M$.

1. For $f_d$ on $S^1$ with $d \neq 1$, show that the graph of $f_d$ and the diagonal in $T^2$ meet in $|d - 1|$ points.
2. In $H_1(T^2) \cong \mathbb{Z}^2$, the graph of $f_d$ has the class $(1, d)$ and the diagonal the class $(1, 1)$. Their intersection number, the signed count of crossings as in @fig:pdual-intersection-torus, is $\det \begin{pmatrix} 1 & 1 \\ d & 1 \end{pmatrix}$. Show that it is $L(f_d)$.
3. Show that each crossing in @fig:lef-opening has the same sign, and relate this to part 2.
:::

::: exercise exr:lef-hopf1929 {level=4 source=hopf1929}
Hopf extended the theorem to all finite complexes, and showed that a map with $L(f) = 0$ can often be moved off its fixed points.

1. Let $f \colon \mathcal{K} \to \mathcal{K}$ be a simplicial map. Show that each fixed point of $|f|$ lies in a closed simplex $|s|$ with $f(s) = s$.
2. For the reflection $r$ of $S^2$ in the plane of the equator, find a map homotopic to $r$ without fixed points.
3. Show that on $S^2$ each map with $L(f) = 0$ is homotopic to a map without fixed points. Use the theorem of Hopf that two maps $S^n \to S^n$ of the same degree are homotopic.
:::

::: exercise exr:lef-compute {level=2 compute=true}
Use the functions `Number`, `HomologyTraces`, `TorusCount` and `TorusFixed` of `examples/G5/lefschetz/lefschetz.go`.

1. Compute $L$ of the identity of $S^2$, of $T^2$ and of $\mathbb{R}P^2$ from their cellular complexes, and compare `Number` with `HomologyTraces`.
2. Compute $|\det(I - A^n)|$ for the cat map and $n \le 20$, and check it against the number of points listed by `TorusFixed` for $n \le 8$.
3. Find all $2 \times 2$ integer matrices with entries in $\{ -2, \ldots, 2 \}$ for which $f_A$ has exactly one fixed point.
:::

::: exercise exr:lef-lean-cat {level=2 lean=true}
For the cat map, $\det(I - A) = -1$. Prove this in Lean with `Matrix.det_fin_two` and `simp`.

```lean
import Mathlib.LinearAlgebra.Matrix.Determinant.Basic

example : Matrix.det ((1 : Matrix (Fin 2) (Fin 2) ℤ) - !![2, 1; 1, 1]) = -1 := by
  sorry
```
:::

::: lean exr:lef-lean-cat
:::
