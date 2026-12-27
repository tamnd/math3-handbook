---
title: Exercises
---

::: exercise exr:lagr-four-planes {level=1}
Which of the following planes in $\mathbb{R}^4$ are Lagrangian subspaces: the plane spanned by $\partial_{q_1}$ and $\partial_{p_2}$, the plane $q_1 = q_2$, $p_1 = p_2$, the plane $p_1 = q_2$, $p_2 = q_1$, and the plane $p_1 = -q_2$, $p_2 = q_1$?
:::

::: exercise exr:lagr-curves {level=1}
Show that each embedded curve in a surface with an area form is a Lagrangian submanifold. Is a curve in a symplectic manifold of a larger dimension ever Lagrangian?
:::

::: exercise exr:lagr-line-graph {level=1}
Draw the graph of $\alpha = 2q\,dq$ on $\mathbb{R}$. Find $S$ with $dS = \alpha$. What does $S(c) - S(0)$ measure in the picture, and where does the graph meet the zero section?
:::

::: exercise exr:lagr-cylinder-circle {level=1}
Let $u$ be a smooth function on $\mathbb{R}/\mathbb{Z}$, and let $L$ be the curve $p = u(q)$ in $T^*S^1$.

1. Show that $L$ is exact exactly if the parts of the region between $L$ and the zero section that lie above and below the zero section have the same area.
2. In this case find a function $H$ with compact support such that $\varphi_H$ maps the zero section onto $L$.
:::

::: exercise exr:lagr-local-function {level=2}
Let $L \subset T^*Q$ be a Lagrangian submanifold such that $\pi|_L$ is a diffeomorphism onto an open set $U \subseteq Q$. Show that each point of $U$ has a neighborhood with a function $S$ such that $L$ is there the graph of $dS$. When is there one function $S$ on all of $U$?
:::

::: exercise exr:lagr-conormal-point {level=2}
Show that the conormal bundle of a point is the fiber of $T^*Q$ over it. For which nonempty $K \subseteq Q$ is $N^*K$ compact?
:::

::: exercise exr:lagr-two-circles {level=2}
Let $C_1$ and $C_2$ be circles on $S^2$ that bound caps of the areas $a$ and $b$, with $0 < a, b < 4\pi$. Show that $C_1 \times C_2$ is a Lagrangian torus in $S^2 \times S^2$ with the form $\sigma \oplus \sigma$. Show that a Hamiltonian diffeomorphism moves it off itself if $a \ne 2\pi$ or $b \ne 2\pi$.
:::

::: exercise exr:lagr-antidiagonal {level=2}
On $S^2 \times S^2$ take the form $a\sigma \oplus b\sigma$ with $a, b > 0$. For which $a$ and $b$ is the antidiagonal $\{ (x, -x) \}$ Lagrangian? For which is the diagonal? In the cases that you find, give an involution as in @prop:lagr-involution.
:::

::: exercise exr:lagr-characteristics {level=2}
Let $S$ be a hypersurface in $(M, \omega)$, and let $L \subseteq S$ be a Lagrangian submanifold of $M$. Show that $(T_xS)^\omega \subseteq T_xL$ for $x \in L$. Let $L$ also be a closed subset of $S$. Show that $L$ contains the whole characteristic of $S$ through each of its points. Which curves lie in the torus $T(a, b)$ by this result, if $S$ is the sphere that contains it?
:::

::: exercise exr:lagr-displace-compact {level=2}
Let $K \subset \mathbb{R}^{2n}$ be compact. Find a function $H$ with compact support such that $\varphi_H(K) \cap K = \emptyset$.
:::

::: exercise exr:lagr-genus-two {level=2}
Show that a closed connected orientable surface of genus $2$ is not a Lagrangian submanifold of $\mathbb{R}^4$. Find a symplectic manifold of dimension $4$ in which it is one, and compute $L \cdot L$ there.
:::

::: exercise exr:lagr-form-without-zeros {level=2}
Let $Q$ be a closed manifold with a closed $1$-form $\alpha$ that has no zeros. Show that the symplectomorphisms $T_{t\alpha}(q, p) = (q, p + t\alpha_q)$ with $t \ne 0$ move the zero section off itself. Give such an $\alpha$ on $T^n$. Show that $\alpha$ is not exact, and that $T_{dS}$ never moves the zero section off itself.
:::

::: exercise exr:lagr-torus-everywhere {level=3}
1. Show that each nonempty open set of a symplectic manifold of dimension $4$ contains a Lagrangian torus.
2. Show that a ball in $\mathbb{R}^4$ contains infinitely many disjoint Lagrangian tori, such that no symplectomorphism of $\mathbb{R}^4$ maps one of them onto another.
3. Which closed connected orientable surfaces are Lagrangian submanifolds of each nonempty symplectic manifold of dimension $4$?
:::

::: exercise exr:lagr-surgery {level=3}
For an embedded curve $\gamma \subset \mathbb{C} \setminus \{ 0 \}$ let $\Sigma_\gamma = \{ \zeta x : \zeta \in \gamma ,\; x \in S^1 \subset \mathbb{R}^2 \} \subset \mathbb{C}^2$.

1. Suppose that $\gamma$ lies in a sector with an angle less than $\pi$. Show that $\Sigma_\gamma$ is a Lagrangian submanifold, diffeomorphic to $\gamma \times S^1$.
2. Let an immersed closed Lagrangian surface have one double point, and let it be $\mathbb{R}^2 \cup i\mathbb{R}^2$ near this point in canonical coordinates. Remove the double point with a suitable $\Sigma_\gamma$. How does the Euler characteristic change?
3. Which curve $\gamma$ gives the Whitney sphere in $\mathbb{C}^2$ without its double point? Change $\gamma$ near $0$ so that you get an embedded torus.
:::

::: exercise exr:lagr-rotation-number {level=3}
Let $\gamma \colon \mathbb{R}/\mathbb{Z} \to \mathbb{R}^2$ be an immersion. Its rotation number is the degree of the map $\gamma'/|\gamma'|$ to $S^1$. Show that the Maslov index of the loop of the tangent lines is twice the rotation number. Which integers occur as a Maslov index?
:::

::: exercise exr:lagr-klein {level=4 source=evans2022}
On $S^2$ use the angle $\theta$ and the height $h$, so $\sigma = d\theta \wedge dh$ outside the poles. Let $L$ be the closure of the set of all pairs $(u, v)$ in $S^2 \times S^2$ such that $u$ has the coordinates $(\theta, h)$ and $v$ has the coordinates $(-2\theta, \frac h2)$, with $-1 < h < 1$.

1. Show that $L$ is an embedded surface, also at the points where $u$ is a pole.
2. Show that $L$ is Lagrangian for $\sigma \oplus \sigma$.
3. Show that $L$ is a Klein bottle.
:::

::: exercise exr:lagr-pendulum-image {level=2 compute=true}
Let $C$ be the circle with the center $1$ and the radius $1$ in the plane of $z = q + ip$. Move its points with the flow of the pendulum, $q' = p$, $p' = -\sin q$, for the time $10$. Compute the area and the Maslov index of the image with a program. Repeat this with friction, $p' = -\sin q - \frac{1}{10}p$. Explain the four numbers.
:::

::: exercise exr:lagr-lean-symmetric {level=2 lean=true}
Let $A$ be a real matrix with $n$ rows and $n$ columns. Prove that the graph of $A$ is a Lagrangian subspace of $\mathbb{R}^{2n}$ exactly if $A$ is symmetric.

```lean
example (n : ℕ) (A : Matrix (Fin n) (Fin n) ℝ) :
    (∀ u w : Fin n → ℝ, u ⬝ᵥ (A *ᵥ w) - (A *ᵥ u) ⬝ᵥ w = 0) ↔ A.IsSymm := by
  sorry
```
:::
