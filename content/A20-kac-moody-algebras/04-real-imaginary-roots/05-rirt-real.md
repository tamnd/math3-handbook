---
title: Real roots
---

A real root is a simple root moved by $W$, so it keeps every property of a simple root that $W$ respects. For a symmetrizable matrix this gives a test for real roots by squared length.

::: proposition prop:rirt-real (Real roots) {lean="none: planned for Math3/A20/Ch04Weyl.lean, which is not written yet"}
Let $\alpha = w(\alpha_i)$ be a real root, with $w \in W$.

1. $\operatorname{mult}\alpha = 1$.
2. For a number $c$, $c\alpha$ is a root only for $c = \pm 1$.
3. The coroot $\alpha^\vee = w(\alpha_i^\vee)$ depends only on $\alpha$, $\langle \alpha, \alpha^\vee \rangle = 2$, and $r_\alpha = wr_iw^{-1}$ is $\lambda \mapsto \lambda - \langle \lambda, \alpha^\vee \rangle \alpha$.
4. There are $E \in \mathfrak{g}_\alpha$ and $F \in \mathfrak{g}_{-\alpha}$ such that $E, F, \alpha^\vee$ satisfy the relations of the standard basis of $\mathfrak{sl}_2$.
5. Let $A$ be symmetrizable, with a standard invariant form (@def:ivbf-standard). Then the form on $\mathfrak{h}^*$ is invariant under $W$, $\nu(wh) = w\nu(h)$, $(\alpha \mid \alpha) = (\alpha_i \mid \alpha_i) > 0$, and $\alpha^\vee = 2\nu^{-1}(\alpha)/(\alpha \mid \alpha)$.
:::

::: proof
Parts 1 and 2 follow from @thm:rirt-weyl-roots: $w^{-1}$ keeps multiplicities and maps $c\alpha$ to $c\alpha_i$, and $\operatorname{mult}\alpha_i = 1$, while $c\alpha_i$ is a root only for $c = \pm 1$ (@def:kmal-kac-moody). Part 3 is Section 4.3. For part 4 let $\sigma$ be the automorphism of @thm:rirt-weyl-roots for $w$, and put $E = \sigma(e_i)$, $F = \sigma(f_i)$. Then $[E, F] = \sigma(\alpha_i^\vee) = w(\alpha_i^\vee) = \alpha^\vee$, and the other two relations follow from those of $e_i, f_i, \alpha_i^\vee$.

For part 5, @eq:ivbf-coroot gives $r_i(\lambda) = \lambda - 2(\lambda \mid \alpha_i)(\alpha_i \mid \alpha_i)^{-1}\alpha_i$, and $(\alpha_i \mid \alpha_i) = 2/\varepsilon_i > 0$ by @eq:ivbf-roots. So $r_i$ is an orthogonal reflection, and the form is $W$-invariant. Next, $(\nu(h) \mid \lambda) = \langle \lambda, h \rangle$, so
$$ r_i\nu(h) = \nu(h) - \frac{2\langle \alpha_i, h \rangle}{(\alpha_i \mid \alpha_i)}\alpha_i = \nu(h) - \langle \alpha_i, h \rangle \nu(\alpha_i^\vee) = \nu(r_ih) . $$
Hence $\nu(wh) = w\nu(h)$ for all $w$. Apply $w$ to $\alpha_i^\vee = 2\nu^{-1}(\alpha_i)/(\alpha_i \mid \alpha_i)$ to get the last formula.
:::

So for a symmetrizable matrix every real root has a positive squared length, and there are at most $n$ values. The next lemma turns this into a test.

::: lemma lem:rirt-real-test (A test for the real roots) {lean="none: planned for Math3/A20/Ch04Weyl.lean, which is not written yet"}
Let $A$ be symmetrizable with a standard invariant form, and let $S \subseteq Q$ satisfy these conditions:

1. $\Pi \subseteq S$, and $r_iS \subseteq S$ for each $i$;
2. $S \subseteq Q_+ \cup (-Q_+)$;
3. $(\gamma \mid \gamma) > 0$ for each $\gamma \in S$;
4. the only multiples of $\alpha_i$ in $S$ are $\pm\alpha_i$.

Then $S = \Delta^{\mathrm{re}}$.
:::

::: proof
Condition 1 gives $W\Pi \subseteq S$. Conversely let $\gamma \in S$; we use induction on $|\operatorname{ht}\gamma|$. By conditions 2 and 3, $\gamma \neq 0$; let $\gamma \in Q_+$, since the case $\gamma \in -Q_+$ is the same with the signs reversed. Since $0 < (\gamma \mid \gamma) = \sum_i \gamma_i(\gamma \mid \alpha_i)$, some $i$ has $\gamma_i > 0$ and $(\gamma \mid \alpha_i) > 0$, so $\langle \gamma, \alpha_i^\vee \rangle > 0$. If $\gamma$ is a multiple of $\alpha_i$, then $\gamma = \alpha_i$ by condition 4. Otherwise $\gamma$ has a coefficient $\gamma_j > 0$ with $j \neq i$. The element $r_i\gamma = \gamma - \langle \gamma, \alpha_i^\vee \rangle \alpha_i$ of $S$ keeps $\gamma_j$, so it lies in $Q_+$ by condition 2, and it has a smaller height. By induction $r_i\gamma \in W\Pi$, so $\gamma \in W\Pi$.
:::

::: example ex:rirt-real-a11 (The real roots of $A_1^{(1)}$)
Let $S$ be the set of $\pm\alpha_1 + n\delta$ with $n \in \mathbb{Z}$, that is, the points $(x, y)$ of $Q$ with $y - x = \pm 1$. The form $2(x - y)^2$ of @ex:ivbf-cartan-affine has the value $2$ on $S$. By @eq:rirt-a11-reflections, $r_0$ and $r_1$ change the sign of $y - x$, so they map $S$ to itself. A point with $y - x = \pm 1$ has both coordinates $\ge 0$ or both $\le 0$. The only multiples of $\alpha_0 = (1, 0)$ in $S$ are $\pm\alpha_0$, and the same holds for $\alpha_1$. So $\Delta^{\mathrm{re}} = S$, as Section 4.1 claimed. Section 4.6 shows that the other roots are the $n\delta$ with $n \neq 0$.
:::

::: check chk:rirt-real
For $A_2^{(2)}$ with the normalized form, $(\alpha_0 \mid \alpha_0) = 1$ and $(\alpha_1 \mid \alpha_1) = 4$. Find the coroot of the real root $r_1(\alpha_0) = \alpha_0 + \alpha_1$ as a combination of $\alpha_0^\vee$ and $\alpha_1^\vee$.
:::
