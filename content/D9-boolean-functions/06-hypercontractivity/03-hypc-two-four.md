---
title: From 2 to 4
---

The lemma of Bonami compares two norms of the same function. The noise operator gives a form that holds for every real function, of any degree. Take one bit first. Let $f = a + b x$ on $\{-1, 1\}$. Then $T_\rho f = a + \rho b x$ by @prop:nstb-noise-operator, and the odd powers of $x$ have mean $0$, so
$$ \mathbb{E}[(T_\rho f)^4] = a^4 + 6 \rho^2 a^2 b^2 + \rho^4 b^4 , \qquad \lVert f \rVert_2^4 = (a^2 + b^2)^2 = a^4 + 2 a^2 b^2 + b^4 . $$
For $\rho^2 = \frac{1}{3}$ the difference is $\lVert f \rVert_2^4 - \lVert T_\rho f \rVert_4^4 = \frac{8}{9} b^4 \ge 0$. For $\rho^2 > \frac{1}{3}$ and $a \ne 0$, the term $6 \rho^2 a^2 b^2$ exceeds $2 a^2 b^2$ by more than $b^4$ when $b$ is small, and the inequality fails. So $\rho = 1/\sqrt{3}$ is the largest correlation for which $\lVert T_\rho f \rVert_4 \le \lVert f \rVert_2$ holds on one bit.

::: theorem thm:hypc-two-four (The (2, 4) and (4/3, 2) inequalities) {lean="none: planned for Math3/D9/Ch06Hyper.lean, which is not written yet"}
Let $f : \{-1, 1\}^n \to \mathbb{R}$, and let $0 \le \rho \le 1/\sqrt{3}$. Then

1. $\lVert T_\rho f \rVert_4 \le \lVert f \rVert_2$;
2. $\lVert T_\rho f \rVert_2 \le \lVert f \rVert_{4/3}$.
:::

::: proof
1. We use induction on $n$. For $n = 0$, $T_\rho f = f$ is a constant, and the two norms are equal. Let $n \ge 1$, and split $f = g + x_n h$ as in the proof of @lem:hypc-bonami, with $g$ and $h$ functions of $x' = (x_1, \dots, x_{n-1})$. The operator $T_\rho$ multiplies $\hat{f}(S)$ by $\rho^{|S|}$, and the sets in $h$ lose the element $n$. So $T_\rho f = u + \rho x_n v$, with $u = T_\rho g$ and $v = T_\rho h$ on $n - 1$ coordinates. As in that proof, the terms with odd powers of $x_n$ have mean $0$:
$$ \mathbb{E}[(T_\rho f)^4] = \mathbb{E}[u^4] + 6 \rho^2 \, \mathbb{E}[u^2 v^2] + \rho^4 \, \mathbb{E}[v^4] \le \lVert u \rVert_4^4 + 6 \rho^2 \lVert u \rVert_4^2 \lVert v \rVert_4^2 + \rho^4 \lVert v \rVert_4^4 , $$
by the inequality of Cauchy and Schwarz. By the claim for $n - 1$ coordinates, $\lVert u \rVert_4^2 \le G$ and $\lVert v \rVert_4^2 \le H$, with $G = \mathbb{E}[g^2]$ and $H = \mathbb{E}[h^2]$. With $6 \rho^2 \le 2$ and $\rho^4 \le \frac{1}{9}$,
$$ \mathbb{E}[(T_\rho f)^4] \le G^2 + 2 G H + \frac{H^2}{9} \le (G + H)^2 = \lVert f \rVert_2^4 . $$
2. Put $F = T_\rho f$. By Plancherel's identity (@thm:wcub-parseval), $\mathbb{E}[F \cdot F] = \sum_S \rho^{|S|} \hat{f}(S) \hat{F}(S) = \mathbb{E}[f \cdot T_\rho F]$. By Hölder's inequality (@thm:lsp-holder) with the conjugate exponents $\frac{4}{3}$ and $4$, and by part 1 for the function $F$,
$$ \lVert F \rVert_2^2 = \mathbb{E}[f \cdot T_\rho F] \le \lVert f \rVert_{4/3} \, \lVert T_\rho F \rVert_4 \le \lVert f \rVert_{4/3} \, \lVert F \rVert_2 . $$
If $F = 0$, part 2 holds. Otherwise divide by $\lVert F \rVert_2$.
:::

Part 2 comes from part 1 by duality. The identity $\mathbb{E}[F \cdot T_\rho G] = \mathbb{E}[T_\rho F \cdot G]$ moves the operator to the other side, and Hölder's inequality turns a bound into $L^4$ into a bound out of the conjugate space $L^{4/3}$. @sec:hypc-two-point uses the same step for all exponents.

The theorem gives back the lemma of Bonami, with the same constant. Let $f$ have degree at most $k$, put $\rho = 1/\sqrt{3}$, and let $g = \sum_S \rho^{-|S|} \hat{f}(S) \chi_S$. Then $T_\rho g = f$, and Parseval's identity gives $\lVert g \rVert_2^2 \le \rho^{-2k} \lVert f \rVert_2^2 = 3^k \lVert f \rVert_2^2$. By part 1, $\lVert f \rVert_4 \le \lVert g \rVert_2 \le \sqrt{3}^{\,k} \lVert f \rVert_2$, which is @eq:hypc-bonami.

::: example ex:hypc-point (A point under noise)
Let $f = 1_{\{a\}}$ be the indicator of one point $a$ of $\{-1, 1\}^n$. Then $f = \prod_i \frac{1 + a_i x_i}{2}$, and $T_\rho f = \prod_i \frac{1 + \rho a_i x_i}{2}$. The factors depend on distinct coordinates, so the mean of a product of them is the product of the means. With $\rho^2 = \frac{1}{3}$,
$$ \begin{aligned} \lVert T_\rho f \rVert_2^2 &= \prod_{i=1}^n \frac{\mathbb{E}[(1 + \rho a_i x_i)^2]}{4} = \Big( \frac{1 + \rho^2}{4} \Big)^n = 3^{-n} , \\ \lVert f \rVert_{4/3}^2 &= (2^{-n})^{3/2} \approx 0.354^n . \end{aligned} $$
So part 2 holds with room to spare, by the factor $(3 / 2^{3/2})^n \approx 1.061^n$. Here $\lVert T_\rho f \rVert_2^2 = \operatorname{Stab}_{1/3}[f]$, and part 2 says that $\operatorname{Stab}_{1/3}[1_A] \le \mu(A)^{3/2}$ for every set $A$. @sec:hypc-consequences turns this into the expansion of small sets.
:::

::: check chk:hypc-two-four

1. Let $\rho = 0.6$ and $f = 1 + b x$ on one bit. For which $b > 0$ is $\lVert T_\rho f \rVert_4 > \lVert f \rVert_2$?
2. In the proof of part 1, why is $T_\rho (x_n h) = \rho x_n T_\rho h$?
3. Check part 2 of @thm:hypc-two-four for $f = 1_{\{a\}}$ on $n = 2$ bits and $\rho = 1/\sqrt{3}$, with the numbers of @ex:hypc-point.
:::
