---
title: Cubics
---

An irreducible cubic has a group that acts transitively on its three roots (@prop:ftgt-transitive). The order of a transitive group of degree 3 is divisible by 3, since the orbit of a root has 3 elements. The subgroups of $S_3$ with order divisible by 3 are $A_3$ and $S_3$. So @thm:cgal-discriminant-square decides between them.

::: theorem thm:cgal-cubic (The group of a cubic) {lean="none: the proof is long and is left to a later pass"}
Let $K$ have characteristic 0, and let $f \in K[x]$ be an irreducible cubic with roots $\alpha_1, \alpha_2, \alpha_3$ and discriminant $\Delta$. Then $L = K(\alpha_1, \sqrt\Delta)$ is the splitting field of $f$, and
$$ \operatorname{Gal}(f) = \begin{cases} A_3, & \text{if } \Delta \text{ is a square in } K, \text{ and then } [L : K] = 3, \\ S_3, & \text{otherwise, and then } [L : K] = 6 . \end{cases} $$
:::

::: proof
The group $G$ is $A_3$ or $S_3$, by the remarks above, and @thm:cgal-discriminant-square, part 2, tells which. By @thm:ftgt-fundamental, $[L : K] = \lvert G\rvert$.

For the generators, write $f = a(x - \alpha_1)(x - \alpha_2)(x - \alpha_3)$ and $\delta = (\alpha_1 - \alpha_2)(\alpha_1 - \alpha_3)(\alpha_2 - \alpha_3)$. Then $f'(\alpha_1) = a(\alpha_1 - \alpha_2)(\alpha_1 - \alpha_3)$, so
$$ \alpha_2 - \alpha_3 = \frac{a\delta}{f'(\alpha_1)}, \qquad \alpha_2 + \alpha_3 = -\frac{b}{a} - \alpha_1 , $$
where $b$ is the coefficient of $x^2$. Both lie in $K(\alpha_1, \delta)$, so $\alpha_2$ and $\alpha_3$ do too, and $L = K(\alpha_1, \delta)$. Finally $K(\alpha_1, \delta) = K(\alpha_1, \sqrt\Delta)$, since $\sqrt\Delta = \pm a^2\delta$.
:::

So for a cubic the test is short: check that $f$ has no root in $K$, compute $\Delta$, and ask whether it is a square.

::: example ex:cgal-cubic-groups (Two cubics from Chapter 2)
In Chapter 2, @sec:splf-splitting compared $x^3 - 2$ with $x^3 - 3x + 1$ and promised that the discriminant tells them apart. Both are irreducible over $\mathbb{Q}$: they have no root among $\pm 1, \pm 2$.

1. $x^3 - 3x + 1$ has $\Delta = 81 = 9^2$, so its group is $A_3$ and $L = \mathbb{Q}(\alpha_1)$ has degree 3. The roots are $2\cos(2\pi k/9)$ for $k = 1, 2, 4$, since $(2\cos t)^3 - 3(2\cos t) = 2\cos 3t$ and $2\cos(2\pi k/3) = -1$. The map $\alpha \mapsto \alpha^2 - 2$ sends $2\cos t$ to $2\cos 2t$, so it sends each root to another root, and it generates the group. The field $L$ is the real subfield $\mathbb{Q}(\zeta_9 + \zeta_9^{-1})$ of the ninth cyclotomic field (@thm:cycl-galois-group).
2. $x^3 - 2$ has $\Delta = -108 = (6\sqrt{-3})^2$. This is not a square in $\mathbb{Q}$, so its group is $S_3$, as @prop:splf-cbrt2-s3 found by hand. The fixed field of $A_3$ is $\mathbb{Q}(\sqrt{-3}) = \mathbb{Q}(\omega)$, with $\omega = e^{2\pi i/3}$, the field that @prop:ftgt-s3 attached to $\langle\rho\rangle$.
:::

The number of real roots does not decide the group: $x^3 - 3x + 1$ has three real roots, and $x^3 - 2$ has one. Both groups, with their subfield lattices, are in @fig:cgal-cubic-lattices. In each case $\sqrt\Delta$ marks the fixed field of $G \cap A_3$.

::: figure fig:cgal-cubic-lattices {fig=a5-cgal-cubic-lattices width=0.95}
The subgroups of $G$ and the fields of $L$ for two cubics. Left: $x^3 - 3x + 1$, with $\sqrt\Delta = 9 \in \mathbb{Q}$, so $G = A_3$ and there is no field strictly between $\mathbb{Q}$ and $L$. Right: $x^3 - 2$, with $\sqrt\Delta = 6\sqrt{-3}$, so $G = S_3$ and $A_3$ matches $\mathbb{Q}(\sqrt{-3})$, in accent. The three cubic fields of the right lattice are left out.
:::

A positive discriminant gives three real roots but need not be a square. The cubic $x^3 - 4x + 2$ is irreducible by Eisenstein at 2, and $\Delta = 256 - 108 = 148 = 2^2 \cdot 37$. So it has three real roots and group $S_3$.

::: pitfall pit:cgal-cubic-reducible (The cubic must be irreducible)
The test needs $f$ irreducible. The cubic $x^3 - x = x(x - 1)(x + 1)$ has $\Delta = -4(-1)^3 = 4 = 2^2$, a square, but its group is trivial, not $A_3$. The cubic $x(x^2 - 2)$ has $\Delta = 32$, not a square, and its group has order 2, not 6. For a reducible cubic the group is the group of its quadratic factor.
:::

The more examples there are, the more the cyclic cubics stand out. Of the six cubics of @ex:cgal-cubic-discriminants, three have a square discriminant: $x^3 - 3x + 1$, $x^3 - 7x + 7$ and $x^3 + x^2 - 2x - 1$. Each of them has three real roots, as it must: a cyclic cubic field contains one root, so it contains all three, and a real root makes it a real field.

::: check chk:cgal-cubics
1. Find the group of $x^3 - 3x - 1$ over $\mathbb{Q}$.
2. Find the group of $x^3 - 2$ over $\mathbb{Q}(\sqrt{-3})$.
3. Is there an irreducible cubic over $\mathbb{Q}$ with $\Delta < 0$ and group $A_3$?
:::
