---
title: The algebra of limits
---

At school, $\lim_{x \to 2} (x^2 + 3x)$ is found as $4 + 6 = 10$, by taking the limit of each piece. With the definition, a proof from scratch would need a new $\delta$ for each new formula. The rules of this section do the work once. They are the rules for sequences of Chapter 2 (@thm:limit-algebra), carried over by the sequential criterion.

::: proposition prop:cont-limit-algebra (Limits of sums, products and quotients)
Let $f$ and $g$ be functions on $D$, let $a$ be as in @def:function-limit, and let $\lim_{x \to a} f(x) = L$ and $\lim_{x \to a} g(x) = M$. Then:

1. $\lim_{x \to a} \big(f(x) + g(x)\big) = L + M$ and $\lim_{x \to a} c f(x) = cL$ for each number $c$;
2. $\lim_{x \to a} f(x) g(x) = LM$;
3. if $M \ne 0$, then $\lim_{x \to a} f(x)/g(x) = L/M$, where $f/g$ is defined on the set of the $x \in D$ with $g(x) \ne 0$.
:::

::: proof
Let $(x_n)$ be a sequence in $D$ with $x_n \ne a$ and $x_n \to a$. By @thm:sequential-criterion, $f(x_n) \to L$ and $g(x_n) \to M$. By @thm:limit-algebra, $f(x_n) + g(x_n) \to L + M$, $c f(x_n) \to cL$ and $f(x_n) g(x_n) \to LM$. This holds for each such sequence, so @thm:sequential-criterion in the other direction gives parts 1 and 2.

For part 3 we first check that the quotient has points near $a$. Take $\varepsilon = |M|/2$ in the limit of $g$: there is a $\delta_0 > 0$ with $|g(x) - M| < |M|/2$, and so $|g(x)| > |M|/2 > 0$, for $x \in D$ with $0 < |x - a| < \delta_0$. So $g(x) \ne 0$ at all points of $D$ near $a$, and $a$ satisfies the condition of @def:function-limit for the domain of $f/g$. Now let $(x_n)$ be a sequence in this domain with $x_n \ne a$ and $x_n \to a$. Then $g(x_n) \to M \ne 0$, and @thm:limit-algebra gives $f(x_n)/g(x_n) \to L/M$.
:::

::: lean prop:cont-limit-algebra
:::

The rules apply to one-sided limits and to limits at infinity with the same proof, by @rem:cont-sequential-variants. The squeeze theorem carries over in the same way.

::: proposition prop:cont-squeeze (Squeeze theorem for functions)
Let $f$, $g$ and $h$ be functions on $D$ with $f(x) \le g(x) \le h(x)$ for all $x \in D$ near $a$, $x \ne a$. If $\lim_{x \to a} f(x) = \lim_{x \to a} h(x) = L$, then $\lim_{x \to a} g(x) = L$.
:::

::: proof
For a sequence $x_n \to a$ in $D$ with $x_n \ne a$, the terms $x_n$ are near $a$ for large $n$, so $f(x_n) \le g(x_n) \le h(x_n)$ for large $n$. Both outer sequences tend to $L$, and @thm:squeeze gives $g(x_n) \to L$. Then @thm:sequential-criterion gives the limit of $g$.
:::

::: lean prop:cont-squeeze
:::

In the same way @prop:limit-preserves-le gives: if $f(x) \le g(x)$ for $x$ near $a$ and both limits exist, then $\lim_{x \to a} f(x) \le \lim_{x \to a} g(x)$.

::: example ex:cont-limit-algebra (Limits by the rules)
1. A polynomial. From $\lim_{x \to a} x = a$ (take $\delta = \varepsilon$) and $\lim_{x \to a} c = c$, the product rule gives $\lim_{x \to a} x^2 = a^2$, then $\lim_{x \to a} x^k = a^k$ for each $k$ by induction. The sum rule then gives $\lim_{x \to a} p(x) = p(a)$ for each polynomial $p$. For example $\lim_{x \to 2} (x^2 + 3x) = 10$.
2. A quotient with $0/0$. For $\lim_{x \to 2} \dfrac{x^3 - 8}{x - 2}$ the quotient rule does not apply, because the bottom tends to 0. For $x \ne 2$ we can cancel: $\dfrac{x^3 - 8}{x - 2} = x^2 + 2x + 4$, and the limit of this polynomial is $4 + 4 + 4 = 12$. The cancelled form has the same values at all $x \ne 2$, so it has the same limit.
3. A root with $0/0$. For $x > -1$, $x \ne 0$, multiply the top and the bottom by $\sqrt{1 + x} + 1$:
$$ \frac{\sqrt{1 + x} - 1}{x} = \frac{(1 + x) - 1}{x\left(\sqrt{1 + x} + 1\right)} = \frac{1}{\sqrt{1 + x} + 1} . $$
The last form tends to $\tfrac12$, once we know that $\sqrt{1 + x} \to 1$ as $x \to 0$ (@ex:cont-sqrt below).
4. A limit at infinity. For $x \ne 0$,
$$ \frac{3x^2 + x}{x^2 + 5} = \frac{3 + 1/x}{1 + 5/x^2} , $$
and $1/x \to 0$ as $x \to \infty$. The rules give the limit $3/1 = 3$.
5. A squeeze. With the Dirichlet function $D$ of @ex:cont-sequential-no-limit, the function $x D(x)$ is $x$ at rational $x$ and 0 at irrational $x$. Since $-|x| \le x D(x) \le |x|$ and $|x| \to 0$ as $x \to 0$, @prop:cont-squeeze gives $\lim_{x \to 0} x D(x) = 0$, although $D$ itself has no limit at 0.
:::

A computer gives a different view of example 3. In `float64` arithmetic, the formula $(\sqrt{1 + x} - 1)/x$ gives $0.49999987\dots$ for $x = 10^{-6}$, but for $x = 10^{-12}$ it gives $0.50004\dots$, and for $x = 10^{-16}$ it gives 0. The cause is cancellation: $\sqrt{1 + x}$ and 1 agree in almost all their digits, and the subtraction leaves only rounding errors. The form $1/(\sqrt{1 + x} + 1)$ has no subtraction and gives $0.5$ to full precision. A limit is a statement about exact numbers, and @exr:cont-cancellation explores this further.

::: pitfall pit:cont-limit-rules-need-limits
The rules need the limits of the pieces to exist, and the quotient rule needs $M \ne 0$. The limit of a sum can exist when the pieces have no limits: with $H$ of @ex:cont-no-limit, neither $H(x)$ nor $1 - H(x)$ has a limit at 0, but their sum is 1. So from "$f + g$ has a limit" we can conclude nothing about $f$ and $g$. A quotient whose top and bottom both tend to 0 can have any limit, or none: compare $x/x$, $x^2/x$ and $x/x^2$ at 0.
:::

::: check chk:cont-limit-algebra
1. Find $\lim_{x \to -1} \dfrac{x^2 + 3x + 2}{x + 1}$ and $\lim_{x \to 3} \dfrac{x^2 + 1}{x - 1}$.
2. Find $\lim_{x \to \infty} \dfrac{2x^3 - x}{5x^3 + 4x^2}$ and $\lim_{x \to -\infty} \dfrac{x + 1}{x^2 + 1}$.
3. Give functions $f$ and $g$ with no limit at 0 such that $f(x) g(x)$ has a limit at 0.
:::
