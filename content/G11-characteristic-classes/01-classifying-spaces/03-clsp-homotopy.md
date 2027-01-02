---
title: Homotopic maps give isomorphic bundles
---

Let $I = [0, 1]$. For a bundle $E$ over $X \times I$ we write $E_t$ for its restriction to $X \times \{ t \}$, a bundle over $X$. Let $\pi \colon X \times I \to X \times I$ be the map $(x, t) \mapsto (x, 0)$. The bundle $\pi^* E_0$ has the fibre $E_{(x, 0)}$ at each point $(x, t)$.

::: theorem thm:clsp-homotopy (Homotopy invariance) {lean="none: Mathlib has Bundle.Pullback and ContinuousMap.Homotopy, but not this theorem"}
Let $X$ be a paracompact Hausdorff space, and let $E$ be a bundle over $X \times I$.

1. There is an isomorphism $E \cong \pi^* E_0$ that is the identity over $X \times \{ 0 \}$.
2. In particular $E_0 \cong E_1$ as bundles over $X$.
3. If $E$ is an oriented real bundle, and $\pi^* E_0$ has the orientation of $E_0$ on each fibre, the isomorphism of part 1 preserves the orientations.
:::

::: proof
*Step 1.* Let $a < c < b$, and let $E$ be a bundle over $X \times [a, b]$ that is trivial over $X \times [a, c]$ and over $X \times [c, b]$. Then $E$ is trivial. Indeed, take trivializations $h_1$ and $h_2$ of the two parts. Over $X \times \{ c \}$ we have $h_1 h_2^{-1}(x, c, v) = (x, c, g(x) v)$ with a continuous $g \colon X \to \mathrm{GL}_k(\mathbb{F})$. Replace $h_2$ by $h_2'$, where $h_2'(e) = (x, t, g(x) v)$ if $h_2(e) = (x, t, v)$. Then $h_1$ and $h_2'$ agree over $X \times \{ c \}$. Together they form a bijection $E \to X \times [a, b] \times \mathbb{F}^k$, which is continuous with a continuous inverse, since it is so on two closed sets that cover.

*Step 2.* Each $x \in X$ has an open neighbourhood $U$ with $E$ trivial over $U \times I$. For each $t \in I$ there is a product $U_t \times J_t$ of open sets that contains $(x, t)$, over which $E$ is trivial. Finitely many $J_t$ cover the compact $I$. Let $U$ be the intersection of the corresponding $U_t$. A Lebesgue number of the cover gives $0 = s_0 < s_1 < \cdots < s_m = 1$ with $E$ trivial over each $U \times [s_{l-1}, s_l]$. Apply step 1 $m - 1$ times.

*Step 3.* There are open sets $V_1, V_2, \dots$ that cover $X$, with $E$ trivial over each $V_m \times I$. Take the open cover $(U_\alpha)$ of step 2 and a partition of unity $(\psi_\alpha)$ dominated by it (@thm:metz-partition). For a finite nonempty set $S$ of indices, let $V_S$ be the set of the points $x$ with $\psi_\alpha(x) > 0$ for $\alpha \in S$ and $\psi_\alpha(x) > \psi_\beta(x)$ for all $\alpha \in S$ and $\beta \notin S$. Near each point only finitely many $\psi_\beta$ are not $0$, so near it $V_S$ is given by finitely many strict inequalities, and $V_S$ is open. For $\alpha \in S$ we get $V_S \subseteq \operatorname{supp} \psi_\alpha \subseteq U_\alpha$. If $S \neq S'$ have $m$ elements each, take $\alpha \in S \setminus S'$ and $\beta \in S' \setminus S$. Then $\psi_\alpha > \psi_\beta$ on $V_S$ and $\psi_\beta > \psi_\alpha$ on $V_{S'}$, so $V_S \cap V_{S'} = \emptyset$. Let $V_m$ be the union of the $V_S$ with $m$ elements. The point $x$ lies in $V_S$ for $S = \{ \alpha : \psi_\alpha(x) > 0 \}$, so the $V_m$ cover $X$. The bundle is trivial over each $V_S \times I$, and these sets are disjoint and open for a fixed $m$, so it is trivial over $V_m \times I$.

*Step 4.* Take a partition of unity $(\varphi_m)$ dominated by $(V_m)$. Let $\psi_0 = 0$ and $\psi_i = \varphi_1 + \cdots + \varphi_i$. Let
$$ f_i \colon X \times I \to X \times I , \qquad f_i(x, t) = (x, \min(t, \psi_i(x))) . $$
Then $f_0 = \pi$. The maps $f_i$ and $f_{i-1}$ agree outside $\operatorname{supp} \varphi_i \times I$, and both map $V_i \times I$ into itself. Fix a trivialization $\Psi$ of $E$ over $V_i \times I$. Define $u_i \colon f_i^* E \to f_{i-1}^* E$ by
$$ u_i(y, e) = \big( y, \ \Psi^{-1}(f_{i-1}(y), v) \big) \quad \text{if } \Psi(e) = (f_i(y), v) , \ y \in V_i \times I , $$
and by $u_i(y, e) = (y, e)$ for $y$ outside $\operatorname{supp} \varphi_i \times I$. The two formulas agree where both apply, and each one is continuous on an open set. So $u_i$ is a homomorphism. It is an isomorphism on each fibre, so it is an isomorphism. Since $f_i(x, 0) = (x, 0) = f_{i-1}(x, 0)$, it is the identity over $X \times \{ 0 \}$. @fig:clsp-homotopy shows the graphs of the $\psi_i$.

*Step 5.* The supports of the $\varphi_i$ are locally finite. So each point $x$ has a neighbourhood $N$ that meets $\operatorname{supp} \varphi_i$ only for $i \leq n$, for some $n$. On $N$ we have $\psi_i = 1$ for $i \geq n$, so $f_i = \mathrm{id}$ on $N \times I$ for $i \geq n$, and $u_i = \mathrm{id}$ over $N \times I$ for $i > n$. Over $N \times I$ let $u = u_1 \circ u_2 \circ \cdots \circ u_n$, a map from $f_n^* E = E$ to $f_0^* E = \pi^* E_0$. A larger $n$ adds only identity maps, so these local maps agree and define an isomorphism $u \colon E \to \pi^* E_0$. It is the identity over $X \times \{ 0 \}$. This is part 1. Over $X \times \{ 1 \}$ the bundle $\pi^* E_0$ is $E_0$, which gives part 2.

*Step 6.* For part 3, let $\sigma(x, t) = 1$ if $u$ preserves the orientation of the fibre at $(x, t)$, and $\sigma(x, t) = -1$ otherwise. In local trivializations that preserve the orientations, $u$ is a matrix that depends continuously on the point, and $\sigma$ is the sign of its determinant. So $\sigma$ is locally constant. It is constant on the connected set $\{ x \} \times I$, and it is $1$ at $t = 0$.
:::

::: figure fig:clsp-homotopy {fig=g11-clsp-homotopy width=0.97}
The square $X \times I$ for an interval $X$, with the graphs of $\psi_1$, $\psi_2$ and $\psi_3 = 1$ for three functions $\varphi_i$ of a partition of unity. The map $f_i$ moves each point above the graph of $\psi_i$ down to the graph. The isomorphism $u_i$ changes the bundle only over the support of $\varphi_i$, where $E$ is trivial.
:::

The isomorphism classes of bundles of rank $k$ over $X$ form a set, which we call $\operatorname{Vect}_k(X)$. It is a set since each bundle is isomorphic to one made by @thm:vbd-cocycle from an open cover and continuous maps. A map $f \colon X \to Y$ gives the map $f^* \colon \operatorname{Vect}_k(Y) \to \operatorname{Vect}_k(X)$.

::: corollary cor:clsp-homotopy-equivalence (Homotopy equivalences and contractible spaces) {lean="none: Mathlib has ContinuousMap.HomotopyEquiv and Bundle.Pullback, but not this statement"}
Let $X$ and $Y$ be paracompact Hausdorff spaces, and let $E$ be a bundle over a space $B$.

1. If $f_0, f_1 \colon X \to B$ are homotopic, then $f_0^* E \cong f_1^* E$. If $E$ is oriented, the isomorphism preserves the orientations.
2. Each bundle over a contractible paracompact Hausdorff space is trivial.
3. A homotopy equivalence $f \colon X \to Y$ gives a bijection $f^* \colon \operatorname{Vect}_k(Y) \to \operatorname{Vect}_k(X)$.
:::

::: proof
*Part 1.* Let $H \colon X \times I \to B$ be a homotopy from $f_0$ to $f_1$. The restrictions of $H^* E$ to $X \times \{ 0 \}$ and to $X \times \{ 1 \}$ are $f_0^* E$ and $f_1^* E$. Apply parts 2 and 3 of @thm:clsp-homotopy.

*Part 2.* The identity of $X$ is homotopic to a constant map $c$, with the value $x_0$. So $E = \mathrm{id}^* E \cong c^* E$. The bundle $c^* E$ is $X \times E_{x_0}$, and a basis of $E_{x_0}$ trivializes it.

*Part 3.* Let $g \colon Y \to X$ be a homotopy inverse. By part 1, $f^* g^* = (g f)^* = \mathrm{id}$ on $\operatorname{Vect}_k(X)$ and $g^* f^* = (f g)^* = \mathrm{id}$ on $\operatorname{Vect}_k(Y)$.
:::

The cube $I^n$ and the disc $D^n$ are contractible and compact Hausdorff. So each bundle over them is trivial, a fact that Sections 1.6 and 1.7 use. Two trivializations of the same bundle differ by a map to $\mathrm{GL}_k(\mathbb{F})$, and Section 1.6 studies such maps over the sphere $S^{n-1}$.

::: check chk:clsp-homotopy

1. Where does the proof of @thm:clsp-homotopy use that $X$ is paracompact and Hausdorff? Why does step 4 need a countable family of open sets, and not only the cover $(U_\alpha)$ of step 2?
2. Let $E$ be the Möbius band over $S^1$, and let $F$ be a bundle over $S^1 \times I$ with $F_0 \cong E$. What is $F_1$? Can $F$ be trivial over $S^1 \times \{ \tfrac12 \}$?
3. Use @cor:clsp-homotopy-equivalence to show that each bundle over $\mathbb{R}^n$ is trivial.
:::
