---
title: The mean ergodic theorem
---

Von Neumann's theorem (@thm:bkh-von-neumann) needs one fact on the averages: a step in time changes them by little. A Følner sequence has this property by definition.

::: theorem thm:flr-mean-ergodic (Mean ergodic theorem for amenable groups)
Let $\Gamma$ act on the probability space $(X, \mathcal{B}, \mu)$ and keep $\mu$. Let $(F_n)$ be a Følner sequence of $\Gamma$.

1. If $f \in L^2(\mu)$, then $\lVert A_{F_n}f - \mathbb{E}[f \mid \mathcal{I}_\Gamma] \rVert_2 \to 0$.
2. If $f \in L^1(\mu)$, then $\lVert A_{F_n}f - \mathbb{E}[f \mid \mathcal{I}_\Gamma] \rVert_1 \to 0$.
:::

::: proof
*Part 1.* The maps $V_hf = f \circ T_h$ are linear bijections of $L^2$ that keep the scalar product. Let $M$ be the span of the functions $V_hu - u$ with $u \in L^2$ and $h \in \Gamma$. We have $\langle f, V_hu - u \rangle = \langle V_h^{-1}f - f, u \rangle$. So $f$ is orthogonal to $M$ exactly if $f \circ T_{h^{-1}} = f$ for all $h$. By @lem:flr-invariant these $f$ form $L^2(\mathcal{I}_\Gamma)$, up to null sets. By @thm:hilb-decomposition and @prop:hilb-perp-perp each $f \in L^2$ is $f = f_1 + f_2$ with $f_1 \in L^2(\mathcal{I}_\Gamma)$ and $f_2 \in \overline{M}$. By @thm:cexp-l2-projection $f_1 = \mathbb{E}[f \mid \mathcal{I}_\Gamma]$.

We have $A_{F_n}f_1 = f_1$ almost everywhere. For the other part, @eq:flr-average gives $\lVert A_{F_n}(V_hu - u) \rVert_2 \le \lVert u \rVert_2 \cdot \lvert hF_n \triangle F_n \rvert / \lvert F_n \rvert \to 0$. So $A_{F_n}v \to 0$ for each $v \in M$. Since $\lVert A_{F_n}v \rVert_2 \le \lVert v \rVert_2$, this extends to the closure of $M$, and $A_{F_n}f_2 \to 0$.

*Part 2.* Let $\varepsilon > 0$, and choose $g \in L^2$ with $\lVert f - g \rVert_1 < \varepsilon$. Neither $A_{F_n}$ nor the conditional expectation increases the norm of $L^1$ (@prop:cexp-contraction). So $\lVert A_{F_n}f - \mathbb{E}[f \mid \mathcal{I}_\Gamma] \rVert_1 \le 2\varepsilon + \lVert A_{F_n}g - \mathbb{E}[g \mid \mathcal{I}_\Gamma] \rVert_1$. The last norm is at most the one of $L^2$, which tends to $0$.
:::

The limit does not depend on the Følner sequence. For $\mathbb{Z}$ the theorem holds for the intervals $[c_n, c_n + l_n)$ with any starts $c_n$, as long as $l_n \to \infty$. For two commuting maps it gives the limit of the averages @eq:flr-square-average.

::: example ex:flr-coloring (A coloring of the plane)
Color each point of $\mathbb{Z}^2$ black or white by a fair coin, and let $f(x) = 1$ if the point $0$ is black, and $f(x) = 0$ if not. The shift is ergodic (@prop:flr-bernoulli). So the share of black points in the square $[0, n)^2$ tends to $\frac12$ in $L^2$. Its standard deviation is $\frac{1}{2n}$, since the points are independent. In one computed coloring the shares for $n = 8$, $64$ and $1024$ are $0.4531$, $0.5078$ and $0.4998$ (@fig:flr-average).
:::

::: figure fig:flr-average {fig=n16-flr-average width=0.95 panels=2}
Left: a random coloring of $[0, 32)^2$, with the squares of the sides $4$, $8$ and $16$. Right: the share of black points in $[0, n)^2$ for $n = 4, 8, \dots, 1024$ in the same coloring. The gray band is $\frac12 \pm \frac1n$, that is, two standard deviations.
:::

The theorem does not say that the averages of one coloring converge.

::: check chk:flr-mean-ergodic
1. Let $\Gamma$ be finite and $F_n = \Gamma$. What does the theorem say?
2. Where would the proof fail for the averages of $f \circ T_g^{-1}$ over $F_n$? For which groups does it make no difference?
:::
