---
title: A function with two critical points
---

$M_{h,j}$ with $h + j = 1$ is a homotopy sphere of dimension $7$. So @thm:hcob-poincare says that it is homeomorphic to $S^7$. That proof needs the full strength of the last chapter. Milnor's proof is shorter and shows more: he wrote down a function.

## The function

On $S^7 \subset \mathbb{H}^2$ a good Morse function is the real part of one coordinate, $(a, b) \mapsto \operatorname{Re}(b)$. In the coordinates of @ex:exot-hopf it is $\operatorname{Re}(v)/\sqrt{1 + |u|^2}$. We use the same formula on all $M_{h,j}$ with $h + j = 1$:
$$ f(u, v) = \frac{\operatorname{Re}(v)}{\sqrt{1 + |u|^2}} . $$ {#eq:exot-function}
This formula lives in the first chart. The question is whether $f$ extends to the fibre over $u' = 0$, and what it does there. In the coordinates $(u', v')$ the answer is hard to see, since $\operatorname{Re}(v)$ depends on $u'$, $v'$ and the powers of $u'$. The right step is to replace $u'$ by
$$ u'' = u'(v')^{-1} . $$ {#eq:exot-second-coordinate}
The map $(u', v') \mapsto (u'', v')$ is a diffeomorphism of $\mathbb{H} \times S^3$, and its inverse is $(u'', v') \mapsto (u''v', v')$. So $(u'', v')$ are coordinates on the second half.

::: theorem thm:exot-topological-sphere (Milnor's bundles are topological spheres) {lean="none: Mathlib has no theorem of Reeb and no bundles over the 4-sphere"}
Let $h + j = \pm 1$. Then $M_{h,j}$ has a Morse function with exactly two critical points, and $M_{h,j}$ is homeomorphic to $S^7$.
:::

::: proof
By @exr:exot-mirror-bundle the manifolds $M_{h,j}$ and $M_{-h,-j}$ are diffeomorphic. So let $h + j = 1$.

*The second chart.* Let $u \neq 0$. By @eq:exot-gluing $v' = u^hvu^{1-h}/|u|$, so $(v')^{-1} = |u|\, u^{h-1}v^{-1}u^{-h}$. With $u' = u/|u|^2$ we get
$$ u'' = \frac{u}{|u|^2} \cdot |u| \, u^{h-1}v^{-1}u^{-h} = \frac{u^h v^{-1} u^{-h}}{|u|} . $$ {#eq:exot-overlap}
Here $h + j = 1$ was necessary: the power on the left is $h$ and the power on the right is $-h$, so this is a conjugation. The real part does not change under a conjugation, and $\operatorname{Re}(v^{-1}) = \operatorname{Re}(\bar{v}) = \operatorname{Re}(v)$. So
$$ \operatorname{Re}(u'') = \frac{\operatorname{Re}(v)}{|u|} , \qquad |u''| = \frac{1}{|u|} , \qquad \frac{\operatorname{Re}(u'')}{\sqrt{1 + |u''|^2}} = \frac{\operatorname{Re}(v)}{\sqrt{|u|^2 + 1}} = f . $$ {#eq:exot-function-second}
The left side of the last equation is smooth for all $(u'', v')$. So $f$ is a smooth function on $M_{h,j}$.

*No critical points in the second chart.* Fix $v'$ and the imaginary part of $u''$, and let the real part $t$ of $u''$ run. With $c^2 = 1 + |\operatorname{Im} u''|^2$ we have
$$ \frac{\partial}{\partial t} \, \frac{t}{\sqrt{c^2 + t^2}} = \frac{c^2}{(c^2 + t^2)^{3/2}} > 0 . $$ {#eq:exot-no-critical}
So $df \neq 0$ at each point of this chart.

*The critical points in the first chart.* Fix $u$. Then $f$ is a positive multiple of $\operatorname{Re}(v)$ on $S^3$. Its only critical points are $v = 1$ and $v = -1$. For fixed $v = \pm 1$ the function $\pm (1 + |u|^2)^{-1/2}$ has only the critical point $u = 0$. So $df = 0$ exactly at $(0, 1)$ and $(0, -1)$.

*They are nondegenerate.* Near $(0, 1)$ let $v = \sqrt{1 - |w|^2} + w$ with a small imaginary quaternion $w$. Then $(u, w) \in \mathbb{R}^4 \times \mathbb{R}^3$ are coordinates, and
$$ f = \sqrt{\frac{1 - |w|^2}{1 + |u|^2}} = 1 - \tfrac12 |w|^2 - \tfrac12 |u|^2 + \text{terms of order at least } 4 . $$ {#eq:exot-hessian}
So $(0, 1)$ is nondegenerate of index $7$. In the same way $f = -1 + \frac12|w|^2 + \frac12|u|^2 + \dots$ near $(0, -1)$, and the index is $0$.

Now @thm:mrse-reeb says that $M_{h,j}$ is homeomorphic to $S^7$.
:::

@fig:exot-levels shows the two formulas for $f$. In the first chart the levels close around the two critical points. In the second chart $f$ has no critical points, and it is $0$ on the whole fibre $u'' = 0$.

::: figure fig:exot-levels {fig=g9-exot-levels width=1.0}
The levels $0, \pm 0.2, \pm 0.4, \pm 0.6, \pm 0.8$ of $f$ in both charts. (a) In the first chart $f$ depends only on $|u|$ and $\operatorname{Re}(v)$. The two critical points lie at $u = 0$ and $v = \pm 1$. (b) In the second chart $f$ depends only on the real part and the norm of the imaginary part of $u''$, and it grows to the right everywhere.
:::

## What the function does not see

Look again at @eq:exot-function. The numbers $h$ and $j$ do not occur in it, and they do not occur in @eq:exot-function-second. They are hidden in the gluing of the two charts. So for all odd $k$ the function $f$ has the same levels, the same critical points and the same Hessian forms.

::: example ex:exot-two-discs (Where the difference is)
Cut $M_{h,j}$ along the level $f = 0$. By @thm:mrse-regular-interval and the lemma of Morse both pieces $f \leq 0$ and $f \geq 0$ are diffeomorphic to $D^7$. The level itself is a 6-sphere. So $M_{h,j}$ consists of two standard discs and a gluing diffeomorphism $\varphi_{h}$ of $S^6$. For $h = 0$ and $h = 1$ we get $S^7$. For other values of $h$ the map $\varphi_h$ contains all of the information. If $M_{h,j}$ is exotic, then $\varphi_h$ does not extend to a diffeomorphism of $D^7$. In @prop:exot-twisted we prove this and the converse.
:::

So all $M_{h,j}$ with $h + j = 1$ are homeomorphic to each other. What is missing is a number that sees $k$.

::: check chk:exot-reeb
1. Let $h + j = 1$ and $u = 2$, $v = \mathbf{i}$. Compute $u'$, $v'$, $u''$ and both formulas for $f$.
2. Why can we not use the formula @eq:exot-function for $h + j = 2$? What goes wrong in the second chart?
3. Which level of $f$ contains the whole set $\operatorname{Re}(v) = 0$ of the first chart?
:::
