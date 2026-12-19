---
title: Normal functions and fixed points
---

Many functions on the ordinals that recursion defines have two properties: they are strictly increasing, and at a limit they take the supremum of the earlier values. Such functions have fixed points, and the fixed points come back often in the rest of the book. The $\varepsilon$-numbers of Chapter 5 are the fixed points of $\alpha \mapsto \omega^\alpha$, and in Chapter 9 the fixed points of a normal function give closed unbounded sets.

## Normal functions

::: definition def:tfr-normal (Normal function)
A class function $f$ from the ordinals to the ordinals is a **normal function** if
1. it is strictly increasing: $\alpha < \beta$ implies $f(\alpha) < f(\beta)$;
2. it is continuous: $f(\lambda) = \sup_{\beta < \lambda} f(\beta)$ for each limit ordinal $\lambda$.
:::

::: lean def:tfr-normal
:::

The word continuous has a reason: in the order topology on the ordinals, condition 2 is continuity in the usual sense. @fig:tfr-normal draws a model of a normal function on the real line: an increasing graph with no jumps, on or above the diagonal.

::: figure fig:tfr-normal {fig=f3-tfr-normal width=0.6}
A model of a normal function $f$, drawn on the real line. Its graph, in colour, rises and has no jumps. By @ex:tfr-increasing it lies on or above the diagonal $y = \alpha$. It touches the diagonal at the fixed points, where $f(\beta) = \beta$.
:::

::: example ex:tfr-normal-examples (Normal or not)
1. For each ordinal $\gamma$, the map $\alpha \mapsto \gamma + \alpha$ of @ex:tfr-ordinal-sum is normal. It is continuous by the limit rule. It is strictly increasing by @prop:tfr-induction-three on $\beta$. The statement that $\gamma + \alpha < \gamma + \beta$ for all $\alpha < \beta$ holds at $0$. It passes to $\beta + 1$ since $\gamma + \beta < (\gamma + \beta) + 1$, and it passes to a limit $\lambda$ since each $\alpha < \lambda$ has $\alpha + 1 < \lambda$ and $\gamma + \alpha < \gamma + (\alpha + 1) \le \gamma + \lambda$.
2. The successor map $\alpha \mapsto \alpha + 1$ is strictly increasing but not normal. At the limit $\omega$, $\sup_{n < \omega} (n + 1) = \omega$, while the value at $\omega$ is $\omega + 1$.
3. The identity $\alpha \mapsto \alpha$ is normal, and each ordinal is a fixed point.
:::

By @ex:tfr-increasing, a normal function $f$ has $\alpha \le f(\alpha)$ for each $\alpha$. A fixed point is an ordinal $\beta$ with $f(\beta) = \beta$, where the graph meets the diagonal.

## The fixed point theorem

::: theorem thm:tfr-fixed-point (Fixed points of normal functions)
Let $f$ be a normal function and $\alpha$ an ordinal.
1. The ordinal $\beta = \sup_{n < \omega} f^n(\alpha)$ is a fixed point of $f$, and it is the least fixed point $\ge \alpha$.
2. The supremum of a nonempty set of fixed points of $f$ is a fixed point.

So the fixed points of $f$ form a class with no upper bound, and it is closed under suprema of sets.
:::

::: lean thm:tfr-fixed-point
:::

Here is the idea of the proof of part 1, and @fig:tfr-fixed-point-chain draws it. The iterates $\alpha \le f(\alpha) \le f^2(\alpha) \le \dots$ rise, by @ex:tfr-increasing. If two of them are equal, say $f^{n+1}(\alpha) = f^n(\alpha)$, then $f^n(\alpha)$ is a fixed point, and the sequence stops there. If not, the iterates strictly increase, and their supremum $\beta$ is a limit. Continuity then gives
$$ f(\beta) = \sup_{\gamma < \beta} f(\gamma) = \sup_{n < \omega} f(f^n(\alpha)) = \sup_{n < \omega} f^{n+1}(\alpha) = \beta . $$
The middle equality holds because each $\gamma < \beta$ lies below some $f^n(\alpha)$. In @exr:tfr-fixed-point-proof you check the details and prove that $\beta$ is the least fixed point at or above $\alpha$, and you prove part 2.

::: figure fig:tfr-fixed-point-chain {fig=f3-tfr-fixed-point-chain width=0.62}
The iterates $\alpha$, $f(\alpha)$, $f(f(\alpha))$ and so on, drawn as a staircase between the graph of $f$ and the diagonal, in a model on the real line. The iterates rise and crowd toward their supremum $\beta$, where the graph meets the diagonal: $f(\beta) = \beta$.
:::

Part 2 of the theorem needs the supremum of a set of fixed points. The fixed points do not form a set: by part 1 there is one above each ordinal, so by @prop:wo-bounded they form a proper class.

## The first fixed point of $\alpha \mapsto \omega + \alpha$

Let $f(\alpha) = \omega + \alpha$, a normal function by @ex:tfr-normal-examples. Its least fixed point is $\beta = \sup_n f^n(0)$, by @thm:tfr-fixed-point. The iterates are
$$ 0 , \quad \omega , \quad \omega + \omega = \omega \cdot 2 , \quad \omega + \omega \cdot 2 = \omega \cdot 3 , \quad \dots $$
Here $\omega \cdot k$ is the order type of $k$ copies of $\omega$, one after the other, as in Chapter 3, and $\omega + \omega \cdot k = \omega \cdot (k + 1)$ is one more copy in front. So $\beta = \sup_k \omega \cdot k$. In the plane picture @fig:wo-lex-plane, $\omega \cdot k$ is the set of the points of the first $k$ columns, and the supremum is all of $\omega \times \omega$ in its lexicographic order, the ordinal $\omega^2$.

So the least ordinal with $\omega + \beta = \beta$ is $\beta = \omega^2$. No smaller ordinal is a fixed point. Let $\gamma < \omega^2$, and let $k$ be the least number with $\gamma < \omega \cdot (k + 1)$. Then $\omega \cdot k \le \gamma$, and as $f$ is increasing, $f(\gamma) \ge f(\omega \cdot k) = \omega \cdot (k + 1) > \gamma$. With the arithmetic of Chapter 5 you can show that the fixed points of $f$ are exactly the ordinals $\beta \ge \omega^2$.

::: check chk:tfr-normal
1. Is $\alpha \mapsto \alpha + 2$ normal? Is the map with $f(\alpha) = \alpha$ for $\alpha < \omega$ and $f(\alpha) = \alpha + 1$ for $\alpha \ge \omega$ normal?
2. For $f(\alpha) = \omega + \alpha$, compute the iterates $f^n(1)$ for $n \le 3$. What is their supremum?
3. Why is $\beta = \sup_n f^n(\alpha)$ a limit ordinal when the iterates strictly increase?
:::
