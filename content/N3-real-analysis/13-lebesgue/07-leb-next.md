---
title: What comes next
---

The integral of @sec:leb-riesz-integral extends the Riemann integral. It earns its place through its limit theorems, which this section states without proof. The proofs use the two lemmas of @thm:leb-monotone-lemmas once more, now for upper functions in place of step functions. They belong to the volume N6 on measure and integration, which builds the same integral from a measure.

## Limits under the integral sign

::: theorem thm:leb-monotone-convergence (Monotone convergence)
Let $f_1 \le f_2 \le \dots$ almost everywhere be Lebesgue integrable functions on $[a, b]$ with bounded integrals. Then $(f_n(x))$ converges for almost every $x$ to a Lebesgue integrable function $f$, and
$$ \int_a^b f = \lim_{n \to \infty} \int_a^b f_n . $$
:::

::: theorem thm:leb-dominated-convergence (Dominated convergence)
Let $f_n$ be Lebesgue integrable functions on $[a, b]$ with $f_n \to f$ almost everywhere. Suppose that there is a Lebesgue integrable function $g$ with $|f_n| \le g$ almost everywhere for all $n$. Then $f$ is Lebesgue integrable, and
$$ \int_a^b f = \lim_{n \to \infty} \int_a^b f_n . $$
:::

::: lean thm:leb-dominated-convergence
:::

For the Riemann integral, Chapter 7 exchanged the limit and the integral under uniform convergence (@prop:nsp-integral-limit). The Lebesgue integral needs only convergence almost everywhere and a bound. For example, $\mathbf 1_{S_k}$ decreases to $\mathbf 1_S$, all are bounded by $1$, and the integrals $\frac12 + 2^{-k-1}$ tend to $\frac12 = \int_0^1 \mathbf 1_S$. The bound $g$ cannot be dropped: the functions $f_n = n \mathbf 1_{(0, 1/n)}$ tend to $0$ at each point of $[0, 1]$, but $\int_0^1 f_n = 1$ for all $n$.

## Completeness

For Lebesgue integrable functions, $d_1(f, g) = \int_a^b |f - g|$ is defined, and as in @sec:leb-almost-everywhere it is a metric on the classes of functions that are equal almost everywhere. The space of these classes is written $L^1[a, b]$.

::: theorem thm:leb-l1-complete (The space $L^1$ is complete)
The space $L^1[a, b]$ with the metric $d_1$ is complete, and the classes of the step functions are dense in it. So $L^1[a, b]$ is a completion of the step functions with the distance $d_1$.
:::

::: lean thm:leb-l1-complete
:::

This answers @prop:leb-l1-not-complete. The Cauchy sequence $(\mathbf 1_{S_k})$ has the limit $\mathbf 1_S$ in $L^1[0, 1]$. By @thm:cmpl-completion-exists, any two completions of a metric space are isometric. So the Lebesgue integrable functions, up to equality almost everywhere, are the abstract completion of the step functions, with the integral extended by continuity. The Riemann integrable functions lie between the two, and they are not complete. @exr:leb-l1-complete outlines a proof of @thm:leb-l1-complete with @thm:leb-monotone-convergence.

## Measure

For a set $A \subseteq [a, b]$ whose indicator function is Lebesgue integrable, the number
$$ \lambda(A) = \int_a^b \mathbf 1_A $$
is the Lebesgue measure of $A$. An interval gets its length, a set of measure zero gets $0$, and the fat Cantor set gets $\frac12$. The measure is countably additive: if $A_1, A_2, \dots$ are disjoint, then $\lambda(\bigcup_n A_n) = \sum_n \lambda(A_n)$, by @thm:leb-monotone-convergence applied to the partial sums of the indicators.

With the measure, the integral can be computed by slicing the range instead of the domain. Lebesgue described his integral in this way. Choose levels $y_0 < y_1 < \dots < y_m$ that span the values of $f$, and form the sum
$$ \sum_{i = 1}^{m} y_{i-1} \, \lambda \big( \{ x : y_{i-1} \le f(x) < y_i \} \big) . $$
For a bounded $f$ whose level sets have a measure, these sums tend to $\int_a^b f$ as the largest gap $y_i - y_{i-1}$ tends to $0$. @fig:leb-slicing compares the two ways of slicing. The volume N6 starts from the measure. It defines measurable sets and functions, and it integrates against measures other than length, such as the Lebesgue-Stieltjes measures of the integrators of Chapter 12. Probability with densities, in the volume P1, uses the same integral.

::: figure fig:leb-slicing {fig=n3-leb-slicing width=0.9}
(a) The Riemann integral cuts the domain into pieces and uses a value of $f$ on each piece. (b) The Lebesgue integral cuts the range at the levels $y_i$ and measures the set of points where $y_{i-1} \le f < y_i$. The bars over this set have the height $y_{i-1}$. Between the two highest levels the set is a union of two intervals, marked on the axis.
:::

@fig:leb-integrable-classes places the examples of the chapter in the classes of functions met so far.

::: figure fig:leb-integrable-classes {fig=n3-leb-integrable-classes width=0.75}
The classes of functions on $[0, 1]$: the continuous functions, inside the Riemann integrable functions, inside the Lebesgue integrable functions. Thomae's function and the step functions are Riemann integrable and not continuous. The indicator of the fat Cantor set, Dirichlet's function and $x^{-1/2}$ are Lebesgue integrable and not Riemann integrable. The function $1/x$, with the value $0$ at $0$, is not Lebesgue integrable.
:::

::: check chk:leb-next
1. Use @thm:leb-dominated-convergence to find $\lim_{n \to \infty} \int_0^1 x^n \, dx$ without computing the integral.
2. Why does the sequence $f_n = n \mathbf 1_{(0, 1/n)}$ have no integrable function $g$ with $|f_n| \le g$ for all $n$?
3. What is $\lambda$ of the set of irrationals in $[0, 1]$?
:::
