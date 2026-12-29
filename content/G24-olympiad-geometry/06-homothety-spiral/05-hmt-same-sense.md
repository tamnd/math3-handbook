---
title: Two triangles similar with the same sense
---

We keep the complex numbers of @sec:hmt-spiral. Let $ABC$ and $A'B'C'$ be triangles. We call them *similar with the same sense* when
$$ \frac{c' - a'}{b' - a'} = \frac{c - a}{b - a} . $$ {#eq:hmt-same-sense}
Both sides have the same modulus, so $\lvert A'C' \rvert / \lvert A'B' \rvert = \lvert AC \rvert / \lvert AB \rvert$. They have the same arguments, so the turn from $A'B'$ to $A'C'$ is the turn from $AB$ to $AC$, as an angle modulo $360^\circ$. By @thm:smr-sas the triangles are similar, and the turn at $A$ has the same sense in both.

The equation @eq:hmt-same-sense holds exactly when one map $f(z) = wz + v$ with $w \ne 0$ takes $A$, $B$, $C$ to $A'$, $B'$, $C'$. Indeed, put $w = (b' - a')/(b - a)$ and $v = a' - wa$. Then $f(A) = A'$ and $f(B) = B'$, and $f(C) = a' + w(c - a)$. This is $c'$ exactly when @eq:hmt-same-sense holds. For $w \ne 1$ the map $f$ is a spiral similarity, and for $w = 1$ it is a translation.

::: theorem thm:hmt-same-sense (Points that divide in one ratio) {lean="none: G24 writes no Lean; the proof is a computation with complex numbers"}
Let $ABC$ and $A'B'C'$ be triangles that are similar with the same sense, and let $f(z) = wz + v$ take $A$, $B$, $C$ to $A'$, $B'$, $C'$. For a real number $t$, put $A_t = (1 - t)A + tA'$, and define $B_t$ and $C_t$ in the same way.

(a) If $t(w - 1) \ne -1$, then $A_tB_tC_t$ is a triangle similar to $ABC$ with the same sense.

(b) If $t(w - 1) = -1$, then $w$ is real, $w \ne 1$ and $t = 1/(1 - w)$. So $f$ is the homothety with the factor $w$ and the centre $O$ with $o = v/(1 - w)$, and $A_t = B_t = C_t = O$.
:::

::: proof
For each point $Z$, $(1 - t)z + t(wz + v) = \lambda z + tv$ with $\lambda = 1 + t(w - 1)$. So the map $g(z) = \lambda z + tv$ takes $A$, $B$, $C$ to $A_t$, $B_t$, $C_t$. If $\lambda \ne 0$, then $(c_t - a_t)/(b_t - a_t) = (c - a)/(b - a)$, and this number is not real because $A$, $B$, $C$ are not collinear. So $A_t$, $B_t$, $C_t$ are not collinear (@eq:hmt-arg), and they form a triangle similar to $ABC$ with the same sense. Now $\lambda = 0$ exactly when $t(w - 1) = -1$. Since $t$ is real, this needs a real $w \ne 1$ and $t = 1/(1 - w)$. Then $g$ is the constant map with the value $tv = v/(1 - w) = o$.
:::

For $t = \tfrac12$ we get the midpoints of $AA'$, $BB'$, $CC'$. They form a triangle similar to $ABC$ with the same sense, except when $w = -1$. Then $f$ is the half turn about $O$, and all three midpoints are $O$. In general $A_t$ divides $AA'$ in the ratio $t : (1 - t)$, so the theorem covers each ratio.

::: check chk:hmt-same-sense
1. Let $A = 0$, $B = 1$, $C = i$, and let $f(z) = 2iz + 4$. Find $A'$, $B'$, $C'$ and the midpoints of $AA'$, $BB'$, $CC'$. Check @eq:hmt-same-sense for the triangle of the midpoints.
2. Let $f(z) = 3z + 2$. For which $t$ do the points $A_t$, $B_t$, $C_t$ coincide, and where?
3. Why does part (a) of the theorem hold for every $t$ when $f$ is a translation?
:::
