---
title: Bump functions
---

Chapter 2 built one function on a manifold that is $1$ near a point and $0$ far from it (@lem:tgt-bump). This chapter needs many such functions, with control over where they are $1$ and where they are $0$. This section collects the functions of one variable from which all of them are made, and the bump functions on $\mathbb{R}^n$.

## A function that is flat at 0

Let
$$ g(t) = \begin{cases} e^{-1/t} , & t > 0 , \\ 0 , & t \le 0 . \end{cases} $$ {#eq:pou-flat}
For $t > 0$ the function $g$ is positive and smooth, and $g(t) \to 1$ as $t \to \infty$. For $t \le 0$ it is $0$. The question is what happens at $t = 0$, where the two formulas meet. N1 answered it for the function $e^{-1/x^2}$ (@ex:tay-flat), and the proof works here with small changes.

::: lemma lem:pou-flat (A smooth function with all derivatives 0 at 0)
The function $g$ of @eq:pou-flat is smooth on $\mathbb{R}$, and $g^{(k)}(0) = 0$ for all $k \ge 0$. For $t > 0$,
$$ g^{(k)}(t) = p_k(1/t) \, e^{-1/t} , $$
where $p_0 = 1$ and $p_{k+1}(s) = s^2 \big( p_k(s) - p_k'(s) \big)$. Each $p_k$ is a polynomial of degree $2k$.
:::

::: proof
Write $s = 1/t$ for $t > 0$, so that $ds/dt = -s^2$. If $g^{(k)}(t) = p_k(s) e^{-s}$, then the chain rule gives
$$ g^{(k+1)}(t) = -s^2 \big( p_k'(s) - p_k(s) \big) e^{-s} = p_{k+1}(s) \, e^{-s} . $$
This proves the formula for $t > 0$ by induction, and the degree of $p_{k+1}$ is $2 + \deg p_k$. For $t < 0$ all derivatives are $0$.

At $t = 0$ we show by induction that $g^{(k)}(0) = 0$. For $k = 0$ this is the definition. Suppose that $g^{(k)}(0) = 0$. The left difference quotient $\big( g^{(k)}(t) - g^{(k)}(0) \big)/t$ is $0$ for $t < 0$. The right one is
$$ \frac{g^{(k)}(t)}{t} = s \, p_k(s) \, e^{-s} \longrightarrow 0 \qquad (t \to 0^+, \ s \to \infty) , $$
since $e^{s}$ grows faster than each polynomial in $s$. So $g^{(k+1)}(0) = 0$. The same limit shows that $g^{(k+1)}(t) \to 0$ as $t \to 0^+$, so each derivative is continuous at $0$.
:::

::: lean lem:pou-flat
:::

The first polynomials are $p_1(s) = s^2$ and $p_2(s) = s^4 - 2s^3$. So $g'(t) = e^{-1/t}/t^2$ and $g''(t) = (1 - 2t) e^{-1/t}/t^4$ for $t > 0$. @fig:pou-bump (a) draws $g$, $g'$ and $g''$. All three leave the axis at $0$ so slowly that no derivative can see the corner.

The Taylor series of $g$ at $0$ is $0$, and $g$ is not $0$ for $t > 0$. So $g$ is smooth but not analytic at $0$. This is not a defect. An analytic function on an interval that vanishes on a smaller open interval vanishes on the whole interval. So an analytic function can never be $1$ near one point and $0$ near another, and bump functions must be smooth functions that are not analytic. This is the main reason why the theory of smooth manifolds uses smooth functions and not analytic ones.

## A smooth step

From $g$ we build a smooth function that climbs from $0$ to $1$ on $[0, 1]$ and is constant elsewhere.

::: lemma lem:pou-step (A smooth step)
Let
$$ h(t) = \frac{g(t)}{g(t) + g(1 - t)} . $$ {#eq:pou-step}
Then $h$ is smooth on $\mathbb{R}$, $h(t) = 0$ for $t \le 0$, $h(t) = 1$ for $t \ge 1$, and $0 < h(t) < 1$ for $0 < t < 1$. Moreover $h(t) + h(1 - t) = 1$ for all $t$, and $h$ is increasing.
:::

::: proof
The denominator is positive at each $t$: for $t > 0$ the term $g(t)$ is positive, and for $t \le 0$ the term $g(1 - t)$ is positive. So $h$ is a quotient of smooth functions with a denominator that is never $0$, and it is smooth. For $t \le 0$ the numerator is $0$. For $t \ge 1$, $g(1 - t) = 0$ and $h(t) = 1$. For $0 < t < 1$ both terms are positive, so $0 < h(t) < 1$. The sum $h(t) + h(1 - t)$ has the numerator $g(t) + g(1 - t)$, equal to the denominator. Finally, $1/h(t) = 1 + g(1 - t)/g(t)$ for $0 < t < 1$, and $g(1 - t)/g(t) = \exp\big( 1/t - 1/(1 - t) \big)$ decreases as $t$ increases.
:::

::: lean lem:pou-step
:::

@fig:pou-bump (b) draws $h$ and its derivative. The derivative is a smooth function that is positive on $(0, 1)$ and $0$ elsewhere, with all its derivatives $0$ at $0$ and at $1$.

## Bump functions on Euclidean space

For $0 < r < R$, let
$$ b_{r,R}(\mathbf{x}) = h\Big( \frac{R^2 - \lVert \mathbf{x} \rVert^2}{R^2 - r^2} \Big) , \qquad \mathbf{x} \in \mathbb{R}^n . $$ {#eq:pou-bump-rn}
This is the function of the proof of @lem:tgt-bump, with $R = 2r$. It is smooth, as a composite of $h$ and a polynomial. The argument of $h$ is at least $1$ when $\lVert \mathbf{x} \rVert \le r$ and at most $0$ when $\lVert \mathbf{x} \rVert \ge R$. So $b_{r,R} = 1$ on the closed ball $\bar{B}_r$ and $b_{r,R} = 0$ outside the open ball $B_R$, and $0 \le b_{r,R} \le 1$ everywhere. @fig:pou-bump (c) draws $b_{1,2}$ on $\mathbb{R}^2$.

::: figure fig:pou-bump {fig=g4-pou-bump width=1.0}
(a) The flat function $g(t) = e^{-1/t}$ of @eq:pou-flat with its first two derivatives $g'$ and $g''$, all $0$ for $t \le 0$. (b) The smooth step $h$ of @eq:pou-step and its derivative $h'$. (c) The bump function $b_{1,2}$ of @eq:pou-bump-rn on $\mathbb{R}^2$, equal to $1$ on the disc of radius $1$ and $0$ outside the disc of radius $2$.
:::

A translate $b_{r,R}(\mathbf{x} - \mathbf{a})$ is $1$ on $\bar{B}_r(\mathbf{a})$ and $0$ outside $B_R(\mathbf{a})$. The support of $b_{r,R}$, the closure of the set where it is not $0$ (@def:ury-support), is the closed ball $\bar{B}_R$. With these functions we can name the general object.

::: definition def:pou-bump (Bump function)
Let $M$ be a smooth manifold, let $A \subseteq M$ be a closed set, and let $U \supseteq A$ be open. A **bump function** for $A$ supported in $U$ is a smooth function $\psi \colon M \to [0, 1]$ with $\psi = 1$ on $A$ and $\operatorname{supp} \psi \subseteq U$.
:::

::: lean def:pou-bump
:::

So $b_{r,R}$ is a bump function for $\bar{B}_r$ supported in each open set that contains $\bar{B}_R$, for instance in $B_{R'}$ with $R' > R$. The function of @lem:tgt-bump is a bump function for a closed neighbourhood of a point, supported in a given open neighbourhood $W$. On a manifold, bumps for points come from bumps on $\mathbb{R}^n$ by a chart. Bumps for arbitrary closed sets need many charts at once, and @prop:pou-cutoff builds them with a partition of unity.

The support matters for the proof that such functions are smooth on all of $M$. A function $\psi$ that is smooth on an open set $U$ and $0$ outside a closed set $K \subseteq U$ is smooth on $M$: the open sets $U$ and $M \setminus K$ cover $M$. The function $\psi$ is smooth on each of them. The proof of @lem:tgt-bump used this with $K$ compact, so that $K$ is closed because $M$ is Hausdorff. We use it many times below and call it the gluing rule for supports.

::: check chk:pou-bumps
1. Compute $p_3$, and check that $\deg p_3 = 6$.
2. Show that $t \mapsto h(2t + 1) \, h(1 - 2t)$ is a smooth function on $\mathbb{R}$ that is $1$ at $t = 0$ and $0$ outside $(-1/2, 1/2)$. Where is it equal to $1$?
3. Why is $\lVert \mathbf{x} \rVert \mapsto h(2 - \lVert \mathbf{x} \rVert)$ smooth on $\mathbb{R}^n$, although $\lVert \mathbf{x} \rVert$ is not smooth at $\mathbf{0}$?
:::
