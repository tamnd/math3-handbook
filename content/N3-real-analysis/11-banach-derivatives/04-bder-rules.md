---
title: The chain rule and the mean value inequality
---

The rules of the calculus carry over to maps between normed spaces with the same proofs as in N1. The mean value theorem is the exception. Its equality form fails for maps into the plane, and an inequality takes its place.

## The chain rule

::: theorem thm:bder-chain-rule (Chain rule)
Let $U \subseteq X$ and $V \subseteq Y$ be open, and let $f \colon U \to Y$ and $g \colon V \to Z$ with $f(U) \subseteq V$. Let $f$ be differentiable at $a$, and let $g$ be differentiable at $b = f(a)$. Then $g \circ f$ is differentiable at $a$, and
$$ D(g \circ f)(a) = Dg(b) \, Df(a) . $$ {#eq:bder-chain-rule}
:::

::: proof
Let $A = Df(a)$ and $B = Dg(b)$, and let $r_f$ and $r_g$ be the remainders of $f$ at $a$ and of $g$ at $b$. For small $h$ put $k = f(a + h) - f(a) = A h + r_f(h)$. Then
$$ g(f(a + h)) - g(f(a)) - B A h = B \, r_f(h) + r_g(k) . $$
The first term has norm at most $\lVert B \rVert \, \lVert r_f(h) \rVert$, which is $o(\lVert h \rVert)$. For the second term, choose $\eta > 0$ with $\lVert r_f(h) \rVert \le \lVert h \rVert$ for $\lVert h \rVert < \eta$. Then $\lVert k \rVert \le (\lVert A \rVert + 1) \lVert h \rVert$. Let $\varepsilon > 0$, and choose $\delta > 0$ with $\lVert r_g(k) \rVert \le \varepsilon \lVert k \rVert$ for $\lVert k \rVert < \delta$. For $\lVert h \rVert < \min(\eta, \delta / (\lVert A \rVert + 1))$ we get $\lVert r_g(k) \rVert \le \varepsilon (\lVert A \rVert + 1) \lVert h \rVert$. So the second term is $o(\lVert h \rVert)$ too, and $BA$ is a bounded linear map by @thm:nsp-bounded-continuous.
:::

::: lean thm:bder-chain-rule
:::

In words, the derivative of a composition is the composition of the derivatives. For $X = Y = Z = \mathbb{R}$ this is the chain rule of N1 (@thm:chain-rule). For $f$ from $\mathbb{R}$, $Df(a) h = h f'(a)$, where $f'(a) \in Y$ is the velocity of the curve $f$.

Sums and multiples of differentiable maps are differentiable, with $D(f + g) = Df + Dg$ and $D(c f) = c \, Df$, since the remainders add. A map $x \mapsto (f(x), g(x))$ into $Y_1 \times Y_2$ with the max norm is differentiable at $a$ exactly when $f$ and $g$ are, and its derivative is $h \mapsto (Df(a) h, Dg(a) h)$. With @eq:bder-bilinear and the chain rule this gives the product rule.

::: corollary cor:bder-product-rule (Product rule)
Let $b \colon Y_1 \times Y_2 \to Z$ be a bounded bilinear map, and let $f \colon U \to Y_1$ and $g \colon U \to Y_2$ be differentiable at $a$. Then $p(x) = b(f(x), g(x))$ is differentiable at $a$, and
$$ Dp(a) h = b(Df(a) h, g(a)) + b(f(a), Dg(a) h) . $$
:::

::: lean cor:bder-product-rule
:::

The product rule covers the products of real functions, the dot product of two curves in $\mathbb{R}^n$, and the product of two maps with values in $L(X)$.

## The mean value inequality

For a differentiable $f \colon [a, b] \to \mathbb{R}$ the mean value theorem gives $f(b) - f(a) = f'(\xi)(b - a)$ for some $\xi$ (@thm:mean-value). For curves in the plane this fails. @fig:bder-mean-value shows the circle $f(t) = (\cos t, \sin t)$ on $[0, 2\pi]$: here $f(2\pi) - f(0) = 0$, but the velocity $f'(t)$ has length $1$ for all $t$. What survives is an inequality.

::: figure fig:bder-mean-value {fig=n3-bder-mean-value width=0.85}
(a) The unit circle $f(t) = (\cos t, \sin t)$, $0 \le t \le 2\pi$, with velocity arrows. The curve returns to its start, and no velocity is zero. (b) The quarter circle on $[0, \pi/2]$. The chord $f(\pi/2) - f(0)$ has length $\sqrt2$, and the vector $\frac{\pi}{2} f'(\pi/4)$ has the same direction and length $\pi/2$. The chord is not of the form $\frac{\pi}{2} f'(\xi)$, but its length is at most $\frac{\pi}{2} \max |f'|$.
:::

::: lemma lem:bder-mean-value-curve (Mean value inequality for curves)
Let $\varphi \colon [0, 1] \to Y$ be continuous and differentiable at each point of $(0, 1)$, with $\lVert \varphi'(t) \rVert \le M$ there. Then $\lVert \varphi(1) - \varphi(0) \rVert \le M$.
:::

::: proof
Let $\varepsilon > 0$, and let $T$ be the set of $t \in [0, 1]$ with
$$ \lVert \varphi(s) - \varphi(0) \rVert \le (M + \varepsilon) s + \varepsilon \qquad \text{for all } s \in [0, t] . $$
The set $T$ is an interval that contains $0$. Let $c = \sup T$. Each inequality holds at $s = c$ by continuity, so $c \in T$. By continuity at $0$, $T$ contains a small interval $[0, \eta]$, so $c > 0$. Suppose that $c < 1$. Then $\varphi$ is differentiable at $c$, and for $s > c$ near $c$,
$$ \lVert \varphi(s) - \varphi(c) \rVert \le \lVert \varphi'(c) \rVert (s - c) + \varepsilon (s - c) \le (M + \varepsilon)(s - c) . $$
With $c \in T$ this gives $\lVert \varphi(s) - \varphi(0) \rVert \le (M + \varepsilon) s + \varepsilon$ for these $s$. So $T$ contains points larger than $c$, which is a contradiction. Hence $c = 1$, and $\lVert \varphi(1) - \varphi(0) \rVert \le M + 2 \varepsilon$. Let $\varepsilon \to 0$.
:::

::: lean lem:bder-mean-value-curve
:::

The proof does not use a point $\xi$, so it works in any normed space. The [segment]{.idx} from $a$ to $b$ in $X$ is the set $[a, b] = \{ a + t (b - a) : 0 \le t \le 1 \}$.

::: theorem thm:bder-mean-value (Mean value inequality)
Let $U \subseteq X$ be open, let $f \colon U \to Y$ be differentiable, and let the segment $[a, b]$ lie in $U$. Then
$$ \lVert f(b) - f(a) \rVert \le \sup_{x \in [a, b]} \lVert Df(x) \rVert \; \lVert b - a \rVert . $$
More generally, for each $T \in L(X, Y)$,
$$ \lVert f(b) - f(a) - T (b - a) \rVert \le \sup_{x \in [a, b]} \lVert Df(x) - T \rVert \; \lVert b - a \rVert . $$ {#eq:bder-mean-value}
:::

::: proof
The first form is the case $T = 0$ of the second. Let $g(x) = f(x) - T x$, so $Dg(x) = Df(x) - T$, and let $M$ be the supremum in @eq:bder-mean-value. Put $\varphi(t) = g(a + t(b - a))$ for $t \in [0, 1]$. The map $t \mapsto a + t(b - a)$ has the derivative $s \mapsto s (b - a)$, so by the chain rule $\varphi'(t) = Dg(a + t(b - a))(b - a)$, and $\lVert \varphi'(t) \rVert \le M \lVert b - a \rVert$. The map $\varphi$ is continuous by @prop:bder-unique. @lem:bder-mean-value-curve gives $\lVert g(b) - g(a) \rVert \le M \lVert b - a \rVert$, which is @eq:bder-mean-value.
:::

::: lean thm:bder-mean-value
:::

The second form is the one we use most. It says that $f$ is close to its linear part $T$ on a set where $Df$ is close to $T$. A set $C$ is [convex]{.idx} when it contains the segment between any two of its points. On a convex open set with $\lVert Df \rVert \le M$, the map $f$ is Lipschitz with constant $M$. Balls are convex, so a map whose derivative is bounded near each point is locally Lipschitz.

## Zero derivative

The mean value inequality and connectedness together give the following result, which Chapter 6 announced.

::: proposition prop:bder-zero-derivative (Zero derivative)
Let $U \subseteq X$ be open and connected, and let $f \colon U \to Y$ be differentiable with $Df(x) = 0$ for each $x \in U$. Then $f$ is constant on $U$.
:::

::: proof
Let $x \in U$, and let $B(x, r) \subseteq U$. The ball is convex, so @thm:bder-mean-value with the bound $0$ shows that $f$ is constant on $B(x, r)$. Fix $x_0 \in U$, and let $A = \{ x \in U : f(x) = f(x_0) \}$. Each point of $A$ has a ball in $A$, and each point of $U \setminus A$ has a ball in $U \setminus A$. So $A$ and $U \setminus A$ are open, and $A$ contains $x_0$. Since $U$ is connected (@def:mcon-connected), $U \setminus A$ is empty, and $f = f(x_0)$ on $U$.
:::

::: lean prop:bder-zero-derivative
:::

The proof is part 1 of @exr:mcon-discrete-values for locally constant functions. The set $U$ must be connected: on the union of two disjoint balls a function with two values has zero derivative.

::: check chk:bder-rules
1. Let $\gamma \colon \mathbb{R} \to \mathbb{R}^n$ be differentiable with $|\gamma(t)| = 1$ for all $t$. Use the product rule to show that $\gamma(t) \cdot \gamma'(t) = 0$.
2. Let $f(A) = A^3$ on $L(X)$. Compute $Df(A) H$.
3. Let $f \colon U \to Y$ have $\lVert Df(x) \rVert \le 2$ on the open ball $U = B(0, 1)$. Show that $\lVert f(x) - f(0) \rVert \le 2$ for $x \in U$.
:::
