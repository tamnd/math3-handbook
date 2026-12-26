---
title: Action variables
---

The angles live on one torus. We now look for good coordinates across the tori. The values $f_1, \dots, f_n$ are possible, but they are arbitrary: $F_1^3$ would do as well as $F_1$. Areas give a better choice.

## The form on a torus

::: proposition prop:larn-lagrangian (The symplectic form vanishes on the tori) {lean="none: math3-lean proves this for a phase space that is an open set of a vector space, not yet for every symplectic manifold"}
Let $\mathcal{T}$ be a regular component of $M_f$. Then $\omega_x(u, w) = 0$ for all $x \in \mathcal{T}$ and $u, w \in T_x\mathcal{T}$. A vector $u \in T_xN$ with $\omega_x(u, w) = 0$ for all $w \in T_x\mathcal{T}$ is itself in $T_x\mathcal{T}$. At a regular point, a smooth function $G$ with $\{G, F_i\} = 0$ for all $i$ has a differential $dG$ that is a linear combination of $dF_1, \dots, dF_n$.
:::

You prove this in @exr:larn-lagrangian. So there cannot be $n + 1$ independent functions in involution. A submanifold of dimension $n$ on which $\omega$ vanishes is a Lagrangian submanifold in the language of symplectic geometry.

Now suppose that $\omega = -d\lambda$ on $N$. On $T^*Q$ this holds with $\lambda = \sum_ip_i\,dq^i$ (@def:dfm-tautological-form). Then the restriction $\lambda|_{\mathcal{T}}$ is a closed $1$-form, and its integrals over closed curves depend only on how often the curves go around the torus.

::: definition def:larn-action (Actions) {lean="none: math3-lean has this definition for a phase space that is an open set of a vector space, not yet for every symplectic manifold"}
Let $\mathcal{T}$ be a compact regular component with angles $\varphi$ as in @thm:larn-liouville-arnold. Let $\gamma_j$ be a closed curve on which $\varphi_j$ goes from $0$ to $2\pi$ and the other angles are constant. The actions of $\mathcal{T}$ are the numbers
$$ I_j = \frac1{2\pi}\oint_{\gamma_j}\lambda = \frac1{2\pi}\oint_{\gamma_j}\sum_ip_i\,dq^i , \qquad j = 1, \dots, n . $$ {#eq:larn-action-integral}
:::

@fig:larn-cycles shows the curves $\gamma_1$ and $\gamma_2$ for $n = 2$. For $n = 1$ the torus is a closed curve in the plane or on a cylinder. If it bounds a region of the plane, then $2\pi\lvert I\rvert$ is the area of this region by Stokes' theorem (@thm:stk-stokes).

::: figure fig:larn-cycles {fig=c8-larn-cycles width=0.95}
The two basic curves on a torus and their actions. (a) The curves $\gamma_1$ and $\gamma_2$ on the torus. (b) Two oscillators with $\nu_1 = 1$ and $\nu_2 = 2$: the curves $\gamma_i$ in the planes of $(q^i, p_i)$. The shaded areas are $2\pi I_1$ and $2\pi I_2$ with $I_1 = 0.5$ and $I_2 = 0.25$.
:::

::: proposition prop:larn-action-well-defined (The actions are well defined) {lean="none: math3-lean proves this for a phase space that is an open set of a vector space, not yet for every symplectic manifold"}
1. The number $I_j$ does not depend on the constant values of the other angles in $\gamma_j$. More generally, a closed curve on $\mathcal{T}$ on which each $\varphi_j$ grows by $2\pi m_j$, with $m_j \in \mathbb{Z}$, has $\oint\lambda = 2\pi\sum_jm_jI_j$.
2. If the angles are changed to $\varphi' = A\varphi + c$ with $A \in \mathrm{GL}_n(\mathbb{Z})$, then the actions change to $I' = (A^{-1})^{\mathsf T}I$.
:::

::: proof
Let $\Psi \colon T^n \to \mathcal{T}$ be the diffeomorphism of the angles, and let $\Psi^*\lambda = \sum_jb_j(\varphi)\,d\varphi_j$. The functions $b_j$ have the period $2\pi$ in each variable. By @prop:larn-lagrangian this form is closed, so $\partial b_j/\partial\varphi_i = \partial b_i/\partial\varphi_j$.

*Part 1.* The action $I_j = \frac1{2\pi}\int_0^{2\pi}b_j\,d\varphi_j$ depends on the $\varphi_i$ with $i \ne j$ at first sight. But
$$ \frac{\partial I_j}{\partial\varphi_i} = \frac1{2\pi}\int_0^{2\pi}\frac{\partial b_j}{\partial\varphi_i}\,d\varphi_j = \frac1{2\pi}\int_0^{2\pi}\frac{\partial b_i}{\partial\varphi_j}\,d\varphi_j = 0 , $$
because $b_i$ is periodic. This is Stokes' theorem on the cylinder between two such curves. So the $I_j$ are constants. On $\mathbb{R}^n$ the closed form $\Psi^*\lambda - \sum_jI_j\,d\varphi_j$ is $dw$ for a function $w$, by @thm:drc-poincare-lemma. The difference $w(\varphi + 2\pi e_j) - w(\varphi)$ is the integral of $b_j - I_j$ over one period, which is $0$. So $w$ is a function on the torus, and
$$ \lambda|_{\mathcal{T}} = \sum_{j = 1}^nI_j\,d\varphi_j + dw . $$ {#eq:larn-form-on-torus}
The integral of $dw$ over a closed curve is $0$, and the claim follows.

*Part 2.* On the curve $\gamma'_j$ the angles $\varphi'$ grow by $2\pi e_j$. So $\varphi = A^{-1}(\varphi' - c)$ grows by $2\pi A^{-1}e_j$. By part 1, $I'_j = \sum_i(A^{-1})_{ij}I_i$.
:::

## The neighboring tori

The actions become useful when the torus moves. For this we need that the tori near $\mathcal{T}$ fit together smoothly.

::: lemma lem:larn-neighbor-tori (Tori come in families) {lean="none: Mathlib has no smooth families of invariant tori over the values of the integrals"}
Let $\mathcal{T}$ be a compact regular component of $M_{f^0}$. There are an open ball $B$ about $f^0$, an open set $W \supseteq \mathcal{T}$ in $N$, and smooth maps $v_1, \dots, v_n \colon B \to \mathbb{R}^n$ and $\sigma \colon B \to W$ with these properties. For each $f \in B$ the vectors $v_1(f), \dots, v_n(f)$ are a basis of $\mathbb{R}^n$, and
$$ \Psi(\varphi, f) = g^{\tau}(\sigma(f)) , \quad \tau = \sum_j\frac{\varphi_j}{2\pi}v_j(f) , \qquad F(\Psi(\varphi, f)) = f , $$ {#eq:larn-family}
defines a diffeomorphism $\Psi \colon T^n \times B \to W$. So each $W \cap M_f$ with $f \in B$ is a regular component of $M_f$ and a torus.
:::

::: proof
*A set with complete flows.* By @lem:larn-regular-component, $\mathcal{T}$ is open in $M_{f^0}$. It is compact, so it has an open neighborhood $V$ with compact closure $\bar V$ such that $\bar V \cap M_{f^0} = \mathcal{T}$. The set $V$ can be so small that all its points are regular. The continuous function $\lvert F - f^0\rvert$ has no zero on the compact set $\partial V = \bar V \setminus V$. So it is at least some $\delta > 0$ there. Let $B$ be the open ball of radius $\delta$ about $f^0$, and let $W_0 = V \cap F^{-1}(B)$. For $f \in B$ the set $M_f \cap V = M_f \cap \bar V$ is compact. An integral curve of $X_{F_i}$ that starts in $M_f \cap V$ keeps the value $f$. So it cannot reach $\partial V$, and it stays in a compact set. By @prop:vff-escape it exists for all times. So the fields $X_{F_i}$ are complete on the manifold $W_0$. They commute, and as in @prop:larn-action they give an action $g^\tau$ of $\mathbb{R}^n$ on $W_0$ that keeps $F$.

*A section.* $F$ is a submersion at $x_0 \in \mathcal{T}$. By @thm:sie-submersion-sections, for a smaller ball $B$ there is a smooth $\sigma \colon B \to W_0$ with $F(\sigma(f)) = f$ and $\sigma(f^0) = x_0$. Let
$$ G \colon \mathbb{R}^n \times B \to W_0 , \qquad G(\tau, f) = g^\tau(\sigma(f)) . $$
Then $dG(\partial_{\tau_i}) = X_{F_i}$. These $n$ vectors are independent and in the kernel of $dF$, while $dF(dG(\partial_{f_i})) = e_i$. So $dG$ is invertible, and $G$ is a local diffeomorphism. Let $W$ be its open image. The orbit $W \cap M_f$ of $\sigma(f)$ is open in $M_f \cap V$, by the proof of @lem:larn-open-orbit. Its complement in $M_f \cap V$ is a union of orbits, so it is open too. Hence $W \cap M_f$ is compact and connected, and it is a component of $M_f$. By @thm:larn-tori it is a torus, and $\Gamma(f) = \{\tau \mid G(\tau, f) = \sigma(f)\}$ is a lattice.

*A smooth basis.* Let $v_1, \dots, v_n$ be a basis of $\Gamma(f^0)$. Near $(v_j, f^0)$ the map $G$ has a smooth inverse. The value of this inverse at $\sigma(f)$ has the form $(v_j(f), f)$, and $v_j(f)$ is smooth with $v_j(f^0) = v_j$ and $v_j(f) \in \Gamma(f)$. For a smaller $B$ the vectors $v_j(f)$ are independent.

They generate $\Gamma(f)$ if $B$ is small enough. Otherwise there are $f^k \to f^0$ and $\tau^k \in \Gamma(f^k)$ that are not integer combinations of the $v_j(f^k)$. Subtract integer combinations until $\tau^k = \sum_jc_j^kv_j(f^k)$ with $\lvert c_j^k\rvert \le \frac12$. Still $\tau^k \ne 0$. A subsequence converges to $\tau = \sum_jc_jv_j$ with $\lvert c_j\rvert \le \frac12$. By continuity $\tau \in \Gamma(f^0)$, so the $c_j$ are integers, and $\tau = 0$. But $G$ is injective near $(0, f^0)$, and $G(\tau^k, f^k) = \sigma(f^k) = G(0, f^k)$ with $\tau^k \to 0$. So $\tau^k = 0$ for large $k$, a contradiction.

*The map.* $\Psi$ is well defined and, as in the proof of @thm:larn-tori, a local diffeomorphism. It is surjective. It is injective, since $f = F(\Psi(\varphi, f))$ and since $v_j(f)$ is a basis of $\Gamma(f)$.
:::

The curves $\gamma_j(f)$, on which only $\varphi_j$ varies, now move smoothly with $f$. So the actions are smooth functions $I_j(f)$ on $B$.

::: lemma lem:larn-actions-independent (The actions are coordinates) {lean="none: the proof needs a smooth family of invariant tori, which Mathlib does not have"}
In the situation of @lem:larn-neighbor-tori let $\omega = -d\lambda$ on $W$. Then
$$ \frac{\partial I_j}{\partial f_i}(f) = \frac1{2\pi}v_j^i(f) , $$ {#eq:larn-action-derivative}
where $v_j^i$ is the $i$-th component of $v_j$. In particular $\det(\partial I_j/\partial f_i) \ne 0$, and the flow of the Hamiltonian field of $I_j \circ F$ on $W$ is $\varphi_j \mapsto \varphi_j + s$. It has the period $2\pi$.
:::

::: proof
Write $\Psi^*\lambda = \sum_jb_j\,d\varphi_j + \sum_ic_i\,df_i$. By @eq:larn-family, $\Psi$ carries $\partial_{\varphi_j}$ to $\frac1{2\pi}\sum_iv_j^iX_{F_i}$. We have $\omega(X_{F_l}, w) = dF_l(w)$ for each vector $w$, and $dF_l(d\Psi(\partial_{f_i}))$ is $1$ for $l = i$ and $0$ otherwise. So
$$ \frac1{2\pi}v_j^i = (\Psi^*\omega)(\partial_{\varphi_j}, \partial_{f_i}) = -d(\Psi^*\lambda)(\partial_{\varphi_j}, \partial_{f_i}) = \frac{\partial b_j}{\partial f_i} - \frac{\partial c_i}{\partial\varphi_j} . $$ {#eq:larn-action-computation}
Take the mean over $\varphi_j$ from $0$ to $2\pi$. The last term gives $0$, as $c_i$ is periodic, and the mean of $b_j$ is $I_j$. This proves @eq:larn-action-derivative. The vectors $v_j$ are independent, so the determinant is not $0$. Finally, the Hamiltonian field of $I_j \circ F$ is $\sum_i\frac{\partial I_j}{\partial f_i}X_{F_i} = \frac1{2\pi}\sum_iv_j^iX_{F_i}$, which is $\partial_{\varphi_j}$.
:::

Among all functions of the integrals, the actions for all choices of the angles are, up to constants, exactly those whose flows have the least period $2\pi$ on each orbit. This explains the factor $\frac1{2\pi}$ in the definition.

::: pitfall pit:larn-primitive (The primitive matters)
If $\lambda$ is replaced by $\lambda + \beta$ with a closed form $\beta$, then $I_j$ changes by $\frac1{2\pi}\oint_{\gamma_j}\beta$. This is a constant on $B$, since the curves $\gamma_j(f)$ are homotopic (@thm:drc-homotopy-invariance). It can be different from $0$: for the cylinder $T^*S^1$ and $\beta = d\varphi$ it is $1$. So actions are fixed up to constants and $\mathrm{GL}_n(\mathbb{Z})$. On a general $N$, where $\omega$ is only closed, the next section finds a primitive near $\mathcal{T}$.
:::

::: check chk:larn-actions
1. Find the action of the level $M = \text{const}$ for $H = M^2/(2mr_0^2)$ on $T^*S^1$, with $\lambda = M\,d\theta$.
2. The torus $F_i = f_i$ of two oscillators has $\nu_1 = \nu_2 = 1$. What is $\oint\lambda$ over an orbit of $H = F_1 + F_2$?
3. What happens to the actions if the orientation of $\gamma_1$ is reversed?
:::
