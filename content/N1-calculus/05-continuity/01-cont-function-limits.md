---
title: The limit of a function
---

The formula $f(x) = \dfrac{x^2 - 1}{x - 1}$ gives no value at $x = 1$, because there it asks for $0/0$. At points near 1 it gives values without trouble:

| $x$ | $0.9$ | $0.99$ | $0.999$ | $1.001$ | $1.01$ | $1.1$ |
| --- | --- | --- | --- | --- | --- | --- |
| $f(x)$ | $1.9$ | $1.99$ | $1.999$ | $2.001$ | $2.01$ | $2.1$ |

The values come close to 2 when $x$ comes close to 1, from either side. At school this is written $\lim_{x \to 1} f(x) = 2$, and found by cancelling: $f(x) = x + 1$ for $x \ne 1$. A table cannot prove a limit, because it shows only finitely many points. We need a definition in the style of the limit of a sequence (@def:sequence-limit), with the distance of $x$ from 1 in the place of the index $n$.

Take $f(x) = x^2$ near $a = 1$, where the values come close to $L = 1$. Ask a question with a number in it: how close to 1 must $x$ be so that $x^2$ is within $0.5$ of 1? We need $0.5 < x^2 < 1.5$, that is $0.707\dots < x < 1.224\dots$. So each $x$ with $|x - 1| < 0.22$ works. For the tolerance $0.2$ the same computation gives $0.894\dots < x < 1.095\dots$, and each $x$ with $|x - 1| < 0.09$ works. @fig:cont-epsilon-delta draws the two answers as boxes. The tolerance on the values is a horizontal band of height $2\varepsilon$, and the allowed inputs are a vertical band of width $2\delta$. The graph over the vertical band stays in the box where the bands cross.

::: figure fig:cont-epsilon-delta {fig=n1-epsilon-delta width=1}
The graph of $x^2$ near $a = 1$, with $L = 1$. The horizontal band holds the values within $\varepsilon$ of $L$. Over the vertical band of width $2\delta$ the graph stays inside the box. (a) For $\varepsilon = 0.5$ each $\delta \le 0.22$ works. (b) For the smaller $\varepsilon = 0.2$ the box must be narrower, $\delta \le 0.095$.
:::

A smaller $\varepsilon$ asks for a smaller $\delta$. The limit is $L$ when we can answer for every $\varepsilon$. Two details need care. The function need not be defined at $a$, and its value there plays no role, so we look only at $x \ne a$. And there must be points of the domain near $a$, or the question is empty.

::: definition def:function-limit (Limit of a function)
Let $D$ be a set of real numbers, let $f : D \to \mathbb{R}$ be a function, and let $a$ be a real number such that each interval $(a - r, a + r)$ with $r > 0$ contains a point of $D$ other than $a$. A number $L$ is the **limit of the function** $f$ at $a$, written $\lim_{x \to a} f(x) = L$ or $f(x) \to L$ as $x \to a$, when for each $\varepsilon > 0$ there is a $\delta > 0$ such that
$$ |f(x) - L| < \varepsilon \quad\text{for all } x \in D \text{ with } 0 < |x - a| < \delta . $$ {#eq:cont-limit-def}
:::

::: lean def:function-limit
:::

The condition $0 < |x - a|$ removes the point $a$ itself. The condition on $a$ holds for each point of an interval with more than one point, and for each end point of it. So for functions on intervals it is no restriction. With it, a function has at most one limit at $a$.

::: proposition prop:cont-limit-unique (Limits are unique)
If $\lim_{x \to a} f(x) = L$ and $\lim_{x \to a} f(x) = M$, then $L = M$.
:::

::: proof
Suppose $L \ne M$, and let $\varepsilon = |L - M|/2 > 0$. The two limits give numbers $\delta_1$ and $\delta_2$. Let $\delta$ be the smaller of them, and choose a point $x \in D$ with $0 < |x - a| < \delta$, which exists by the condition on $a$. Then $|L - M| \le |L - f(x)| + |f(x) - M| < 2\varepsilon = |L - M|$, which is false.
:::

::: lean prop:cont-limit-unique
:::

A proof that $\lim_{x \to a} f(x) = L$ is a recipe that turns each $\varepsilon$ into a $\delta$. We find the recipe as for sequences: write $|f(x) - L|$ as a factor $|x - a|$ times something, and bound the something.

::: example ex:cont-limit-proofs (Limits from the definition)
1. $\lim_{x \to 3} (2x + 1) = 7$. Here $|(2x + 1) - 7| = 2|x - 3|$. Given $\varepsilon > 0$, let $\delta = \varepsilon/2$. If $0 < |x - 3| < \delta$, then $|(2x + 1) - 7| < 2\delta = \varepsilon$.
2. $\lim_{x \to 1} x^2 = 1$. Here $|x^2 - 1| = |x - 1|\,|x + 1|$. The second factor is not constant, so we first keep $x$ near 1: if $|x - 1| < 1$, then $0 < x < 2$ and $|x + 1| < 3$. Given $\varepsilon > 0$, let $\delta = \min(1, \varepsilon/3)$. If $0 < |x - 1| < \delta$, then $|x^2 - 1| < 3\delta \le \varepsilon$. For $\varepsilon = 0.5$ this gives $\delta = 1/6$, smaller than the best $\delta \approx 0.22$ of @fig:cont-epsilon-delta. Any $\delta$ that works is good enough.
3. $\lim_{x \to 1} \dfrac{x^2 - 1}{x - 1} = 2$. For $x \ne 1$ the function equals $x + 1$, so $|f(x) - 2| = |x - 1|$ and $\delta = \varepsilon$ works. The definition never looks at $x = 1$.
4. $\lim_{x \to 2} \dfrac1x = \dfrac12$. Here $\left|\dfrac1x - \dfrac12\right| = \dfrac{|x - 2|}{2|x|}$. If $|x - 2| < 1$, then $x > 1$ and the fraction is less than $|x - 2|/2$. So $\delta = \min(1, 2\varepsilon)$ works.
:::

::: example ex:cont-no-limit (A function with no limit)
Let $H(x) = 0$ for $x < 0$ and $H(x) = 1$ for $x \ge 0$. We show that $H$ has no limit at 0. Suppose that $\lim_{x \to 0} H(x) = L$, and take $\varepsilon = \tfrac12$. Each interval $(-\delta, \delta)$ contains a point $x < 0$ with $H(x) = 0$ and a point $x > 0$ with $H(x) = 1$. Both values would be within $\tfrac12$ of $L$, so $1 = |1 - 0| < \tfrac12 + \tfrac12$, which is false.
:::

The function $H$ fails because it does two different things on the two sides of 0. Each side by itself behaves well, and a one-sided limit sees only one side. @fig:cont-one-sided shows a function whose two sides approach two different heights.

::: figure fig:cont-one-sided {fig=n1-one-sided-limits width=0.8}
The function $f(x) = 1 + x^2/2$ for $x < 1$ and $f(x) = x - \tfrac12$ for $x \ge 1$. From the left the values approach $\tfrac32$ (hollow dot); from the right they approach $\tfrac12$, which is also $f(1)$ (full dot). The two one-sided limits exist and differ, so $\lim_{x \to 1} f(x)$ does not exist.
:::

::: definition def:one-sided-limit (One-sided limits)
Let $f : D \to \mathbb{R}$, and let $a$ be a number such that each interval $(a, a + r)$ with $r > 0$ contains a point of $D$. The number $L$ is the **one-sided limit** of $f$ at $a$ from the right, written $\lim_{x \to a^+} f(x) = L$, when for each $\varepsilon > 0$ there is a $\delta > 0$ such that $|f(x) - L| < \varepsilon$ for all $x \in D$ with $a < x < a + \delta$. The limit from the left, $\lim_{x \to a^-} f(x)$, is the same with $a - \delta < x < a$.
:::

::: lean def:one-sided-limit
:::

For $H$ above, $\lim_{x \to 0^-} H(x) = 0$ and $\lim_{x \to 0^+} H(x) = 1$: on each side the function is constant, and each $\delta$ works. At an end point of an interval only one side exists. For example $\lim_{x \to 0^+} \sqrt x = 0$, because $\sqrt x < \varepsilon$ for $0 < x < \varepsilon^2$.

::: proposition prop:cont-two-sides (A limit is two equal one-sided limits)
Let $a$ have points of $D$ on both sides in each interval $(a - r, a + r)$. Then $\lim_{x \to a} f(x) = L$ if and only if both one-sided limits at $a$ exist and equal $L$.
:::

::: proof
If $\lim_{x \to a} f(x) = L$, the $\delta$ for an $\varepsilon$ works for each side, because $a < x < a + \delta$ and $a - \delta < x < a$ both imply $0 < |x - a| < \delta$. Conversely, let the two one-sided limits be $L$, and let $\varepsilon > 0$. The two sides give $\delta_1$ and $\delta_2$. With $\delta = \min(\delta_1, \delta_2)$, each $x$ with $0 < |x - a| < \delta$ lies on one of the two sides, so $|f(x) - L| < \varepsilon$.
:::

::: lean prop:cont-two-sides
:::

The last kind of limit lets $x$ grow without bound. The function $f(x) = \dfrac{2x + 1}{x + 1}$ has the values $1.5$, $1.833\dots$, $1.990\dots$ at $x = 1, 5, 100$. They approach 2, and @fig:cont-limit-at-infinity shows the graph entering a band around the level 2 and staying in it. Now the question is not "how close to $a$" but "how large".

::: figure fig:cont-limit-at-infinity {fig=n1-limit-at-infinity width=0.8}
The graph of $f(x) = (2x + 1)/(x + 1) = 2 - 1/(x + 1)$. For $\varepsilon = 0.2$ the graph stays inside the band $|y - 2| < \varepsilon$ for all $x > M = 4$. A smaller $\varepsilon$ needs a larger $M$.
:::

::: definition def:limit-at-infinity (Limit at infinity)
Let $f : D \to \mathbb{R}$, where $D$ is not bounded above. The number $L$ is the **limit at infinity** of $f$, written $\lim_{x \to \infty} f(x) = L$, when for each $\varepsilon > 0$ there is a number $M$ such that $|f(x) - L| < \varepsilon$ for all $x \in D$ with $x > M$. The limit $\lim_{x \to -\infty} f(x)$ is the same with $x < M$, for a set $D$ that is not bounded below.
:::

::: lean def:limit-at-infinity
:::

For the example, $|f(x) - 2| = \dfrac{1}{x + 1}$, which is less than $\varepsilon$ when $x > 1/\varepsilon - 1$. So $M = 1/\varepsilon - 1$ works, and $\varepsilon = 0.2$ gives $M = 4$ as in the figure. A sequence $(a_n)$ is a function on the set $D = \{1, 2, 3, \dots\}$, and for it @def:limit-at-infinity is @def:sequence-limit.

::: remark rem:cont-infinite-limits (Infinite limits)
A function can also grow without bound near a point. We write $\lim_{x \to a} f(x) = \infty$ when for each number $K$ there is a $\delta > 0$ such that $f(x) > K$ for all $x \in D$ with $0 < |x - a| < \delta$. For example $\lim_{x \to 0} 1/x^2 = \infty$, with $\delta = 1/\sqrt K$ for $K > 0$. The same change of words gives $\lim_{x \to \infty} f(x) = \infty$ and the one-sided forms. An infinite limit is a way for the limit to fail to exist, described more precisely.
:::

::: pitfall pit:cont-plug-in
At school a limit is often found by putting $x = a$ into the formula. That is not the definition, and it can give the wrong answer. For $H$ of @ex:cont-no-limit the value $H(0) = 1$ exists, but the limit does not. For $(x^2 - 1)/(x - 1)$ the limit exists, but the value does not. The limit looks only at points near $a$, and never at $a$. Putting in $x = a$ is correct exactly for the continuous functions of @sec:cont-continuity.
:::

::: check chk:cont-function-limits
1. For $\lim_{x \to 4} (5 - 3x) = -7$, give a $\delta$ that works for $\varepsilon = 0.03$, and a formula for $\delta$ in terms of $\varepsilon$.
2. Find $\lim_{x \to 0^-} \dfrac{|x|}{x}$ and $\lim_{x \to 0^+} \dfrac{|x|}{x}$. Does $\lim_{x \to 0} \dfrac{|x|}{x}$ exist?
3. For $\lim_{x \to \infty} \dfrac{x}{x + 3} = 1$, find an $M$ that works for $\varepsilon = 0.01$.
:::
