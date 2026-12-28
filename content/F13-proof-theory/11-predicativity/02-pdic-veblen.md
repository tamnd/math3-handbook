---
title: The functions of Veblen
---

The table of @sec:pdic-opening has a function for each number: each one lists the ordinals that the one before it does not move. Now we want a function $\varphi_{\alpha}$ for each *ordinal* $\alpha$. What shall $\varphi_{\omega}$ list, when there is no function directly before it?

## All functions at once

Recall that a function $f$ on the ordinals is *normal* if it is strictly increasing and continuous (@def:tfr-normal), and that an ordinal $\xi$ with $f(\xi) = \xi$ is a *fixed point* of $f$. The answer is to ask for the common fixed points of all functions before.

::: definition def:pdic-veblen (The functions $\varphi_{\alpha}$) {lean="none: planned as a tie to Ordinal.veblen of Mathlib"}
Let $\varphi_0(\beta) = \omega^{\beta}$. For $\alpha > 0$ let $C_{\alpha}$ be the class of all $\xi$ with $\varphi_{\gamma}(\xi) = \xi$ for *all* $\gamma < \alpha$. Then $\varphi_{\alpha}(\beta)$ is the least member of $C_{\alpha}$ that is larger than $\varphi_{\alpha}(\beta')$ for all $\beta' < \beta$. The $\varphi_{\alpha}$ are the **Veblen functions**.
:::

So $\varphi_{\alpha}(0), \varphi_{\alpha}(1), \dots$ is the list of $C_{\alpha}$ in its order. $C_1$ is the class of the fixed points of the power of $\omega$, so $\varphi_1(\beta) = \varepsilon_{\beta}$. $C_2$ has the common fixed points of $\varphi_0$ and $\varphi_1$. It is enough to look at $\varphi_1$, since a fixed point of $\varphi_1$ is a value of $\varphi_1$, and $\varphi_0$ does not move these values. For $C_{\omega}$ no single function is enough.

The definition needs a proof that the list never ends. We need members of $C_{\alpha}$ above each ordinal.

::: theorem thm:pdic-veblen-normal (The functions exist and are normal) {lean="none: planned as a tie to Ordinal.isNormal_veblen of Mathlib"}
For each $\alpha$ the function $\varphi_{\alpha}$ is defined for all ordinals and is normal. For $\alpha > 0$ its values are exactly the members of $C_{\alpha}$.
:::

::: proof
By induction on $\alpha$. For $\alpha = 0$ this is @prop:oar-exp-laws. Let $\alpha > 0$, and let the theorem hold for all $\gamma < \alpha$.

1. *Above each $\xi$ there is a member of $C_{\alpha}$.* Let
$$ \delta_0 = \xi + 1 , \qquad \delta_{n + 1} = \sup_{\gamma < \alpha} \varphi_{\gamma}(\delta_n) , \qquad \delta = \sup_n \delta_n . $$
A normal function has $\zeta \le \varphi_{\gamma}(\zeta)$ (@ex:tfr-increasing), so $\delta_0 \le \delta_1 \le \dots$ Let $\gamma < \alpha$. We show $\varphi_{\gamma}(\delta) = \delta$. If $\delta_{n + 1} = \delta_n$ for some $n$, then the sequence stays there, and $\delta = \delta_n \le \varphi_{\gamma}(\delta_n) \le \delta_{n + 1} = \delta$. If not, the sequence rises strictly, so $\delta$ is a limit. Since $\varphi_{\gamma}$ is continuous,
$$ \delta \le \varphi_{\gamma}(\delta) = \sup_n \varphi_{\gamma}(\delta_n) \le \sup_n \delta_{n + 1} = \delta . $$

2. *The supremum of a nonempty set of members of $C_{\alpha}$ is a member.* For each single $\varphi_{\gamma}$ this is part 2 of @thm:tfr-fixed-point.
3. *$\varphi_{\alpha}$ is defined and normal.* By 1 the least member that the definition asks for exists, and $\varphi_{\alpha}$ is strictly increasing. Let $\lambda$ be a limit. By 2, $\sigma = \sup_{\beta < \lambda} \varphi_{\alpha}(\beta)$ is in $C_{\alpha}$. It is larger than each $\varphi_{\alpha}(\beta)$ with $\beta < \lambda$, and no smaller ordinal is. So $\varphi_{\alpha}(\lambda) = \sigma$.
4. *Each $\xi$ in $C_{\alpha}$ is a value.* Since $\xi \le \varphi_{\alpha}(\xi)$, there is a least $\beta$ with $\xi \le \varphi_{\alpha}(\beta)$. Then $\xi$ is larger than $\varphi_{\alpha}(\beta')$ for all $\beta' < \beta$, so the definition gives $\varphi_{\alpha}(\beta) \le \xi$.
:::

Step 1 is the proof of @thm:tfr-fixed-point for many functions at once. It does not ask whether $\alpha$ is a limit. @fig:pdic-veblen shows the first three functions.

::: figure fig:pdic-veblen {fig=f13-pdic-veblen width=0.98}
Three lines with the values of $\varphi_0$, $\varphi_1$ and $\varphi_2$, not to scale. Each line keeps only some points of the line above: those that the function above does not move. A dashed line joins the same ordinal in two rows. Below each point stands its argument in gray.
:::

We shall use three facts all the time.

$$ \varphi_{\gamma}(\varphi_{\alpha}(\beta)) = \varphi_{\alpha}(\beta) \quad \text{for } \gamma < \alpha , \qquad \alpha \le \varphi_{\alpha}(0) , \quad \beta \le \varphi_{\alpha}(\beta) . $$ {#eq:pdic-two-facts}

The first is the definition, and the last holds for each normal function. For the middle one let $\gamma < \alpha$. By induction $\gamma \le \varphi_{\gamma}(0)$, and $0 < \varphi_{\alpha}(0)$, so $\gamma \le \varphi_{\gamma}(0) < \varphi_{\gamma}(\varphi_{\alpha}(0)) = \varphi_{\alpha}(0)$. All ordinals below $\alpha$ are below $\varphi_{\alpha}(0)$, and this gives $\alpha \le \varphi_{\alpha}(0)$.

In particular each value $\varphi_{\alpha}(\beta)$ is a power of $\omega$, since $\varphi_0$ does not move it if $\alpha > 0$. So a finite sum of ordinals below $\varphi_{\alpha}(\beta)$ is below $\varphi_{\alpha}(\beta)$. This table has the first values. Later sections come back to it.

| | at $0$ | at $1$ | at $2$ | at $\omega$ |
| --- | --- | --- | --- | --- |
| $\varphi_0$ | $1$ | $\omega$ | $\omega^2$ | $\omega^{\omega}$ |
| $\varphi_1$ | $\varepsilon_0$ | $\varepsilon_1$ | $\varepsilon_2$ | $\varepsilon_{\omega} = \sup_n \varepsilon_n$ |
| $\varphi_2$ | limit of $\varepsilon_0, \varepsilon_{\varepsilon_0}, \dots$ | limit of $\xi, \varepsilon_{\xi}, \varepsilon_{\varepsilon_{\xi}}, \dots$ for $\xi = \varphi_2(0) + 1$ | the same for $\xi = \varphi_2(1) + 1$ | $\sup_n \varphi_2(n)$ |

## Comparing two values

Which is larger, $\varphi_{\alpha}(\beta)$ or $\varphi_{\gamma}(\delta)$? If the indices differ, the smaller function does not move the other value. So we can take it away on both sides.

::: proposition prop:pdic-compare (Three cases) {lean="none: planned as a tie to Ordinal.veblen_lt_veblen_iff of Mathlib"}
For all ordinals, $\varphi_{\alpha}(\beta) < \varphi_{\gamma}(\delta)$ holds exactly if

1. $\alpha = \gamma$ and $\beta < \delta$, or
2. $\alpha < \gamma$ and $\beta < \varphi_{\gamma}(\delta)$, or
3. $\alpha > \gamma$ and $\varphi_{\alpha}(\beta) < \delta$.

The same is true if $<$ is replaced by $=$ in the four places where it compares values and arguments.
:::

::: proof

1. The function $\varphi_{\alpha}$ is strictly increasing.
2. Let $\alpha < \gamma$. By @eq:pdic-two-facts, $\varphi_{\gamma}(\delta) = \varphi_{\alpha}(\varphi_{\gamma}(\delta))$. So we compare $\varphi_{\alpha}(\beta)$ with $\varphi_{\alpha}(\varphi_{\gamma}(\delta))$, and this is case 1 for the arguments $\beta$ and $\varphi_{\gamma}(\delta)$.
3. Let $\alpha > \gamma$. Then $\varphi_{\alpha}(\beta) = \varphi_{\gamma}(\varphi_{\alpha}(\beta))$, and we compare $\varphi_{\alpha}(\beta)$ with $\delta$.
:::

@fig:pdic-compare has the three cases side by side.

::: figure fig:pdic-compare {fig=f13-pdic-compare width=0.95}
If the indices are equal, the arguments decide. If they differ, the value with the larger index stays as it is, and it is compared with the argument of the other one. Below each case is an example.
:::

::: example ex:pdic-compare-two (Two comparisons)

1. Compare $\varphi_1(\varphi_2(0) + 1)$ with $\varphi_2(1)$. The left index is smaller, so case 2 compares $\varphi_2(0) + 1$ with $\varphi_2(1)$. The second one is a limit above $\varphi_2(0)$, so it is larger. Hence $\varphi_1(\varphi_2(0) + 1) < \varphi_2(1)$.
2. Compare $\varphi_1(\varphi_2(0))$ with $\varphi_2(0)$. Case 2 compares $\varphi_2(0)$ with $\varphi_2(0)$. They are equal, and so are the two values.
:::

A larger index never gives a smaller value: if $\alpha \le \gamma$, then $\beta \le \varphi_{\gamma}(\beta)$ gives $\varphi_{\alpha}(\beta) \le \varphi_{\alpha}(\varphi_{\gamma}(\beta)) = \varphi_{\gamma}(\beta)$ for $\alpha < \gamma$. The two values can be equal, as the second example shows.

## The first ordinal that needs itself

::: definition def:pdic-gamma-zero (The ordinal $\Gamma_0$) {lean="none: planned as a tie to Ordinal.gamma of Mathlib"}
The ordinal **Γ₀**, in formulas $\Gamma_0$, is the least ordinal $\alpha$ with $\varphi_{\alpha}(0) = \alpha$.
:::

::: proposition prop:pdic-gamma-closed (How to reach $\Gamma_0$) {lean="none: planned as a tie to Ordinal.veblen_gamma_zero and Ordinal.lt_gamma_zero of Mathlib"}

1. Let $\gamma_0 = 0$ and $\gamma_{n + 1} = \varphi_{\gamma_n}(0)$. Then $\Gamma_0$ exists, and it is the limit of $\gamma_0 < \gamma_1 < \gamma_2 < \dots$
2. If $\alpha$ and $\beta$ are below $\Gamma_0$, then so are $\alpha + \beta$ and $\varphi_{\alpha}(\beta)$.
:::

::: proof

1. If $\alpha < \alpha'$, then $\varphi_{\alpha}(0) < \varphi_{\alpha}(\varphi_{\alpha'}(0)) = \varphi_{\alpha'}(0)$. Since $\gamma_0 = 0 < 1 = \gamma_1$, the sequence rises strictly. Let $\Gamma$ be its limit. First we show that $\Gamma$ is in $C_{\Gamma}$. Let $\alpha < \Gamma$, say $\alpha < \gamma_n$. For $m \ge n$ the ordinal $\gamma_{m + 1} = \varphi_{\gamma_m}(0)$ is not moved by $\varphi_{\alpha}$. So by continuity $\varphi_{\alpha}(\Gamma) = \sup_m \gamma_{m + 1} = \Gamma$. Hence $\varphi_{\Gamma}(0) \le \Gamma$, since $\varphi_{\Gamma}(0)$ is the least member of $C_{\Gamma}$. And $\Gamma \le \varphi_{\Gamma}(0)$ by @eq:pdic-two-facts. No $\alpha < \Gamma$ has the property: take $n$ with $\gamma_n \le \alpha < \gamma_{n + 1}$, then $\alpha < \gamma_{n + 1} = \varphi_{\gamma_n}(0) \le \varphi_{\alpha}(0)$. So $\Gamma = \Gamma_0$.
2. By 1, $\Gamma_0 = \varphi_{\Gamma_0}(0)$, so $\varphi_{\alpha}$ does not move $\Gamma_0$. Hence $\varphi_{\alpha}(\beta) < \varphi_{\alpha}(\Gamma_0) = \Gamma_0$. Since $\Gamma_0$ is a power of $\omega$, sums stay below it.
:::

The sequence begins with $0$, $1$, $\varepsilon_0$, $\varphi_{\varepsilon_0}(0)$, and then comes $\varphi_{\varphi_{\varepsilon_0}(0)}(0)$. Part 2 is the exact form of the promise in @sec:pdic-opening: whoever starts from 0 and uses sums and the functions $\varphi_{\alpha}$, with any index that is already there, never leaves the ordinals below $\Gamma_0$. The next section shows that each of them is reached.

The sign $\Gamma_0$ is always this ordinal. The letter $\Gamma$ without an index is a list of formulas, as in the chapters before.

::: check chk:pdic-veblen

1. Put $\varphi_2(3)$, $\varphi_1(\varphi_2(3) + 1)$ and $\varphi_0(\varphi_2(3))$ in order.
2. Which ordinals below $\varphi_3(0)$ have the form $\varphi_1(\varphi_2(\beta))$?
3. Why is $\Gamma_0$ larger than $\varphi_{\varepsilon_{\omega}}(\varepsilon_{\omega} + 5)$?
:::
