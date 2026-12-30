---
title: A trace without a trace
---

In A9 the Killing form is a trace. In a Kac-Moody algebra of infinite dimension that trace has no value. Invariance still fixes a form, one degree at a time.

A bilinear form $(\cdot \mid \cdot)$ on a Lie algebra $\mathfrak{g}$ is [[invariant-bilinear-form|invariant]] when $([x, y] \mid z) = (x \mid [y, z])$ for all $x, y, z$ (@def:kill-invariant). Take $\mathfrak{sl}_2$ with its basis $e, f, h = [e, f]$, so that $[h, e] = 2e$ and $[h, f] = -2f$. Suppose that $(\cdot \mid \cdot)$ is symmetric and invariant, and that $(e \mid f) = 1$. Then
$$ (h \mid h) = ([e, f] \mid h) = (e \mid [f, h]) = 2(e \mid f) = 2, \qquad 2(e \mid e) = ([h, e] \mid e) = (h \mid [e, e]) = 0 . $$
Also $(h \mid e) = ([e, f] \mid e) = (e \mid [f, e]) = -(e \mid h)$, so $(h \mid e) = 0$. In the same way $(f \mid f) = (h \mid f) = 0$. So the form is $(x \mid y) = \operatorname{tr}(xy)$, and the one value $(e \mid f) = 1$ fixed it. The Killing form is $4\operatorname{tr}(xy)$ (@prop:kill-sl-n).

Now let $\mathfrak{g}(A)$ be a Kac-Moody algebra of infinite dimension, as for $A = (2, -2; -2, 2)$. Each $\mathfrak{g}_\alpha$ has finite dimension, so there are infinitely many roots. The roots $\alpha_i$ are independent, so there is $h \in \mathfrak{h}$ with $\langle \alpha_i, h \rangle = 1$ for all $i$. Then $\operatorname{ad} h \operatorname{ad} h$ acts on $\mathfrak{g}_\alpha$ as the number $\operatorname{ht}(\alpha)^2$. Its trace would be the sum of $\operatorname{mult}(\alpha)\operatorname{ht}(\alpha)^2$ over all roots, a sum of infinitely many positive integers. So the Killing form does not exist.

The computation in $\mathfrak{sl}_2$ shows another way: fix the form on $\mathfrak{h}$, and let invariance give the rest. For $\mathfrak{g}(A)$ this works exactly when $A$ is symmetrizable (@sec:ivbf-roots). The form pairs $\mathfrak{g}_\alpha$ with $\mathfrak{g}_{-\alpha}$, as @fig:ivbf-opening shows.

::: check chk:ivbf-opening
Show that $(f \mid f) = 0$ and $(h \mid f) = 0$ for the form on $\mathfrak{sl}_2$ above, and compute the Killing form $\kappa(h, h)$.
:::
