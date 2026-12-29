---
title: The theorem of Friedgut, Kalai and Naor
---

A Boolean function $f : \{-1, 1\}^n \to \{-1, 1\}$ with all its weight at level $1$ is a dictator or an anti-dictator. To see this, let $W^1[f] = 1$. By Parseval's identity (@thm:wcub-parseval) $f = \ell$, with $\ell = \sum_i a_i x_i$ and $a_i = \hat{f}(\{i\})$. Then $\sum_i a_i^2 = 1$, and $\mathbb{E}[\ell^4] = 1$ since $\ell^4 = f^4 = 1$. So @eq:hypc-linear gives $1 = 3 - 2 \sum_i a_i^4$, that is, $\sum_i a_i^4 = 1 = \sum_i a_i^2$. Each $a_i^2 \le 1$, so $a_i^4 \le a_i^2$, with equality only for $a_i^2 \in \{0, 1\}$. Hence one $a_i$ is $\pm 1$ and all the others are $0$.

What if the weight at level $1$ is only close to $1$? Take $f(x) = \operatorname{sgn}(9 x_1 + x_2 + \dots + x_{21})$. The sum of the $20$ small terms is even, so the argument of $\operatorname{sgn}$ is never $0$, and $f$ copies $x_1$ unless this sum has absolute value at least $10$. Exact sums of binomial coefficients give $\hat{f}(\{1\}) \approx 0.958611$ and $\hat{f}(\{j\}) \approx 0.0221786$ for $j \ge 2$. So $W^1[f] \approx 0.928772$, the weight off level $1$ is $\varepsilon \approx 0.071228$, and $\Pr[f(x) \ne x_1] = (1 - \hat{f}(\{1\}))/2 \approx 0.0207$, which is about $0.29 \, \varepsilon$.

::: theorem thm:hypc-fkn (The theorem of Friedgut, Kalai and Naor) {lean="none: planned for Math3/D9/Ch06Hyper.lean, which is not written yet"}
Let $n \ge 1$, let $f : \{-1, 1\}^n \to \{-1, 1\}$, and let $\varepsilon \ge 0$ with $W^1[f] \ge 1 - \varepsilon$. Then there are an index $i$ and a sign $s \in \{-1, 1\}$ with
$$ \Pr\big[ f(x) \ne s \, x_i \big] \le 14 \, \varepsilon . $$
:::

This is the **theorem of Friedgut, Kalai and Naor**. The plan of the proof has four steps.

1. If $\varepsilon \ge \frac{1}{28}$, the bound $14 \varepsilon \ge \frac{1}{2}$ holds for one of $x_1$ and $-x_1$.
2. The variance of $\ell^2$ controls the largest coefficient $\max_i \lvert a_i \rvert$.
3. Since $f^2 = 1$, the function $\ell^2 - 1$ factors as $(\ell - f)(\ell + f)$, and its first factor is small in $L^2$.
4. The lemma of Bonami for degree $2$ turns this small $L^{4/3}$ norm into a small variance.

::: proof
*Step 1.* For each $i$, $\Pr[f(x) \ne x_i] + \Pr[f(x) \ne -x_i] = 1$, so one of the two is at most $\frac{1}{2}$. If $\varepsilon \ge \frac{1}{28}$, then $\frac{1}{2} \le 14 \varepsilon$. So from now on $\varepsilon < \frac{1}{28}$. Let $a_i = \hat{f}(\{i\})$, $\ell = \sum_i a_i x_i$, $W = W^1[f] = \mathbb{E}[\ell^2]$ and $\eta = 1 - W$, so $0 \le \eta \le \varepsilon$. By Parseval's identity, $\mathbb{E}[(f - \ell)^2]$ is the weight of $f$ off level $1$, which is $\eta$.

*Step 2.* Expand $\ell^2 = W + 2 \sum_{i < j} a_i a_j x_i x_j$. The characters $x_i x_j$ are orthonormal, so
$$ \operatorname{Var}[\ell^2] = 4 \sum_{i < j} a_i^2 a_j^2 = 2 \Big( W^2 - \sum_i a_i^4 \Big) . $$
Let $M = \max_i \lvert a_i \rvert$. Then $\sum_i a_i^4 \le M^2 \sum_i a_i^2 = M^2 W$, so
$$ M^2 \ge W - \frac{\operatorname{Var}[\ell^2]}{2 W} . $$ {#eq:hypc-fkn-max}

*Step 3.* Let $g = \ell^2 - 1$. The mean of $\ell^2$ is $W$, and $\mathbb{E}[(\ell^2 - c)^2]$ is least at $c = W$, so $\operatorname{Var}[\ell^2] \le \mathbb{E}[g^2]$. Since $f(x)^2 = 1$ for every $x$, $g = (\ell - f)(\ell + f)$. Apply Hölder's inequality (@thm:lsp-holder) to $\lvert \ell - f \rvert^{4/3}$ and $\lvert \ell + f \rvert^{4/3}$ with the exponents $\frac{3}{2}$ and $3$:
$$ \lVert g \rVert_{4/3} \le \lVert \ell - f \rVert_2 \, \lVert \ell + f \rVert_4 \le \sqrt{\eta} \, \big( \lVert \ell \rVert_4 + \lVert f \rVert_4 \big) \le \sqrt{\eta} \, \big( 3^{1/4} + 1 \big) . $$
The middle step is Minkowski's inequality (@thm:lsp-minkowski). The last step uses $\lVert f \rVert_4 = 1$ and $\mathbb{E}[\ell^4] \le 3 W^2 \le 3$, from @eq:hypc-linear.

*Step 4.* The function $g$ has degree at most $2$, so @lem:hypc-bonami gives $\lVert g \rVert_4 \le 81^{1/4} \lVert g \rVert_2 = 3 \lVert g \rVert_2$. Hölder's inequality with the exponents $\frac{4}{3}$ and $4$ gives $\lVert g \rVert_2^2 = \mathbb{E}[\lvert g \rvert \cdot \lvert g \rvert] \le \lVert g \rVert_{4/3} \lVert g \rVert_4 \le 3 \lVert g \rVert_{4/3} \lVert g \rVert_2$. So $\lVert g \rVert_2 \le 3 \lVert g \rVert_{4/3}$, also if $g = 0$, and with Step 3,
$$ \operatorname{Var}[\ell^2] \le \lVert g \rVert_2^2 \le 9 \big( 1 + 3^{1/4} \big)^2 \eta = C \eta , \qquad C = 9 \big( 1 + 3^{1/4} \big)^2 \approx 48.2778 . $$
Now choose $i$ with $\lvert a_i \rvert = M$ and $s$ with $s \, a_i = M$. Since $f(x) \, s x_i$ is $1$ where the two agree and $-1$ elsewhere, $\Pr[f(x) \ne s x_i] = (1 - \mathbb{E}[f(x) \, s x_i])/2 = (1 - M)/2$. As $0 \le M \le 1$, $1 - M \le 1 - M^2$. With @eq:hypc-fkn-max and $W = 1 - \eta \ge \frac{27}{28}$,
$$ \Pr[f(x) \ne s x_i] \le \frac{1 - M^2}{2} \le \frac{\eta}{2} \Big( 1 + \frac{C}{2 (1 - \eta)} \Big) \le \frac{\varepsilon}{2} \Big( 1 + \frac{28 C}{54} \Big) \le 13.02 \, \varepsilon . $$
:::

Steps 1, 3 and 4 use the values $\pm 1$ of $f$, and Step 3 uses them in an essential way, through $f^2 = 1$. Without these values the theorem fails: $(x_1 + x_2)/\sqrt{2}$ has all its weight at level $1$ and is far from every $\pm x_i$ (@exr:hypc-real-fkn).

::: remark rem:hypc-fkn-constant (How good is the constant 14)
The proof gives $13.02 \, \varepsilon$ for $\varepsilon < \frac{1}{28}$, and $(1 + C/2) \, \varepsilon/2 \approx 12.57 \, \varepsilon$ as $\varepsilon \to 0$. The proof in the book of O'Donnell [@odonnell2014, Section 9.1] uses a bound of the kind of @cor:hypc-anticoncentration for degree $2$ and aims only at $O(\varepsilon)$; it gives $1601 \, \varepsilon$. The best known bound is $\frac{1}{4} \varepsilon + O(\varepsilon^2 \log(2/\varepsilon))$ [@odonnell2014, Theorem 5.33], [@jendrejoleszkiewiczwojtaszczyk2015]. The proof of Theorem 5.33 in the book starts from a bound $O(\varepsilon)$, such as the one above. The factor $\frac{1}{4}$ cannot be made smaller, by the functions of [@odonnell2014, Exercise 5.36]. So $14$ is far from the truth, but the proof uses only the lemma of Bonami and the inequalities of Hölder and Minkowski.
:::

@fig:hypc-fkn shows the thresholds $\operatorname{sgn}(t x_1 + x_2 + \dots + x_{101})$ for odd $t$. As $t$ grows, the distance to $x_1$ comes close to $\varepsilon/4$, the best constant. The theorem allows $14 \varepsilon$, about $56$ times more.

::: figure fig:hypc-fkn {fig=d9-hypc-fkn width=0.85}
The distance $\Pr[f(x) \ne x_1]$ against the weight $\varepsilon = 1 - W^1[f]$ off level $1$, for $f = \operatorname{sgn}(t x_1 + x_2 + \dots + x_{101})$ with $t = 1, 3, \dots, 45$ (dots), on logarithmic scales. The dashed line is the bound $14 \varepsilon$ of @thm:hypc-fkn, up to the height $\frac{1}{2}$, and the solid line is $\varepsilon/4$. For $t \ge 21$ the dots lie within $15\%$ of the solid line.
:::

## Arrow's theorem with few circles

@prop:nstb-robust says that a voting rule with few circles has almost all its weight at level $1$. With @thm:hypc-fkn this gives a form of the theorem of Arrow that allows a few circles.

::: corollary cor:hypc-robust-arrow (Few circles force a dictator) {lean="none: planned for Math3/D9/Ch06Hyper.lean, which is not written yet"}
Let $f : \{-1, 1\}^n \to \{-1, 1\}$ decide each of the three pairs of an election with three candidates, and let $\varepsilon \ge 0$. If under impartial culture the result is rational with probability at least $1 - \varepsilon$, then there are $i$ and $s \in \{-1, 1\}$ with $\Pr[f(x) \ne s x_i] \le 63 \, \varepsilon$.
:::

::: proof
By part 2 of @prop:nstb-robust, $W^1[f] \ge 1 - \frac{9}{2} \varepsilon$. Apply @thm:hypc-fkn with $\frac{9}{2} \varepsilon$ in place of $\varepsilon$: $14 \cdot \frac{9}{2} = 63$.
:::

For $\varepsilon = 0$ the corollary gives $f = x_i$ or $f = -x_i$. Step 2 of the proof of @thm:nstb-arrow reaches the same end.

::: check chk:hypc-fkn

1. For $f = \operatorname{sgn}(9 x_1 + x_2 + \dots + x_{21})$, why is $\Pr[f(x) \ne x_1]$ equal to $\frac{1}{2} \Pr[\lvert x_2 + \dots + x_{21} \rvert \ge 10]$?
2. What does @thm:hypc-fkn say for $\varepsilon = \frac{1}{10}$?
3. In Step 4, why may the proof use the lemma of Bonami for $g$ but not for $f$?
:::
