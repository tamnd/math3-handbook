---
title: The dual group
---

## Characters

::: definition def:pont-character (Character of an LCA group)
A character of an LCA group $G$ is a continuous homomorphism $\chi \colon G \to \mathbb{T}$. As a function with complex values it is continuous and satisfies @eq:pont-wave.
:::

For a finite group with the discrete topology every homomorphism is continuous, and these are the [[character-of-group|characters]] of A5 and of Chapter 9. In general continuity matters. The group $\mathbb{R}$ has homomorphisms into $\mathbb{T}$ that are not continuous, but they are not measurable and play no part here.

The product $(\chi \psi)(x) = \chi(x) \psi(x)$ of two characters is a character. The constant function $1$ is the neutral element, and the inverse of $\chi$ is $\overline{\chi}$. So the characters form an abelian group, and we give it a topology. For a compact set $K \subseteq G$ and $\varepsilon > 0$ let
$$ W(K, \varepsilon) = \{ \chi : |\chi(x) - 1| < \varepsilon \text{ for all } x \in K \} . $$ {#eq:pont-neighbourhood}

::: definition def:pont-dual (Dual group)
The **Pontryagin dual** $\hat G$ of an LCA group $G$ is the group of its characters with the [[compact-open-topology|compact-open topology]] (@def:fsp-compact-open).
:::

By @thm:fsp-compact-open-metric this is the topology of uniform convergence on compact sets. The sets $\chi \, W(K, \varepsilon)$ form a base of neighbourhoods of $\chi$, since $|\chi \psi - \chi| = |\psi - 1|$. The group operations are continuous, because $|\chi \psi - \chi' \psi'| \le |\chi - \chi'| + |\psi - \psi'|$ and $|\overline{\chi} - \overline{\chi'}| = |\chi - \chi'|$. So $\hat G$ is a topological group, and it is Hausdorff by @prop:fsp-hausdorff.

@fig:pont-compact-open shows such a neighbourhood for $G = \mathbb{R}$. A character near $1$ may wind around the circle as often as it likes far away from $0$, but it must stay near $1$ on $K$.

::: figure fig:pont-compact-open {fig=n8-pont-compact-open width=0.95}
The neighbourhood $W(K, \varepsilon)$ of the trivial character of $\mathbb{R}$ for $K = [-1, 1]$ and $\varepsilon = \frac12$. The curves are the angles $2\pi x \xi$ of $e^{2\pi i x \xi}$, reduced to $(-\pi, \pi]$. The box is $K$ times the angles with $|e^{i\alpha} - 1| < \frac12$, that is $|\alpha| < 0.5054$. The character with $\xi = 0.06$ (solid) stays in the box over $K$, and the one with $\xi = 0.3$ (dashed) leaves it. The neighbourhood is the interval $|\xi| < 0.0804$.
:::

## The duals of the line, the circle and the integers

::: theorem thm:pont-dual-examples (Four duals)
1. The characters of $\mathbb{R}$ are $\chi_\xi(x) = e^{2\pi i x\xi}$, $\xi \in \mathbb{R}$, and $\xi \mapsto \chi_\xi$ is an isomorphism of topological groups $\mathbb{R} \cong \hat{\mathbb{R}}$.
2. The characters of $\mathbb{T}$ are $e_n(\theta) = e^{in\theta}$, $n \in \mathbb{Z}$, and $n \mapsto e_n$ is an isomorphism of topological groups $\mathbb{Z} \cong \hat{\mathbb{T}}$.
3. The characters of $\mathbb{Z}$ are $n \mapsto e^{in\theta}$, $\theta \in \mathbb{T}$, and this gives an isomorphism of topological groups $\mathbb{T} \cong \hat{\mathbb{Z}}$.
4. The characters of $\mathbb{Z}/N\mathbb{Z}$ are $\chi_k(j) = e^{2\pi i jk/N}$, $k \in \mathbb{Z}/N\mathbb{Z}$, and $k \mapsto \chi_k$ is an isomorphism $\mathbb{Z}/N\mathbb{Z} \cong \widehat{\mathbb{Z}/N\mathbb{Z}}$.
:::

::: proof
1. Each $\chi_\xi$ is a character, and $\xi \mapsto \chi_\xi$ is an injective homomorphism. Let $\chi$ be a character of $\mathbb{R}$. Since $\chi(0) = 1$ and $\chi$ is continuous, some $a > 0$ has $c = \int_0^a \chi(t) \, dt \ne 0$. Then
$$ c \, \chi(x) = \int_0^a \chi(x + t) \, dt = \int_x^{x + a} \chi(t) \, dt . $$
The right side is differentiable, so $\chi$ is. Differentiating $\chi(x + y) = \chi(x) \chi(y)$ in $y$ at $0$ gives $\chi' = \lambda \chi$ with $\lambda = \chi'(0)$, so $\chi(x) = e^{\lambda x}$. As $|\chi| = 1$, $\lambda$ is imaginary, and $\chi = \chi_\xi$ with $\lambda = 2\pi i \xi$.
For the topology, let $K = [-R, R]$. If $|\xi| < \frac{\varepsilon}{2\pi R}$, then $|e^{2\pi i x \xi} - 1| \le 2\pi |x| |\xi| < \varepsilon$ on $K$, so $\chi_\xi \in W(K, \varepsilon)$, and the map is continuous. Conversely let $\chi_\xi \in W([-1, 1], \varepsilon)$ with $\varepsilon \le 2$. Then $|\xi| < \frac12$, since otherwise $x = \frac{1}{2\xi}$ lies in $[-1, 1]$ and $\chi_\xi(x) = -1$. With $x = 1$ we get $\varepsilon > |e^{2\pi i \xi} - 1| = 2 \sin \pi |\xi| \ge 4 |\xi|$. So the inverse map is continuous.
2. Let $\chi$ be a character of $\mathbb{T}$. Then $\theta \mapsto \chi(\theta)$ is a character of $\mathbb{R}$, so it is $e^{i\lambda\theta}$ with $\lambda \in \mathbb{R}$ by part 1. It is $1$ at $\theta = 2\pi$, so $\lambda \in \mathbb{Z}$. For $n \ne 0$ we have $e_n(\frac{\pi}{n}) = -1$, so $W(\mathbb{T}, 1) = \{1\}$. Hence $\hat{\mathbb{T}}$ is discrete, like $\mathbb{Z}$.
3. A character of $\mathbb{Z}$ is determined by $\chi(1) = e^{i\theta}$, and every $\theta$ occurs. The compact subsets of $\mathbb{Z}$ are finite. So the topology of $\hat{\mathbb{Z}}$ is that of convergence at each $n$. Since $e^{in\theta}$ is continuous in $\theta$, and $\chi \mapsto \chi(1)$ is continuous on $\hat{\mathbb{Z}}$, the bijection is a homeomorphism.
4. Here $\chi(1)$ is an $N$-th root of unity $e^{2\pi i k/N}$, and it determines $\chi$. Both groups are finite and Hausdorff, so they are discrete.
:::

The duals come in pairs, as @fig:pont-dual-pairs shows. The dual of the circle is $\mathbb{Z}$, and the dual of $\mathbb{Z}$ is the circle. The isomorphisms are choices of coordinates. On $\mathbb{R}$ one could also write the characters as $e^{ix\xi}$, and Section 10.6 shows what changes.

::: figure fig:pont-dual-pairs {fig=n8-pont-dual-pairs width=0.8}
The four groups and their duals. An arrow leads from a group to its dual. The line and the finite cyclic group are isomorphic to their duals, and $\mathbb{T}$ and $\mathbb{Z}$ are exchanged. Compact groups are in the accent colour, and discrete groups have a double frame. Compactness and discreteness are exchanged by the arrows.
:::

## The characters of the algebra $L^1(G)$

For $\ell^1(\mathbb{Z})$ N7 found that the characters of the Banach algebra are the points of the circle (@prop:gelf-l1-characters), and it announced a group behind this. The circle is there as the dual of $\mathbb{Z}$, and the same holds for each $G$. We call a linear functional $\varphi \ne 0$ on $L^1(G)$ with $\varphi(f * g) = \varphi(f) \varphi(g)$ a [[banach-algebra-character|character of the algebra]] $L^1(G)$. N7 assumes a unit in this definition. We have one only for discrete $G$, so we prove what we need directly.

::: proposition prop:pont-gelfand (Characters of $G$ and of $L^1(G)$)
1. For $\chi \in \hat G$ the map $\varphi_\chi(f) = \int_G f(x) \overline{\chi(x)} \, dx$ is a character of the algebra $L^1(G)$. Each character of $L^1(G)$ is $\varphi_\chi$ for exactly one $\chi \in \hat G$.
2. The compact-open topology of $\hat G$ is the weak-star topology of the functionals $\varphi_\chi$.
3. The dual $\hat G$ is an LCA group.
:::

::: proof
Part 1. We have $|\varphi_\chi(f)| \le \lVert f \rVert_1$. Let $f, g \in C_c(G)$. Since $\varphi_\chi(\tau_y f) = \overline{\chi(y)} \, \varphi_\chi(f)$, @eq:pont-sums gives $\varphi_\chi(f * g)$ as the limit of the sums $\sum_j c_j \overline{\chi(y_j)} \, \varphi_\chi(f)$. Here $\sum_j c_j \overline{\chi(y_j)} = \int g \sum_j h_j \overline{\chi(y_j)}$. If $|\chi - 1| < \varepsilon$ on $V$, this differs from $\int g \overline{\chi} = \varphi_\chi(g)$ by at most $\varepsilon \lVert g \rVert_1$. So
$$ \varphi_\chi(f * g) = \varphi_\chi(f) \varphi_\chi(g) , $$ {#eq:pont-multiplicative}
and by density this holds on $L^1(G)$. If $\varphi_\chi = \varphi_\psi$, then $\int f (\overline{\chi} - \overline{\psi}) = 0$ for all $f \in C_c(G)$, and $\chi = \psi$.

Let $\varphi$ be a character of $L^1(G)$. Then $|\varphi(f)| \le \lVert f \rVert_1$. Otherwise some $f$ has $\lVert f \rVert_1 < 1$ and $\varphi(f) = 1$. The sum $g$ of the powers $f, f * f, \dots$ converges and satisfies $g = f + f * g$, so $\varphi(g) = 1 + \varphi(g)$, which is impossible. Choose $f \in C_c(G)$ with $\varphi(f) \ne 0$, and define $\chi$ by $\overline{\chi(y)} = \varphi(\tau_y f) / \varphi(f)$. It is continuous by @lem:pont-translation. From $\tau_y f * g = f * \tau_y g$ we get $\varphi(\tau_y f) \varphi(g) = \varphi(f) \varphi(\tau_y g)$, so
$$ \varphi(\tau_y g) = \overline{\chi(y)} \, \varphi(g) \qquad \text{for all } g \in L^1(G) . $$ {#eq:pont-translate-character}
With $g = \tau_z f$ this gives $\chi(y + z) = \chi(y) \chi(z)$. Also $|\chi| \le \lVert f \rVert_1 / |\varphi(f)|$. A bounded homomorphism into the nonzero complex numbers has $|\chi| = 1$, since the powers of $\chi(y)$ and $\chi(-y)$ are bounded. So $\chi \in \hat G$. The computation of the first paragraph, with @eq:pont-translate-character, gives $\varphi(f * g) = \varphi(f) \varphi_\chi(g)$ for $g \in C_c(G)$. Hence $\varphi = \varphi_\chi$.

Part 2. Let $f \in L^1(G)$ and $\varepsilon > 0$. Choose $g \in C_c(G)$ with $\lVert f - g \rVert_1 < \varepsilon$ and let $K = \operatorname{supp} g$. If $\psi \in \chi W(K, \varepsilon)$, then $|\varphi_\psi(f) - \varphi_\chi(f)| \le 2\varepsilon + \varepsilon \lVert g \rVert_1$. So $\chi \mapsto \varphi_\chi(f)$ is continuous on $\hat G$, and the weak-star topology is contained in the compact-open topology.
For the converse give $\hat G$ the weak-star topology. We have
$$ |\varphi_\psi(\tau_y f) - \varphi_\chi(\tau_x f)| \le \lVert \tau_y f - \tau_x f \rVert_1 + |\varphi_\psi(\tau_x f) - \varphi_\chi(\tau_x f)| , $$
so $(\psi, y) \mapsto \varphi_\psi(\tau_y f)$ is continuous on $\hat G \times G$. Take $\chi \in \hat G$ and $f$ with $\varphi_\chi(f) \ne 0$. By @eq:pont-translate-character the function $(\psi, y) \mapsto \psi(y)$ is continuous where $\varphi_\psi(f) \ne 0$, which is a neighbourhood of $\{\chi\} \times G$. Let $K \subseteq G$ be compact. The open set of the $(\psi, y)$ with $|\psi(y) - \chi(y)| < \varepsilon$ contains $\{\chi\} \times K$. By @thm:tcpt-tube it contains $U \times K$ for a weak-star neighbourhood $U$ of $\chi$, and $U \subseteq \chi W(K, \varepsilon)$.

Part 3. Let $D$ be the set of all linear functionals $\varphi$ on $L^1(G)$ of norm at most $1$ with $\varphi(f * g) = \varphi(f) \varphi(g)$ for all $f, g$. By part 1 it consists of $0$ and the $\varphi_\chi$. The conditions are weak-star closed, so $D$ is a closed subset of the unit ball, which is compact by the Banach-Alaoglu theorem (@thm:wtop-alaoglu). By part 2, $\hat G$ is homeomorphic to the open subset $D \setminus \{0\}$ of a compact Hausdorff space, so it is locally compact. We saw above that it is a Hausdorff topological group.
:::

For $G = \mathbb{Z}$ the character $\varphi_w(x) = \sum_n x_n w^n$ of N7 belongs to the $\chi$ with $\chi(1) = \overline{w}$. This theorem in general is due to Gelfand and Raikov [@gelfandraikov1943]. They also show that there are always enough characters: for $x \ne 0$ in an LCA group some $\chi \in \hat G$ has $\chi(x) \ne 1$. We do not prove this. For the groups of @thm:pont-dual-examples it is visible from the list.

::: check chk:pont-dual
1. For which $\xi$ is the character $\chi_\xi$ of $\mathbb{R}$ equal to $1$ on all of $\mathbb{Z}$?
2. Find a compact $K \subseteq \mathbb{Z}$ and an $\varepsilon > 0$ such that $W(K, \varepsilon)$ is the arc $|\theta| < \frac{\pi}{6}$ of $\hat{\mathbb{Z}} = \mathbb{T}$.
3. Why is the map $f \mapsto \int f$ a character of the algebra $L^1(G)$, and to which $\chi$ does it belong?
:::
