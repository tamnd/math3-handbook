---
title: The regularizer
---

Now $a$ and $b$ are functions. We write $a$ also for the operator $\varphi \mapsto a\varphi$. The proof of @thm:siec-constant multiplies $aI + bS$ by $aI - bS$. The product contains $Sa$, and this is not $aS$. The difference is the *commutator*
$$ [a, S] = aS - Sa , \qquad \big( [a, S]\varphi \big)(t) = \frac{1}{\pi i} \operatorname{PV} \int_\Gamma \frac{a(t) - a(\tau)}{\tau - t} \, \varphi(\tau) \, d\tau . $$ {#eq:siec-commutator}
In the numerator there is a zero at the point where the denominator has one. So the commutator is a much better operator than $S$ (@fig:siec-commutator).

::: lemma lem:siec-commutator (The commutator is compact) {lean="none: rests on the operator S, which is not in Mathlib"}
Let $a$ be a continuous function on $\Gamma$. Then $[a, S]$ is a compact operator on $L^2(\Gamma)$. If $a$ is a Lipschitz function, then
$$ \big( [a, S]\varphi \big)(t) = \int_\Gamma \frac{a(t) - a(\tau)}{\pi i \, (\tau - t)} \, \varphi(\tau) \, d\tau $$ {#eq:siec-commutator-kernel}
with a bounded kernel.
:::

::: proof
We start with Lipschitz functions, where the kernel is bounded, and approximate the others.

*Lipschitz functions.* Let $|a(t) - a(\tau)| \le L|t - \tau|$. The kernel $c(t, \tau)$ in @eq:siec-commutator-kernel is continuous for $t \ne \tau$, and $|c| \le \frac L\pi$. With the arc length $|d\tau|$ we have $d\tau = \theta(\tau) |d\tau|$, where $\theta$ is the unit tangent vector, a continuous function. So $c(t, \tau) \, \theta(\tau)$ is a kernel with a weak singularity on $\Gamma$ in the sense of @def:fdet-weak, with $d = 1$ and the exponent 0. By @thm:fdet-weak-compact it gives a compact operator $C_a$ on $L^2(\Gamma)$. For $\varphi \in C^{1/2}(\Gamma)$ also $a\varphi \in C^{1/2}(\Gamma)$. Both principal values in $aS\varphi - S(a\varphi)$ exist (@prop:plem-principal-value), and their difference is @eq:siec-commutator, where the integrand is bounded. So $[a, S]\varphi = C_a\varphi$ on a dense subspace of $L^2(\Gamma)$. Both operators are bounded on $L^2(\Gamma)$, so they are equal.

*Continuous functions.* The function $s \mapsto a(\gamma(s))$ is continuous with the period $2\pi$. By Fejér's theorem (@thm:fejr-fejer) there are trigonometric polynomials $p_n$ that converge to it uniformly. Let $a_n(\gamma(s)) = p_n(s)$. These are Lipschitz functions on $\Gamma$ by @lem:plem-chord-arc. The multiplication by $a - a_n$ has the norm at most $\sup|a - a_n|$ on $L^2(\Gamma)$. So
$$ \lVert [a, S] - [a_n, S] \rVert = \lVert (a - a_n)S - S(a - a_n) \rVert \le 2 \lVert S \rVert \sup_\Gamma |a - a_n| \to 0 . $$ {#eq:siec-commutator-limit}
The operators $[a_n, S]$ are compact, and a limit of compact operators in the norm is compact (@prop:fred-ideal).
:::

::: figure fig:siec-commutator {fig=n24-siec-commutator width=0.95}
The size of two kernels on the unit circle, over $s$ and $\sigma$ in $[-\pi, \pi]$. Left: the kernel of $S$, which is not bounded at the diagonal $\sigma = s$. Two corners are also dark, because $s$ and $s + 2\pi$ are the same point of the circle. Right: the kernel of $aS - Sa$ for the function $a(e^{is}) = \frac{|s|}{\pi}$, which is bounded by $\frac{1}{2\pi}$. Dark means large, and both pictures have the same scale.
:::

## Dividing up to a compact operator

::: definition def:siec-regularizer (Regularizer) {lean="none: Mathlib has the Fredholm property by a quasi-inverse, but no name for the operator B"}
Let $A$ be a bounded operator on a Banach space $X$. A bounded operator $B$ on $X$ is a **regularizer of an operator** $A$ if $BA - I$ and $AB - I$ are compact.
:::

An operator with a regularizer is a Fredholm operator. Indeed, let $BA = I + K_1$ and $AB = I + K_2$. The null space of $A$ is contained in the null space of $I + K_1$, which has finite dimension by @thm:fred-riesz. The range of $A$ contains the range of $I + K_2$, which has finite codimension by @prop:fred-solvability. Conversely, each Fredholm operator has a regularizer, as we saw after @thm:fred-index-stable. So a regularizer replaces the inverse, and two operators that differ by a compact one have the same regularizers.

For the equation @eq:siec-equation let $K$ be the operator $(K\varphi)(t) = \int_\Gamma k(t, \tau) \varphi(\tau) \, d\tau$, where $k$ is a kernel with a weak singularity (@def:fdet-weak with $d = 1$). As in the last proof $k(t, \tau) \, \theta(\tau)$ is also such a kernel, so $K$ is compact on $L^2(\Gamma)$ by @thm:fdet-weak-compact.

The index of a Fredholm operator is the dimension of its null space minus the codimension of its range (@def:fred-index).

::: theorem thm:siec-fredholm (The regularizer of a singular equation) {lean="none: rests on the operator S, which is not in Mathlib"}
Let $a$ and $b$ be continuous functions on $\Gamma$ with $a(t)^2 \ne b(t)^2$ for all $t \in \Gamma$, and let $k$ be a kernel with a weak singularity. Then the operator
$$ A = aI + bS + K $$ {#eq:siec-operator}
on $L^2(\Gamma)$ has the regularizer
$$ B = \frac{1}{a^2 - b^2} \, (aI - bS) . $$ {#eq:siec-regularizer}
So $A$ is a Fredholm operator. Its null space has finite dimension, and its range is closed and has finite codimension. The index of $A$ does not depend on $K$.
:::

::: proof
The plan is to multiply out, and to move each function to the left of $S$. Each such step costs a commutator. The function $e = \frac{1}{a^2 - b^2}$ is continuous, because $a^2 - b^2$ is continuous and has no zero. We use $Sa = aS - [a, S]$, $Sb = bS - [b, S]$ and $S^2 = I$.

*The product $BA$.*
$$ \begin{aligned} (aI - bS)(aI + bS) &= a^2 I + abS - bSa - bSbS \\ &= a^2 I + abS - abS + b[a, S] - b^2 S^2 + b[b, S]S \\ &= (a^2 - b^2) I + b \big( [a, S] + [b, S]S \big) . \end{aligned} $$
After multiplication by $e$ and with $K$ this is
$$ BA - I = eb \big( [a, S] + [b, S]S \big) + BK . $$ {#eq:siec-ba}

*The product $AB$.* The same computation with $-b$ in place of $b$ gives
$$ (aI + bS)(aI - bS) = (a^2 - b^2)I + b \big( -[a, S] + [b, S]S \big) . $$
Here the function $e$ stands between the two factors. We have $(aI + bS)e = e(aI + bS) - b[e, S]$. So
$$ AB - I = eb \big( -[a, S] + [b, S]S \big) - b[e, S](aI - bS) + KB . $$ {#eq:siec-ab}

By @lem:siec-commutator and @prop:fred-ideal all terms on the right sides of @eq:siec-ba and @eq:siec-ab are compact. So $B$ is a regularizer, and $A$ is a Fredholm operator. A range of finite codimension is closed (@lem:fred-closed-range). The operator $K$ is compact, so $aI + bS$ and $A$ have the same index by @thm:fred-index-stable.
:::

For constants $a$ and $b$ all commutators are 0, and with $K = 0$ we get back $BA = AB = I$. In general a compact part is left (@fig:siec-regularizer).

::: figure fig:siec-regularizer {fig=n24-siec-regularizer width=0.72}
The operator $A$ and its regularizer $B$. The way there and back is not the identity: a compact part $K_1$ is left.
:::

The equation $A\varphi = f$ now gives an equation of the second kind with a compact operator,
$$ \varphi + K_1\varphi = Bf , \qquad K_1 = BA - I . $$ {#eq:siec-second-kind}
This is the main use of the method: each solution of the singular equation solves an equation of Fredholm's type.

::: example ex:siec-regularizer (Linear coefficients on the circle)
Let $\Gamma$ be the unit circle, $a(t) = 1 + t$ and $b(t) = 1 - t$. Then $a + b = 2$ and $a - b = 2t$, so $a^2 - b^2 = 4t$ has no zero on $\Gamma$. We compute the commutator with $t$ on the powers $\tau^n$ by @eq:plem-circle. For $n \ge 0$ and for $n \le -2$ the functions $\tau^n$ and $\tau^{n+1}$ belong to the same sign, and $[t, S]\tau^n = 0$. For $n = -1$ we get $t \cdot \big( -\frac1t \big) - S1 = -2$. So
$$ [t, S]\varphi = -2\varphi_{-1} , $$ {#eq:siec-commutator-t}
where $\varphi_n$ is the coefficient of $t^n$ in the Fourier series $\varphi = \sum_n \varphi_n t^n$. The commutator has rank 1. Here $[a, S]\varphi = -2\varphi_{-1}$ and $[b, S]\varphi = 2\varphi_{-1}$. Since $(S\varphi)_{-1} = -\varphi_{-1}$, @eq:siec-ba gives
$$ BA\varphi = \varphi + \frac{1 - t}{4t} \, (-2\varphi_{-1} - 2\varphi_{-1}) = \varphi + \varphi_{-1} \Big( 1 - \frac1t \Big) . $$ {#eq:siec-ba-example}
So $A\varphi = 0$ is possible only for multiples of $1 - \frac1t$. In the next section we see that $1 - \frac1t$ is a solution.
:::

::: pitfall pit:siec-back (The way back)
Each solution of $A\varphi = f$ solves @eq:siec-second-kind, but the converse can be false. Take $b(t) = t - 1$ in place of $1 - t$ in the example, so $A = (1 + t)I - (1 - t)S$. The same computation gives $BA\varphi = \varphi$ for all $\varphi$. So for $f = 1$ the equation $BA\varphi = Bf$ has the only solution
$$ \varphi = Bf = \frac{1}{4t} \big( (1 + t) + (1 - t)S \big) 1 = \frac{1}{2t} . $$
But $A \big( \frac{1}{2t} \big) = \frac{1 + t}{2t} + \frac{1 - t}{2t} = \frac1t \ne 1$. The equation $A\varphi = 1$ has no solution. The regularizer $B$ has a null space, and the multiplication by $B$ has lost a part of the equation.
:::

The theorem does not give the dimension of the null space or of the quotient by the range. It only says that both are finite. The next section shows which conditions $f$ must satisfy.

::: check chk:siec-regularizer
1. What is $[a, S]$ if $a$ is a constant?
2. Let $a = 0$ and $b(t) = t$ on the unit circle. Which $B$ does @thm:siec-fredholm give for $A = bS$, and what is $BA$?
3. Where does the proof of @thm:siec-fredholm use that $a^2 - b^2$ has no zero?
:::
