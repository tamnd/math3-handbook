---
title: Roots, the form and the level
---

The realization reads off all roots of $X^{(1)}$ with their multiplicities. The loop form becomes the normalized form of Chapter 3, and $K$ becomes the canonical central element.

Keep the notation of @sec:afla-realization. By @thm:afla-realization we identify $\mathfrak{g}(\hat A)$ with $\hat{\mathfrak{g}}$ and keep $\mathfrak{h}$ fixed. The roots of $\hat{\mathfrak{g}}$ are then the roots of $\hat A$.

::: proposition prop:afla-roots (The roots of $X^{(1)}$) {lean="none: planned for Math3/A20/Ch05Loop.lean, which is not written yet"}
Let $\hat\Delta$ be the set of roots of $\hat{\mathfrak{g}}$. Then:

1. $\hat\Delta = \{\alpha + n\delta : \alpha \in \dot\Delta,\ n \in \mathbb{Z}\} \cup \{n\delta : n \in \mathbb{Z},\ n \ne 0\}$, and $0 \notin \hat\Delta$;
2. $\hat{\mathfrak{g}}_{\alpha + n\delta} = t^n\dot{\mathfrak{g}}_\alpha$ has dimension $1$, and $\hat{\mathfrak{g}}_{n\delta} = t^n\dot{\mathfrak{h}}$ has dimension $\ell$, for $n \ne 0$;
3. $\alpha + n\delta$ is positive if and only if $n > 0$, or $n = 0$ and $\alpha \in \dot\Delta_+$; and $n\delta$ is positive if and only if $n > 0$.
:::

::: proof
The weight spaces were found in the proof of @thm:afla-realization. The weight $0$ has the space $\mathfrak{h}$, and a root is a nonzero weight, so $0$ is not a root. A weight $\alpha + n\delta$ with $\alpha \in \dot\Delta$ has the space $t^n\dot{\mathfrak{g}}_\alpha$, a line by @thm:rtsp-dim-one. A weight $n\delta$ with $n \ne 0$ has the space $t^n\dot{\mathfrak{h}}$, of dimension $\ell$. The value at $d$ gives $n$, so these weights are distinct; and $\alpha + n\delta \ne m\delta$, since $\alpha \ne 0$ on $\dot{\mathfrak{h}}$. This gives parts 1 and 2.

For part 3, write $\delta = \alpha_0 + \theta$. Then $\alpha + n\delta = n\alpha_0 + (\alpha + n\theta)$, and the coefficient of $\alpha_0$ is $n$. If $n \ge 1$, then $\alpha + n\theta = (\theta - (-\alpha)) + (n - 1)\theta$. Here $\theta - (-\alpha)$ is a sum of simple roots with coefficients $\ge 0$ (@prop:dynk-highest), so all coefficients are $\ge 0$ and the root is positive. If $n = 0$, the root is $\alpha$. If $n \le -1$, the root is the negative of a positive root. Finally $n\delta = \sum_i n a_i \alpha_i$ with all $a_i > 0$.
:::

Chapter 4 found the real roots of $X^{(1)}$ by the Weyl group (@prop:rirt-affine-real). Here the multiplicities come too: each $\alpha + n\delta$ has multiplicity $1$, and each imaginary root $n\delta$ has multiplicity $\ell$. For $\mathfrak{sl}_2$ this gives $\operatorname{mult} n\delta = 1$ for all $n \ne 0$, which the program of Chapter 2 found for $n \le 4$. @fig:afla-roots shows the roots of $A_2^{(1)}$ in three layers.

::: figure fig:afla-roots {fig=a20-afla-roots width=0.9}
The roots of $A_2^{(1)}$ with $n = -1, 0, 1$: each hexagon holds the roots $\alpha + n\delta$ with $\alpha \in \dot\Delta$, and the vertical line is the direction of $\delta$. The rings at $\pm\delta$ carry the multiplicity $2 = \ell$. The cross at $0$ is not a root. Accented: $\alpha_1, \alpha_2$ in the middle layer and $\alpha_0 = \delta - \theta$ in the top layer.
:::

## The normalized form in loop terms

Extend the form of $\dot{\mathfrak{g}}$ to a form on $\hat{\mathfrak{g}}$ by
$$ \begin{aligned} (t^m x \mid t^n y) &= \delta_{m, -n}(x \mid y), & (t^m x \mid K) &= (t^m x \mid d) = 0, \\ (K \mid d) &= 1, & (K \mid K) &= (d \mid d) = 0 . \end{aligned} $$ {#eq:afla-loop-form}
It is symmetric. By @eq:afla-finite-form, $\nu^{-1}(\alpha) = \tfrac12(\alpha \mid \alpha)\,h_\alpha$ for $\alpha \in \dot\Delta$.

::: proposition prop:afla-form (The loop form is the normalized form) {lean="none: planned for Math3/A20/Ch05Loop.lean, which is not written yet"}
1. The form @eq:afla-loop-form is invariant and nondegenerate.
2. $K = \sum_{i=0}^{\ell} a_i^\vee \alpha_i^\vee$, so $K$ is the canonical central element of @def:ivbf-normalized, and $\theta^\vee = \sum_{i \ge 1} a_i^\vee \alpha_i^\vee$.
3. $(\alpha_i \mid \alpha_i) = 2a_i^\vee / a_i$ for $i \ge 1$, and the form @eq:afla-loop-form is the normalized invariant form of $\mathfrak{g}(\hat A)$.
:::

::: proof
*Part 1.* We check $([a, b] \mid c) = (a \mid [b, c])$ on basis elements; both sides are $0$ when $a$, $b$ or $c$ is $K$, since $[\hat{\mathfrak{g}}, \hat{\mathfrak{g}}]$ has no component on $d$. For three loop elements, the left side is $\delta_{m+n+p, 0}([x, y] \mid z)$, since $K$ pairs to $0$ with $t^p z$. The right side is $\delta_{m+n+p, 0}(x \mid [y, z])$ plus $(t^m x \mid cK) = 0$. These agree, as the form of $\dot{\mathfrak{g}}$ is invariant. If $a = d$, then $([d, t^m x] \mid t^n y) = m\,\delta_{m, -n}(x \mid y)$ and $(d \mid [t^m x, t^n y]) = m\,\delta_{m, -n}(x \mid y)(d \mid K)$, which agree. If $c = d$, then $([t^m x, t^n y] \mid d) = m\,\delta_{m, -n}(x \mid y)$ and $(t^m x \mid [t^n y, d]) = -n\,\delta_{m, -n}(x \mid y)$; these agree since $m = -n$ when $\delta_{m, -n} \ne 0$. The case $b = d$ follows from the other two by symmetry. The form pairs $t^n\dot{\mathfrak{g}}$ with $t^{-n}\dot{\mathfrak{g}}$ by a nondegenerate form, and $K$ with $d$, so it is nondegenerate.

*Part 2.* By @prop:gcmx-highest-root, $\theta = \sum_{i \ge 1} a_i \alpha_i$. Then $\theta^\vee = \nu^{-1}(\theta) = \sum_i a_i \nu^{-1}(\alpha_i)$, so
$$ K = \alpha_0^\vee + \theta^\vee = \alpha_0^\vee + \sum_{i \ge 1} b_i \alpha_i^\vee, \qquad b_i = \tfrac12 a_i (\alpha_i \mid \alpha_i) . $$
The element $K$ is central and not $0$. By @prop:kmal-centre the centre is the line $\mathbb{C}\sum_i a_i^\vee \alpha_i^\vee$, as @sec:ivbf-affine shows. So $(1, b_1, \dots, b_\ell)$ is a multiple of $(a_0^\vee, \dots, a_\ell^\vee)$. For an untwisted matrix $a_0^\vee = 1$ (@sec:ivbf-affine), so $b_i = a_i^\vee$.

*Part 3.* Part 2 gives $(\alpha_i \mid \alpha_i) = 2a_i^\vee / a_i$. We check @eq:ivbf-cartan with $\varepsilon_i = a_i / a_i^\vee$ and $\mathfrak{h}'' = \mathbb{C}d$. For $i \ge 1$ and $h \in \dot{\mathfrak{h}}$, $(\alpha_i^\vee \mid h) = 2\alpha_i(h)/(\alpha_i \mid \alpha_i) = \varepsilon_i \langle \alpha_i, h \rangle$; both sides vanish for $h = K$ and $h = d$. For $i = 0$, $\varepsilon_0 = 1$. For $h \in \dot{\mathfrak{h}}$, $(K - \theta^\vee \mid h) = -\theta(h) = \langle \alpha_0, h \rangle$. Also $(\alpha_0^\vee \mid K) = 0 = \langle \alpha_0, K \rangle$ and $(\alpha_0^\vee \mid d) = 1 = \langle \alpha_0, d \rangle$. Finally $(d \mid d) = 0$. So the restriction to $\mathfrak{h}$ is the normalized form, and @thm:ivbf-form shows that the invariant form with this restriction is unique.
:::

So the scale of the cocycle matters. If we replace the form of $\dot{\mathfrak{g}}$ by $r(\cdot \mid \cdot)$ with $r \ne 0$, the central element of the new bracket is $K/r$, where $K = \sum_i a_i^\vee \alpha_i^\vee$ (@exr:afla-scale). For $\mathfrak{sl}_2$ the comarks are $(1, 1)$, and indeed $\alpha_0^\vee + \alpha_1^\vee = (K - h) + h = K$.

The form gives the squared lengths of the roots: $(\alpha + n\delta \mid \alpha + n\delta) = (\alpha \mid \alpha) > 0$, and $(n\delta \mid n\delta) = 0$. This agrees with @cor:rirt-imaginary-length: the roots $\alpha + n\delta$ are the real roots, and the roots $n\delta$ are the imaginary roots.

## The level

The centre of $\hat{\mathfrak{g}}$ is $\mathbb{C}K$ (@prop:kmal-centre). When $K$ acts on a module by a scalar, the weights of the module show this scalar.

::: definition def:afla-level (Level) {lean="none: planned for Math3/A20/Ch05Loop.lean, which is not written yet"}
The **level** of $\lambda \in \mathfrak{h}^*$ is the number $\langle \lambda, K \rangle = \sum_i a_i^\vee \langle \lambda, \alpha_i^\vee \rangle$.
:::

Each root has level $0$, and $\delta$ has level $0$. The weight $\Lambda_0$ of @sec:ivbf-affine has level $a_0^\vee = 1$. If $K$ acts on a module $V$ by the scalar $k$, then $Kv = \langle \mu, K \rangle v$ for $v \in V_\mu$, so each weight of $V$ has level $k$. In @sec:afla-opening, $[h_m, h_{-m}] = 2mK$; on a module where $K$ acts by $k \ne 0$, the operators $x = h_m$ and $y = h_{-m}/(2mk)$ satisfy $[x, y] = 1$, the relation of @ex:afla-heisenberg with $z$ acting by $1$.

::: check chk:afla-roots

1. In $A_2^{(1)}$, write $-\alpha_1 + 2\delta$ in the basis $\Pi$. Is it a positive root?
2. In $A_1^{(1)}$, compute $(\alpha_0 + \alpha_1 \mid \alpha_0 + \alpha_1)$ for the normalized form. Is $\alpha_0 + \alpha_1$ a root, and of which multiplicity?
:::
