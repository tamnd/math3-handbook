---
title: Classifying spaces
---

The Grassmannian $\operatorname{Gr}_k(\mathbb{F}^\infty)$ classifies the bundles of rank $k$. This section computes its homotopy groups from those of $\mathrm{O}(k)$ and $\mathrm{U}(k)$, and it gives these spaces their standard names.

Let $V_k(\mathbb{F}^\infty) \subseteq (\mathbb{F}^\infty)^k$ be the set of the orthonormal lists of $k$ vectors, the union of the $V_k(\mathbb{F}^N)$. By @lem:clsp-union-products, $(\mathbb{F}^\infty)^k$ has the final topology of the spaces $(\mathbb{F}^N)^k$. Each $V_k(\mathbb{F}^N)$ is closed in $(\mathbb{F}^N)^k$, so $V_k(\mathbb{F}^\infty)$ is closed and has the final topology of the $V_k(\mathbb{F}^N)$. Let $q(x) = \operatorname{span}(x_1, \dots, x_k)$, and let $G(k)$ be $\mathrm{O}(k)$ or $\mathrm{U}(k)$. Let $\Gamma$ be Gram and Schmidt on the space $W_k$ of Section 1.5. It is continuous on each $W_k \cap (\mathbb{F}^N)^k$, so it is continuous.

::: proposition prop:clsp-frames (The bundle of frames) {lean="none: Mathlib has HomotopyGroup and Matrix.unitaryGroup, but no Grassmannian as a topological space"}

1. The space $V_k(\mathbb{F}^\infty)$ is contractible, and all its homotopy groups are $0$.
2. The map $q \colon V_k(\mathbb{F}^\infty) \to \operatorname{Gr}_k(\mathbb{F}^\infty)$ is a fibre bundle with the fibre $G(k)$.
3. The space $\operatorname{Gr}_k(\mathbb{F}^\infty)$ is path connected. The map $\partial \colon \pi_1(\operatorname{Gr}_k) \to \pi_0(G(k))$ is a bijection, and $\partial \colon \pi_i(\operatorname{Gr}_k) \to \pi_{i-1}(G(k))$ is an isomorphism for $i \geq 2$.
:::

::: proof
*Part 1.* With $A_t$ of @lem:clsp-odd-even, the maps $\Gamma(A_t x_1, \dots, A_t x_k)$ join $x$ to $\mathrm{od}(x)$. Let $y = (\mathbf{e}_2, \mathbf{e}_4, \dots, \mathbf{e}_{2k})$. The list $(1 - t) \mathrm{od}(x) + t y$ is independent, since $\mathrm{od}(x)$ uses only the odd coordinates and $y$ only the even ones. So the maps $\Gamma((1 - t) \mathrm{od}(x) + t y)$ join $\mathrm{od}(x)$ to $y$. Both homotopies are continuous on each $V_k(\mathbb{F}^N) \times I$, so they are continuous by @lem:clsp-union-products.

Now let $H$ contract a space $X$, with $H_0 = \mathrm{id}$ and $H_1$ constant, and let $g$ represent an element of $\pi_i(X, x_0)$, $i \geq 1$. Put $\Psi(s, t) = H(g(s), t)$ and $p(t) = H(x_0, t)$. Let $c$ be the centre of $I^i$ and $r(s) = 2 \lVert s - c \rVert_\infty$. Let $\gamma(s) = (c + 2 (s - c), 1)$ for $r(s) \leq \tfrac12$ and $\gamma(s) = (c + (s - c) / r(s), 2 - 2 r(s))$ for $r(s) \geq \tfrac12$. The formulas agree where $r = \tfrac12$, and $\gamma(s) = (s, 0)$ on $\partial I^i$. The maps $\Psi((1 - u)(s, 0) + u \gamma(s))$ form a homotopy from $g$ that keeps $\partial I^i$ at $x_0$. At $u = 1$ the map is $p(\tau(s))$ with $\tau = \min(1, 2 - 2r)$, and $p((1 - v) \tau(s))$ joins it to $x_0$. For $i = 0$, $H$ joins each point to the point $H_1(X)$.

*Part 2.* Let $U$ and $h \colon U \times Q_1 \to \gamma_k$ be as in the proof of @prop:clsp-tautological, for a plane $Q_1$ with an orthonormal frame $z$. Let $w_j(Q)$ be the vector of $h(Q, z_j)$, and let $\sigma = \Gamma(w_1, \dots, w_k)$. This is a continuous map $U \to V_k(\mathbb{F}^\infty)$ with $q \sigma = \mathrm{id}$. The map $x \mapsto (q(x), (\langle x_j, \sigma_i(q(x)) \rangle)_{i, j})$ from $q^{-1}(U)$ to $U \times G(k)$ has the inverse $(Q, a) \mapsto (\sum_i a_{ij} \sigma_i(Q))_j$. Both maps are continuous by @lem:clsp-union-products, since the sums and the inner products are continuous on each stage. The matrices $a$ that give frames of $Q$ are exactly the elements of $G(k)$.

*Part 3.* The map $q$ is onto, so $\operatorname{Gr}_k$ is path connected by part 1. By part 3 of @lem:clsp-lifting-cubes, $q$ is a Serre fibration. Apply @thm:clsp-homotopy-sequence, with a frame $x^0$ as the base point. Since the groups of $V_k(\mathbb{F}^\infty)$ are $0$, exactness at $\pi_{i-1}(G(k))$ makes $\partial$ onto, and exactness at $\pi_i(\operatorname{Gr}_k)$ gives $\partial^{-1}(0) = 0$. For $i \geq 2$, $\partial$ is a homomorphism, so it is injective. For $i = 1$, let $\partial [f] = \partial [g]$. The ends of the lifts $\tilde{f}$ and $\tilde{g}$ lie in one path component of the fibre, so a path $h$ in the fibre joins them. The loop $\tilde{f} \cdot h \cdot \tilde{g}^{-1}$ is null homotopic, so its image $f \cdot c \cdot g^{-1}$ is null homotopic, where $c$ is constant. So $[f] = [g]$.
:::

The group $\mathrm{O}(k)$ has the two path components $\det = \pm 1$, by @lem:clsp-groups. So $\pi_1(\operatorname{Gr}_k(\mathbb{R}^\infty))$ has two elements, and it is $\mathbb{Z}/2$. The group $\pi_1(\operatorname{Gr}_k(\mathbb{C}^\infty))$ is $0$. For $k = 1$ the real case is the fact of Section 1.1 that $\mathbb{R}P^\infty$ has two classes of loops, here for based loops.

The frames with the orientation of their span give a map $\tilde{q} \colon V_k(\mathbb{R}^\infty) \to \widetilde{\operatorname{Gr}}_k$. The proof of part 2, with the frames $\sigma$ and $\sigma'$ over the two sheets as in Section 1.4, makes $\tilde{q}$ a bundle with the fibre $SO(k)$. So $\pi_1(\widetilde{\operatorname{Gr}}_k) = 0$, and $\pi_i(\widetilde{\operatorname{Gr}}_k) \cong \pi_{i-1}(SO(k))$ for $i \geq 2$.

::: definition def:clsp-classifying-space (Classifying spaces) {lean="none: Mathlib has Bundle.Trivialization, and this chapter defines these spaces as Grassmannians"}
The spaces $BO(k) = \operatorname{Gr}_k(\mathbb{R}^\infty)$, $BSO(k) = \widetilde{\operatorname{Gr}}_k$ and $BU(k) = \operatorname{Gr}_k(\mathbb{C}^\infty)$ are the **classifying spaces** of the groups $\mathrm{O}(k)$, $SO(k)$ and $\mathrm{U}(k)$. Their universal bundles are $\gamma_k$, $\tilde{\gamma}_k$ and $\gamma_k$.
:::

By @thm:clsp-classification, the homotopy classes of maps from a paracompact Hausdorff space into these spaces are the bundles of rank $k$ up to isomorphism, with orientations for $BSO(k)$. For example $BO(1) = \mathbb{R}P^\infty$ and $BU(1) = \mathbb{C}P^\infty$.

*Sums.* For $P \in \operatorname{Gr}_k$ and $Q \in \operatorname{Gr}_l$ let $\mu(P, Q) = \mathrm{od}(P) \oplus \mathrm{ev}(Q)$, with $\mathrm{od}$ and $\mathrm{ev}$ from Section 1.5. Over $\operatorname{Gr}_k \times \operatorname{Gr}_l$ let $E = \mathrm{pr}_1^* \gamma_k \oplus \mathrm{pr}_2^* \gamma_l$. The map $(v, w) \mapsto \mathrm{od}(v) + \mathrm{ev}(w)$ on $E$ is continuous by @lem:clsp-odd-even and @lem:clsp-union-products. It is linear on each fibre, and injective there, since $\mathrm{od}$ and $\mathrm{ev}$ are injective with orthogonal images. By @lem:clsp-injections, $\mu \colon BO(k) \times BO(l) \to BO(k + l)$ is continuous and $\mu^* \gamma_{k+l} \cong E$. So if $f$ and $g$ classify $E_1$ and $E_2$ over $X$, then $\mu \circ (f, g)$ classifies $E_1 \oplus E_2$. The same holds for $BU$.

*Complex bundles as real bundles.* The map $\mathbb{C}^\infty \to \mathbb{R}^\infty$ that sends $(z_j)$ to $(\operatorname{Re} z_1, \operatorname{Im} z_1, \operatorname{Re} z_2, \dots)$ is $\mathbb{R}$-linear and injective. By @lem:clsp-injections for the real bundle under $\gamma_k$, it gives a map $BU(k) \to BO(2k)$, which views a complex plane as a real plane of dimension $2k$. This map classifies the real bundle under each complex bundle.

The names come from a general result, which we state without proof and do not use.

::: proposition prop:clsp-milnor (Milnor) {lean="none: Mathlib has IsTopologicalGroup, but no classifying space of a topological group"}
For each topological group $G$ there is a fibre bundle $G \to EG \to BG$ with $EG$ contractible.
:::

Hatcher states the result in this form and attributes it to Milnor [@hatcher2002, Section 4.3, p. 409]; the paper has two parts [@milnor1956a; @milnor1956b]. We do not prove it here. For $G = \mathrm{O}(k)$ and $G = \mathrm{U}(k)$, @prop:clsp-frames gives such a bundle, with $EG = V_k(\mathbb{F}^\infty)$ and $BG = \operatorname{Gr}_k(\mathbb{F}^\infty)$.

::: check chk:clsp-classifying-spaces

1. Use part 3 of @prop:clsp-frames to show that $\pi_2(BU(1)) \cong \pi_1(S^1)$.
2. In the proof of part 1, why does the second homotopy start from $\mathrm{od}(x)$ and not from $x$?
3. What is the plane $\mu(\mathbb{R} \mathbf{e}_1, \mathbb{R} \mathbf{e}_1)$?
:::
