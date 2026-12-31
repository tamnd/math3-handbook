---
title: Fundamental weights and the Weyl vector
---

The fundamental weights of $X^{(1)}$ come from those of $\dot{\mathfrak{g}}$ by adding multiples of $\Lambda_0$. The comarks give the levels, and the dual Coxeter number gives the level of $\rho$.

Keep the notation of @sec:afla-roots. The values $\langle \lambda, \alpha_i^\vee \rangle$ for $i = 0, \dots, \ell$ fix $\lambda \in \mathfrak{h}^*$ only up to a multiple of $\delta$, since $\delta$ vanishes on all coroots and $\delta(d) = 1$. We fix the multiple by the value at $d$.

::: definition def:afla-fundamental (Fundamental weights of $X^{(1)}$) {lean="none: planned for Math3/A20/Ch05Loop.lean, which is not written yet"}
The *fundamental weights* of $\hat{\mathfrak{g}}$ are the $\Lambda_0, \dots, \Lambda_\ell \in \mathfrak{h}^*$ with $\langle \Lambda_i, \alpha_j^\vee \rangle = \delta_{ij}$ and $\langle \Lambda_i, d \rangle = 0$. A weight $\lambda \in \mathfrak{h}^*$ is *integral* if all $\langle \lambda, \alpha_i^\vee \rangle$ are integers, and *dominant integral* if moreover they are $\ge 0$. Let $P$ and $P_+$ be the sets of these weights.
:::

The weight $\Lambda_0$ is the one of @sec:ivbf-affine. It vanishes on $\alpha_1^\vee, \dots, \alpha_\ell^\vee$, so on $\dot{\mathfrak{h}}$, and $\langle \Lambda_0, K \rangle = \langle \Lambda_0, \alpha_0^\vee + \theta^\vee \rangle = 1$. Let $\omega_1, \dots, \omega_\ell \in \dot{\mathfrak{h}}^*$ be the [[fundamental-weight|fundamental weights]] of $\dot{\mathfrak{g}}$, with $\langle \omega_i, \alpha_j^\vee \rangle = \delta_{ij}$, and let $\dot\rho = \omega_1 + \dots + \omega_\ell$ be the Weyl vector of $\dot{\mathfrak{g}}$ (@prop:wchf-rho). As in @sec:afla-realization, they vanish on $K$ and $d$.

::: proposition prop:afla-weights (Weights of $X^{(1)}$) {lean="none: planned for Math3/A20/Ch05Loop.lean, which is not written yet"}
1. $\Lambda_i = \omega_i + a_i^\vee \Lambda_0$ for $i = 1, \dots, \ell$.
2. $P = \bigoplus_i \mathbb{Z}\Lambda_i \oplus \mathbb{C}\delta$ and $P_+ = \sum_i \mathbb{Z}_{\ge 0}\Lambda_i + \mathbb{C}\delta$. The weight $\lambda = \sum_i m_i \Lambda_i + c\delta$ has the level $k = \sum_i a_i^\vee m_i$, and $k \ge 0$ for $\lambda \in P_+$.
3. For each $k \ge 0$ there are finitely many elements of $P_+$ of level $k$ modulo $\mathbb{C}\delta$. The map $\lambda \mapsto \lambda|_{\dot{\mathfrak{h}}}$ is a bijection from this set to the set of dominant integral weights $\mu$ of $\dot{\mathfrak{g}}$ with $\langle \mu, \theta^\vee \rangle \le k$.
4. The vector $\rho = \Lambda_0 + \dots + \Lambda_\ell$ is a Weyl vector of $\hat{\mathfrak{g}}$ (@def:ivbf-weyl-vector), and $\rho = \dot\rho + h^\vee \Lambda_0$, where $h^\vee$ is the dual Coxeter number. Its level is $h^\vee$.
:::

::: proof
*Part 1.* Both sides vanish at $d$. At $\alpha_j^\vee$ with $j \ge 1$ the right side is $\delta_{ij} + 0$. At $\alpha_0^\vee = K - \theta^\vee$ it is $-\langle \omega_i, \theta^\vee \rangle + a_i^\vee = 0$, since $\theta^\vee = \sum_{j \ge 1} a_j^\vee \alpha_j^\vee$ (@prop:afla-form).

*Part 2.* The coroots and $d$ form a basis of $\mathfrak{h}$, and $\Lambda_0, \dots, \Lambda_\ell, \delta$ is its dual basis. So $\lambda = \sum_i \langle \lambda, \alpha_i^\vee \rangle \Lambda_i + \langle \lambda, d \rangle \delta$, which gives $P$ and $P_+$. The level is $\langle \lambda, K \rangle = \sum_i a_i^\vee m_i$, since $\delta(K) = 0$. All $a_i^\vee > 0$, so $k \ge 0$ on $P_+$.

*Part 3.* Modulo $\mathbb{C}\delta$, an element of $P_+$ of level $k$ is a tuple $(m_0, \dots, m_\ell)$ of integers $m_i \ge 0$ with $\sum_i a_i^\vee m_i = k$. Each $m_i \le k$, so there are finitely many. By part 1 the restriction to $\dot{\mathfrak{h}}$ is $\mu = \sum_{i \ge 1} m_i \omega_i$, which is dominant integral, and $\langle \mu, \theta^\vee \rangle = \sum_{i \ge 1} a_i^\vee m_i = k - m_0 \le k$. Conversely, given $\mu$, the numbers $m_i = \langle \mu, \alpha_i^\vee \rangle$ for $i \ge 1$ and $m_0 = k - \langle \mu, \theta^\vee \rangle$ give the unique preimage.

*Part 4.* $\langle \rho, \alpha_j^\vee \rangle = 1$ for all $j$. By part 1, $\rho = \Lambda_0 + \sum_{i \ge 1}(\omega_i + a_i^\vee \Lambda_0) = \dot\rho + (1 + \sum_{i \ge 1} a_i^\vee)\Lambda_0$. Since $a_0^\vee = 1$, the coefficient is $h^\vee = \sum_i a_i^\vee$ (@def:gcmx-marks). The level of $\dot\rho$ is $0$, so the level of $\rho$ is $h^\vee$.
:::

By @def:ivbf-weyl-vector the other Weyl vectors are $\rho + c\delta$; our choice is the one with $\langle \rho, d \rangle = 0$. Since $\langle \dot\rho, \theta^\vee \rangle = \sum_{i \ge 1} a_i^\vee$, part 4 also gives $h^\vee = 1 + \langle \dot\rho, \theta^\vee \rangle$.

::: example ex:afla-levels (Weights of low level)
For $A_\ell^{(1)}$ all comarks are $1$, since $\theta^\vee = \alpha_1^\vee + \dots + \alpha_\ell^\vee$. So the elements of $P_+$ of level $k$ modulo $\mathbb{C}\delta$ are the $\sum_i m_i \Lambda_i$ with $m_0 + \dots + m_\ell = k$, and there are $\binom{k + \ell}{\ell}$ of them. For $\widehat{\mathfrak{sl}}_2$ at level $2$ they are $2\Lambda_0$, $\Lambda_0 + \Lambda_1$ and $2\Lambda_1$. For $\widehat{\mathfrak{sl}}_3$ at level $2$ there are $6$, from $2\Lambda_0$ to $\Lambda_1 + \Lambda_2$; @fig:afla-levels shows the levels $1, 2, 3$. Here $h^\vee = \ell + 1$.

For $C_2$ with $\alpha_1$ short, $\theta^\vee = \alpha_1^\vee + \alpha_2^\vee$ (@ex:afla-g2), so the comarks of $C_2^{(1)}$ are $(1, 1, 1)$ and $h^\vee = 3$. By part 2 of @prop:afla-form, $a_i^\vee = \tfrac12 a_i(\alpha_i \mid \alpha_i)$; with the marks $(1, 2, 1)$ and the squared lengths $1, 2$ this gives $a_1^\vee = 1$, $a_2^\vee = 1$ again. For $G_2$ with $\alpha_1$ short, $\theta^\vee = \alpha_1^\vee + 2\alpha_2^\vee$, so the comarks are $(1, 1, 2)$ and $h^\vee = 4$; the second check is $a_1^\vee = \tfrac12 \cdot 3 \cdot \tfrac23 = 1$ and $a_2^\vee = \tfrac12 \cdot 2 \cdot 2 = 2$. Both agree with the table of @sec:gcmx-marks. At level $1$ the algebra $G_2^{(1)}$ has the two weights $\Lambda_0, \Lambda_1$; at level $2$ it has $2\Lambda_0$, $\Lambda_0 + \Lambda_1$, $2\Lambda_1$ and $\Lambda_2$. The test `TestCountLevel` counts these sets.
:::

::: figure fig:afla-levels {fig=a20-afla-levels width=0.9}
The elements $m_0\Lambda_0 + m_1\Lambda_1 + m_2\Lambda_2$ of $P_+$ of level $k = 1, 2, 3$ for $\widehat{\mathfrak{sl}}_3$, modulo $\mathbb{C}\delta$. Each point sits at the barycentre $(m_0P_0 + m_1P_1 + m_2P_2)/k$ of a triangle, so the corners are $k\Lambda_0, k\Lambda_1, k\Lambda_2$. The counts are $3, 6, 10$.
:::

::: check chk:afla-weights

1. List the elements of $P_+$ of level $3$ for $G_2^{(1)}$, modulo $\mathbb{C}\delta$.
2. Write $\rho$ of $C_2^{(1)}$ as $\dot\rho + c\Lambda_0$, and give its level.
:::
