---
title: Hyperbolic sets
---

A hyperbolic fixed point has a stable and an unstable direction (@def:hgr-hyperbolic-fixed-point). The horseshoe has such directions at every point of $\Lambda$, the same at all points: the derivative contracts vertical vectors by $3$ and stretches horizontal ones by $3$. This section makes the idea precise for an invariant set, gives a test by cones, and applies it to the horseshoe and the cat map.

## The definition

Let $f$ be a diffeomorphism from an open set $U \subset \mathbb{R}^n$ onto an open set, or a diffeomorphism of the torus $T^2$, whose derivative is that of a lift (@def:sst-cat-map). Write $Df^n(p)$ for the derivative of $f^n$ at $p$, for all $n \in \mathbb{Z}$, so that $Df^{-n}(p)$ is the derivative of $f^{-n}$ at $p$.

::: definition def:hors-hyperbolic-set (Hyperbolic set)
A compact set $\Lambda \subset U$ with $f(\Lambda) = \Lambda$ is a **hyperbolic set** of $f$ if there are constants $C \ge 1$ and $0 < \lambda < 1$ and, for each $p \in \Lambda$, a splitting $\mathbb{R}^n = E^s_p \oplus E^u_p$ such that

1. $Df(p) E^s_p = E^s_{f(p)}$ and $Df(p) E^u_p = E^u_{f(p)}$,
2. $\lVert Df^n(p) v \rVert \le C \lambda^n \lVert v \rVert$ for $v \in E^s_p$ and $n \ge 0$,
3. $\lVert Df^{-n}(p) v \rVert \le C \lambda^n \lVert v \rVert$ for $v \in E^u_p$ and $n \ge 0$.
:::

A hyperbolic fixed point $p$ makes the hyperbolic set $\{ p \}$, by @thm:hgr-adapted-norm, and the orbit of a hyperbolic periodic point of a map (@def:hgr-hyperbolic-fixed-point) is a hyperbolic set in the same way. The constant $C$ depends on the norm; the condition does not, since all norms on $\mathbb{R}^n$ are equivalent.

For the horseshoe, the derivative at every point of $\Lambda$ is the diagonal matrix with the entries $\pm 3$ and $\pm \frac13$. With the smooth bend of Section 9.1, $f$ is a diffeomorphism given near $\Lambda$ by the affine formulas of @eq:hors-map on neighbourhoods of $V_0$ and $V_1$. So $\Lambda$ is a hyperbolic set, with $E^u_p$ horizontal, $E^s_p$ vertical, $C = 1$ and $\lambda = \frac13$.

::: theorem thm:hors-hyperbolic (The splitting of a hyperbolic set)
Let $\Lambda$ be a hyperbolic set of $f$.

1. For each $p \in \Lambda$, $E^s_p$ is the set of the vectors $v$ for which $Df^n(p) v$ stays bounded as $n \to \infty$, and $E^u_p$ the set of those for which $Df^{-n}(p) v$ stays bounded. In particular the splitting is unique.
2. The subspaces $E^s_p$ and $E^u_p$ depend continuously on $p \in \Lambda$.
3. There is a constant $K$ with $\lVert v_s \rVert \le K \lVert v \rVert$ and $\lVert v_u \rVert \le K \lVert v \rVert$ whenever $v = v_s + v_u$ with $v_s \in E^s_p$, $v_u \in E^u_p$ and $p \in \Lambda$.
:::

::: proof
1. Write $v = v_s + v_u$. Then $Df^n(p) v_s \to 0$. The vector $u_n = Df^n(p) v_u$ lies in $E^u_{f^n(p)}$ and $Df^{-n}(f^n(p)) u_n = v_u$, so $\lVert u_n \rVert \ge C^{-1} \lambda^{-n} \lVert v_u \rVert$. So $Df^n(p) v$ stays bounded exactly when $v_u = 0$. The claim for $E^u_p$ is the same with $f^{-1}$.

2. Measure the distance of two subspaces by the norm of the difference of the orthogonal projections onto them; the subspaces of each dimension then form a compact space. Let $p_k \to p$ in $\Lambda$. After passing to a subsequence, the dimensions of $E^s_{p_k}$ are a constant $d$ and $E^s_{p_k}$ converges to a subspace $E$ of dimension $d$. Each $v \in E$ is a limit of vectors $v_k \in E^s_{p_k}$, and for fixed $m \ge 0$
$$ \lVert Df^m(p) v \rVert = \lim_k \lVert Df^m(p_k) v_k \rVert \le C \lambda^m \lVert v \rVert , $$
since $Df^m$ is continuous. By part 1, $E \subset E^s_p$. In the same way $E^u_{p_k}$ has a limit $E'$ of dimension $n - d$ inside $E^u_p$. As $\dim E^s_p + \dim E^u_p = n$, both inclusions are equalities. Every subsequence has a further subsequence with these limits, so $E^s_{p_k} \to E^s_p$ and $E^u_{p_k} \to E^u_p$.

3. Let $P_p$ be the projection onto $E^s_p$ along $E^u_p$. Take bases of $E^s_{p_k}$ and $E^u_{p_k}$ that converge to bases of $E^s_p$ and $E^u_p$. The matrix with these columns converges to an invertible matrix, so its inverse converges, and $P_{p_k} \to P_p$. So $p \mapsto \lVert P_p \rVert$ is continuous on the compact set $\Lambda$, and it has a bound $K_0$. Take $K = K_0 + 1$, since $v_u = v - P_p v$.
:::

Part 3 says that the angle between $E^s_p$ and $E^u_p$ stays away from $0$. Without it, two nearly equal directions could carry vectors that the derivative treats in opposite ways.

## The cone test

Splittings are hard to find directly, but invariant cones (@def:stm-cone) are often easy to check. In the plane, with the norm $\lVert v \rVert = \max(\lvert v_1 \rvert, \lvert v_2 \rvert)$, take the cones $C^u = \{ \lvert v_2 \rvert \le \lvert v_1 \rvert \}$ and $C^s = \{ \lvert v_1 \rvert \le \lvert v_2 \rvert \}$.

::: proposition prop:hors-cones (The cone test)
Let $\Lambda \subset U \subset \mathbb{R}^2$ be compact with $f(\Lambda) = \Lambda$, and let $\mu > 1$. Suppose that for every $p \in \Lambda$:

- (U) if $v \in C^u$ and $w = Df(p) v$, then $w \in C^u$ and $\lvert w_1 \rvert \ge \mu \lvert v_1 \rvert$;
- (S) if $v \in C^s$ and $w = Df^{-1}(p) v$, then $w \in C^s$ and $\lvert w_2 \rvert \ge \mu \lvert v_2 \rvert$.

Then $\Lambda$ is a hyperbolic set, with $C = 1$ and $\lambda = 1/\mu$ in the max norm, and $E^u_p \subset C^u$, $E^s_p \subset C^s$.
:::

::: proof
For $p \in \Lambda$ and $n \ge 0$ let $K_n(p) = Df^n(f^{-n}(p))\, C^u$. Condition (U) at $f^{-n-1}(p)$ gives $K_{n+1}(p) \subset K_n(p)$, and $K_0(p) = C^u$. Each $K_n(p)$ is a closed union of lines through $0$, and each such line in $C^u$ meets the line $\{ v_1 = 1 \}$ in one point. So the sets $K_n(p) \cap \{ v_1 = 1 \}$ are compact, nonempty and nested, and $E^u_p = \bigcap_n K_n(p)$ contains a line.

Let $v \in E^u_p$. For each $n$, the vector $Df^{-n}(p) v$ lies in $C^u$, and (U) applied $n$ times gives $\lvert v_1 \rvert \ge \mu^n \lvert (Df^{-n}(p) v)_1 \rvert$. In $C^u$ the norm is the first coordinate, so
$$ \lVert Df^{-n}(p) v \rVert \le \mu^{-n} \lVert v \rVert \qquad (v \in E^u_p , \ n \ge 0) . $$ {#eq:hors-cone-bound}
If $E^u_p$ held two independent vectors, @eq:hors-cone-bound and linearity would give $Df^{-n}(p) w \to 0$ for every $w \in \mathbb{R}^2$, in particular for $e_2 = (0, 1)$. But $e_2 \in C^s$, and (S) gives $\lVert Df^{-n}(p) e_2 \rVert \ge \mu^n$. So $E^u_p$ is a line. Since $Df(p) K_n(p) = K_{n+1}(f(p))$ and $Df(p)$ is a bijection, $Df(p) E^u_p = E^u_{f(p)}$.

The same argument with $f^{-1}$, (S) and $C^s$ gives a line $E^s_p \subset C^s$ with $Df(p) E^s_p = E^s_{f(p)}$ and $\lVert Df^n(p) v \rVert \le \mu^{-n} \lVert v \rVert$ for $v \in E^s_p$ (@exr:hors-cones). The two lines differ, since a vector in both would shrink and grow under $Df^{-n}(p)$. So $\mathbb{R}^2 = E^s_p \oplus E^u_p$.
:::

The horseshoe passes the test with $\mu = 3$. Section 9.5 applies it to the Hénon map, where the derivative changes from point to point and no splitting can be written down.

## Anosov diffeomorphisms

::: definition def:hors-anosov (Anosov diffeomorphism)
A diffeomorphism $f$ of the torus $T^2$, or of any compact manifold, is an **Anosov diffeomorphism** if the whole space is a hyperbolic set of $f$.
:::

::: proposition prop:hors-cat-anosov (The cat map is Anosov)
The cat map is an Anosov diffeomorphism of $T^2$. In the Euclidean norm one can take $C = 1$ and $\lambda = (3 - \sqrt5)/2 = 0.382$, with $E^u_p$ and $E^s_p$ the eigenlines of $A$ at every point $p$.
:::

::: proof
The derivative of the cat map is $A$ at every point. Let $S = (\sqrt5 - 1)/2 = 0.618$, so that $S^2 + S = 1$. Then $e_u = (1, S)$ satisfies $A e_u = (2 + S, 1 + S) = \lambda^{-1} e_u$, since $\lambda^{-1} = 2 + S$ and $(2 + S) S = 1 + S$. The vector $e_s = (1, -1/S)$ satisfies $A e_s = \lambda e_s$ in the same way. Take $E^u_p = \mathbb{R} e_u$ and $E^s_p = \mathbb{R} e_s$ for all $p$. They are invariant, $A$ multiplies vectors of $E^s_p$ by $\lambda$ and $A^{-1}$ multiplies vectors of $E^u_p$ by $\lambda$, so the conditions hold with $C = 1$.
:::

The matrix $A$ is symmetric, so $e_u$ and $e_s$ are orthogonal, as panel (a) of @fig:hors-cat shows. Panel (b) shows the cone mechanism of @prop:hors-cones at work: $A$ maps the quadrant $\{ v_1, v_2 \ge 0 \}$ into itself, onto the cone between $(2, 1)$ and $(1, 1)$, and $A^2$ maps it onto the cone between $(5, 3)$ and $(3, 2)$. The nested cones close down on the line of $e_u$, whose slope $S$ lies between the slopes $\frac35$ and $\frac23$.

::: figure fig:hors-cat {fig=n10-hors-cat panels=2 width=1.0}
The cat map is Anosov. (a) The unstable direction $e_u$ and the stable direction $e_s$ at points of the torus; they are the same at every point. (b) The quadrant $C$ and its images $AC$ and $A^2 C$, which close down on the unstable line, dashed.
:::

Anosov proved that every Anosov diffeomorphism is structurally stable [@anosov1967]. For the cat map this is @thm:sst-cat-map, whose proof used only the hyperbolicity of $A$. The general proof is in [@katok1995, Chapter 18]. Section 9.4 shows what remains of this for a hyperbolic set that is not the whole space.

::: check chk:hors-hyperbolic-sets
1. Check that $\{ (0, 0) \}$ is a hyperbolic set of the horseshoe, and give $E^s$, $E^u$, $C$ and $\lambda$.
2. The linear map $(x, y) \mapsto (2x, y)$ fixes every point of the segment $\{ 0 \} \times [0, 1]$. Is this segment a hyperbolic set? Which condition fails?
3. Show that $A$ maps the cone between $(2, 1)$ and $(1, 1)$ onto the cone between $(5, 3)$ and $(3, 2)$.
:::
