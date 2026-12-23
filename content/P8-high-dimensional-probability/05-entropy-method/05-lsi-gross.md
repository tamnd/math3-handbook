---
title: Logarithmic Sobolev inequalities
---

By @thm:lsi-tensorization an inequality for a single sign gives one on the cube, and the central limit theorem then carries it to Gauss space. As in @sec:lsi-poincare, $\varepsilon^{(i)}$ is $\varepsilon$ with the $i$-th sign flipped, so the constants are not the ones for an independent copy.

::: lemma lem:lsi-two-points (One random sign) {lean="none: planned; not in Mathlib"}
Let $\varepsilon_1$ be a random sign and $f : \{-1, 1\} \to \mathbb{R}$. Then
$$ \operatorname{Ent}\big( f(\varepsilon_1)^2 \big) \le \tfrac12 \big( f(1) - f(-1) \big)^2 . $$ {#eq:lsi-two-points}
:::

This is a statement about two real numbers (@exr:lsi-two-points). @fig:lsi-two-points shows both sides. They agree to second order when the two values are close.

::: figure fig:lsi-two-points {fig=p8-lsi-two-points width=0.75 panels=1}
The two sides of @eq:lsi-two-points for $f(x) = 1 + sx$: the entropy (solid) and the bound $2s^2$ (dashed). At $s = 1$ one of the values of $f$ is $0$, and the two sides are $2 \log 2 = 1.386$ and $2$ (dots).
:::

::: theorem thm:lsi-cube (Logarithmic Sobolev inequality on the cube) {lean="none: rests on lem:lsi-two-points"}
For each $f : \{-1, 1\}^n \to \mathbb{R}$
$$ \operatorname{Ent}\big( f(\varepsilon)^2 \big) \le \frac12 \sum_{i=1}^n \mathbb{E} \big( f(\varepsilon) - f(\varepsilon^{(i)}) \big)^2 . $$ {#eq:lsi-cube}
:::

::: proof
Fix all signs except $\varepsilon_i$. The lemma says that $\operatorname{Ent}^{(i)}(f(\varepsilon)^2) \le \frac12 (f(\varepsilon) - f(\varepsilon^{(i)}))^2$. The right side is the same for both values of $\varepsilon_i$. Take means, sum over $i$ and use @thm:lsi-tensorization.
:::

::: theorem thm:lsi-gauss (Logarithmic Sobolev inequality in Gauss space) {lean="none: not in Mathlib"}
Let $f : \mathbb{R}^n \to \mathbb{R}$ be continuously differentiable, and let $f(g)$ and $\lvert \nabla f(g) \rvert$ be square integrable. Then
$$ \operatorname{Ent}\big( f(g)^2 \big) \le 2 \, \mathbb{E} \lvert \nabla f(g) \rvert^2 . $$ {#eq:lsi-gauss}
:::

This is the **logarithmic Sobolev inequality** of Gross. It says more about the size of $f(g)$ than a bound for its variance: if the right side is finite, then $f(g)^2 \log f(g)^2$ is integrable. @fig:lsi-clt shows the step from the cube to Gauss space.

::: figure fig:lsi-clt {fig=p8-lsi-clt width=1.0 panels=2}
The function $f(x) = 1 + \sin x$ of a normalized sum $S_m$ of $m$ signs. Left: the graph of $f$ and its values at the $17$ values of $S_{16}$ (dots). A flip of one sign moves $S_{16}$ to a neighbor, at the distance $\frac12$. Right: the entropy of $f(S_m)^2$ (solid) and the bound of @eq:lsi-cube (dashed) for $m \le 40$. The thin lines are the limits $0.718$ and $1.135$, the two sides of @eq:lsi-gauss for this $f$.
:::

::: proof
First let $f$ have continuous derivatives of all orders and be $0$ outside a ball. Take the sums $S_m$ of $nm$ signs from the proof of @thm:lsi-poincare. The estimate that gave @eq:lsi-clt-step now gives
$$ \operatorname{Ent}\big( f(S_m)^2 \big) \le 2 \, \mathbb{E} \lvert \nabla f(S_m) \rvert^2 + \frac{n C'}{2\sqrt m} , $$
because the constant is $\frac12$ in place of $\frac14$. The function $y^2 \log y^2$ is continuous, with the value $0$ at $y = 0$. So $f^2 \log f^2$, $f^2$ and $\lvert \nabla f \rvert^2$ are bounded and continuous, and $m \to \infty$ gives @eq:lsi-gauss.

Now let $f$ be as in the theorem, and let $f_R$ be the functions from Step 2 of that proof. The uniform approximation there gives @eq:lsi-gauss for $f_R$. For $R \to \infty$ we have $\mathbb{E} f_R(g)^2 \to \mathbb{E} f(g)^2$ and $\mathbb{E} \lvert \nabla f_R(g) \rvert^2 \to \mathbb{E} \lvert \nabla f(g) \rvert^2$. The functions $f_R^2 \log f_R^2$ converge to $f^2 \log f^2$ at each point, and all of them are at least $-\frac1e$. By Fatou's lemma
$$ \mathbb{E}\big[ f(g)^2 \log f(g)^2 \big] \le \liminf_{R \to \infty} \mathbb{E}\big[ f_R(g)^2 \log f_R(g)^2 \big] , $$
and so $\operatorname{Ent}(f(g)^2) \le \liminf \operatorname{Ent}(f_R(g)^2) \le 2 \, \mathbb{E} \lvert \nabla f(g) \rvert^2$.
:::

::: example ex:lsi-exponential (Functions with equality)
Let $n = 1$ and $f(x) = e^{ax}$ with $a \in \mathbb{R}$. From $\mathbb{E} e^{sg} = e^{s^2/2}$ and its derivative $\mathbb{E}[g e^{sg}] = s e^{s^2/2}$ we get, with $s = 2a$,
$$ \operatorname{Ent}(e^{2ag}) = 2a \cdot 2a e^{2a^2} - e^{2a^2} \cdot 2a^2 = 2a^2 e^{2a^2} , \qquad 2 \, \mathbb{E} f'(g)^2 = 2a^2 e^{2a^2} . $$
So exponential functions give equality, and the constant $2$ is the best one. For the variance the equality was at linear functions.
:::

The logarithmic Sobolev inequality is stronger than the Poincaré inequality. If a law satisfies @eq:lsi-gauss with a constant $2v$ in place of $2$, then it satisfies @eq:lsi-poincare with the constant $v$ (@exr:lsi-poincare-from-log). The other direction is false: the exponential law on the line has a Poincaré inequality [@bakrygentilledoux2014, Chapter 4], but no logarithmic Sobolev inequality (@exr:lsi-exponential-law). On the cube, @thm:lsi-cube also gives bounds for the $L^q$ norms of averages (@exr:lsi-hypercontractive).

::: check chk:lsi-gross
1. Let $A \subseteq \{-1, 1\}^n$ have $k > 0$ points. Apply @thm:lsi-cube to $\mathbf{1}_A$. What do you get for the number of the edges of the cube with exactly one end in $A$?
2. Where does the proof of @thm:lsi-gauss use that $f$ is $0$ outside a ball?
:::
