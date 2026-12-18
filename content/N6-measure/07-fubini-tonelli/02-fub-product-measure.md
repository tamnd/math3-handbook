---
title: The product measure
---

The area of the crescent in @fig:fub-opening is the integral of the lengths of its vertical sections. For a general set $E \in \mathcal{A} \otimes \mathcal{B}$ we would like to define
$$ (\mu \otimes \nu)(E) = \int_X \nu(E_x) \, d\mu(x) . $$
Two questions come first. Is $x \mapsto \nu(E_x)$ measurable, so that the integral exists? Do the horizontal sections give the same number? For a rectangle both answers are easy: $\nu((A \times B)_x) = \nu(B) \mathbf{1}_A(x)$ and $\mu((A \times B)^y) = \mu(A) \mathbf{1}_B(y)$, and both integrals are $\mu(A) \nu(B)$. The π-λ theorem carries this from rectangles to all of $\mathcal{A} \otimes \mathcal{B}$, as long as the measures are σ-finite.

::: theorem thm:fub-product-measure (Product measure)
Let $\mu$ and $\nu$ be σ-finite, and let $E \in \mathcal{A} \otimes \mathcal{B}$. Then $x \mapsto \nu(E_x)$ is $\mathcal{A}$-measurable, $y \mapsto \mu(E^y)$ is $\mathcal{B}$-measurable, and
$$ \int_X \nu(E_x) \, d\mu(x) = \int_Y \mu(E^y) \, d\nu(y) . $$ {#eq:fub-cavalieri}
The common value $(\mu \otimes \nu)(E)$ is a measure on $\mathcal{A} \otimes \mathcal{B}$. It is the only measure with $(\mu \otimes \nu)(A \times B) = \mu(A) \nu(B)$ for all measurable rectangles.
:::

::: proof
Step 1: finite measures. Let $\mathcal{D}$ be the family of the sets $E \in \mathcal{A} \otimes \mathcal{B}$ for which both functions are measurable and @eq:fub-cavalieri holds. It contains the rectangles, which form a π-system. It is a Dynkin system (@def:salg-dynkin):

- $X \times Y$ is a rectangle;
- if $E \in \mathcal{D}$, then $\nu\big(((X \times Y) \setminus E)_x\big) = \nu(Y) - \nu(E_x)$, a difference of measurable functions with finite values. Both integrals for the complement are $\mu(X) \nu(Y)$ minus the integrals for $E$, so they are equal;
- if $E_1, E_2, \dots$ are disjoint and in $\mathcal{D}$, with union $E$, then the sections $(E_n)_x$ are disjoint, and $\nu(E_x) = \sum_n \nu((E_n)_x)$ is measurable. Integrate term by term (@prop:mct-series). The same holds for the horizontal sections.

By the π-λ theorem (@thm:salg-pi-lambda), $\mathcal{D} = \mathcal{A} \otimes \mathcal{B}$.

Step 2: σ-finite measures. Let $X_n \uparrow X$ and $Y_n \uparrow Y$ with finite measures, and put $\mu_n(A) = \mu(A \cap X_n)$ and $\nu_n(B) = \nu(B \cap Y_n)$. Step 1 holds for $\mu_n$ and $\nu_n$. As $n \to \infty$, $\nu_n(E_x)$ increases to $\nu(E_x)$ (@thm:salg-continuity), so $x \mapsto \nu(E_x)$ is measurable (@thm:mfn-limits). Also $\int g \, d\mu_n = \int g \mathbf{1}_{X_n} \, d\mu$ for $g \ge 0$, and @thm:mct-monotone, used on both sides, gives @eq:fub-cavalieri.

Step 3: a measure. Countable additivity is the computation of the third point of Step 1, now with $\mu$ and $\nu$ σ-finite. Uniqueness follows from @prop:salg-sigma-finite-uniqueness, with the π-system of rectangles and the rectangles $X_n \times Y_n$.
:::

::: definition def:fub-product-measure (Product measure)
For σ-finite $\mu$ and $\nu$, the measure $\mu \otimes \nu$ of @thm:fub-product-measure is the **product measure** of $\mu$ and $\nu$.
:::

## Examples

::: example ex:fub-product-examples
1. For counting measures on $\mathbb{N}$, the product is counting measure on $\mathbb{N} \times \mathbb{N}$, since both give the value $1$ to each point $\{(m, n)\} = \{m\} \times \{n\}$.
2. On $\mathbb{R}^2$ with the Borel sets, $m \otimes m = m_2$. Both measures give each box $(a, b] \times (c, d]$ its area. These boxes form a π-system that generates $\mathcal{B}(\mathbb{R}^2)$ by @prop:fub-borel-plane, so @prop:salg-sigma-finite-uniqueness applies with the squares $(-n, n]^2$. So the area of the crescent in @fig:fub-opening is $\int m(E_x) \, dx$.
3. Let $\mu$ be a probability on $\mathbb{R}$ and $\nu = \delta_0$. For each Borel set $E$, $(\mu \otimes \delta_0)(E) = \int \delta_0(E_x) \, d\mu(x) = \mu(\{x : (x, 0) \in E\})$. So the product carries $\mu$ onto the $x$ axis.
:::

On the Lebesgue sets the story has one more step. Let $V$ be a Vitali set (@def:riem-vitali-set). The set $E = \{0\} \times V$ lies in $\{0\} \times \mathbb{R}$, which has $m \otimes m$-measure $0$. But $E_0 = V$ is not measurable, so by @prop:fub-sections $E$ is not in $\mathcal{L} \otimes \mathcal{L}$. So $m \otimes m$ on $\mathcal{L} \otimes \mathcal{L}$ is not complete. Its completion is Lebesgue measure $m_2$ on the Lebesgue sets of $\mathbb{R}^2$ (@exr:fub-lebesgue-completion).

::: check chk:fub-product-measure
1. Find $(\mu \otimes \nu)(\{(1, 2), (2, 1), (2, 2)\})$ for $\mu = \nu = \frac12(\delta_1 + \delta_2)$.
2. In Step 1 of the proof, where do we use that $\nu$ is finite?
3. Use @eq:fub-cavalieri to find $m_2$ of the triangle $\{0 \le y \le x \le 1\}$ in two ways.
:::
