---
title: Valuations
---

## From sizes to orders

Let $K$ be a nonarchimedean valued field. The orders of @sec:labs-opening add up where sizes multiply. We go back to them with a logarithm. We fix a number $c > 1$ and set
$$ v(x) = -\log_c \lvert x \rvert \quad (x \neq 0), \qquad v(0) = \infty , \qquad \text{so} \quad \lvert x \rvert = c^{-v(x)} . $$ {#eq:labs-valuation}
The rules for $\lvert x \rvert$ become
$$ v(xy) = v(x) + v(y) , \qquad v(x + y) \geq \min(v(x), v(y)) , $$ {#eq:labs-valuation-rules}
with equality in the second rule if $v(x) \neq v(y)$. So $v$ is a valuation in the sense of @def:dede-valuation, and its values are real numbers. Conversely each valuation with real values gives a nonarchimedean absolute value by @eq:labs-valuation. Another base $c$ multiplies $v$ by a positive constant. An equivalent absolute value does the same. So a nonarchimedean place is the same thing as a valuation $v \neq 0$ with real values, up to a positive factor.

::: pitfall pit:labs-sign (Large order means small size)
A number with a large valuation is small: $v_2(1024) = 10$ and $\lvert 1024 \rvert_2 = \frac{1}{1024}$. The unit disc is $v(x) \geq 0$, and the zeros of a function are the points where its valuation is positive.
:::

## The ring, the ideal and the residue field

The unit disc of $K$ is a ring, because sizes multiply and the size of a sum is at most the largest size of its terms. We set
$$ \mathcal{O}_K = \{x \in K : \lvert x \rvert \leq 1\} , \qquad \mathfrak{m}_K = \{x \in K : \lvert x \rvert < 1\} . $$ {#eq:labs-ring}
By @prop:dede-value-group the first set is a [[valuation-ring|valuation ring]] of $K$: for each $x \neq 0$ it contains $x$ or $x^{-1}$. It is a local ring with the maximal ideal $\mathfrak{m}_K$, and its units are the elements of size $1$. The ring, the ideal and the units are levels of $v$ (@fig:labs-same-ring).

::: figure fig:labs-same-ring {fig=t5-labs-same-ring width=0.85}
The levels of a valuation $v$ with the values $\mathbb{Z}$. The disc $v \geq 0$ is the ring $\mathcal{O}_K$, and the disc $v \geq 1$ is the ideal $\mathfrak{m}_K$. The band $v = 0$ between them holds the units.
:::

::: definition def:labs-residue-field (Residue field)
Let $K$ be a nonarchimedean valued field. The ring $\mathcal{O}_K$ is the valuation ring of $K$. The field $k = \mathcal{O}_K/\mathfrak{m}_K$ is the **residue field of a valued field** $K$. We write $\bar x \in k$ for the class of $x \in \mathcal{O}_K$.
:::

::: lean def:labs-residue-field
:::

For the trivial absolute value $\mathcal{O}_K = K$, $\mathfrak{m}_K = 0$ and $k = K$.

::: example ex:labs-residue-fields (Three residue fields)
- Let $K = \mathbb{Q}$ with $\lvert x \rvert_p$. Then $\mathcal{O}_K$ consists of the fractions $\frac ab$ with $p \nmid b$. The map $\mathcal{O}_K \to \mathbb{F}_p$, $\frac ab \mapsto \bar a\bar b^{-1}$, is surjective with the kernel $\mathfrak{m}_K$. So $k = \mathbb{F}_p$. For $p = 5$ the class of $\frac 23$ is $2 \cdot 2 = 4$, since $\frac13 \equiv 2 \pmod 5$.
- Let $K = \mathbb{Q}_p$. Again $k = \mathbb{F}_p$. The completion adds no new residue classes, because each $x \in \mathbb{Q}_p$ has a rational number at a distance less than $1$.
- Let $K = k((t))$ for any field $k$, with $\lvert f \rvert = c^{-\operatorname{ord}_0(f)}$. Then $\mathcal{O}_K = k[[t]]$, and the map $f \mapsto f(0)$ shows that the residue field is $k$.
:::

Two elements $x, y \in \mathcal{O}_K$ have the same class in $k$ exactly when $\lvert x - y \rvert < 1$. So the closed unit disc is the disjoint union of open unit discs, one for each element of $k$. This explains the number three in @fig:labs-tree. It also explains the missing triangle of @ex:labs-triangles. If three points of $\mathbb{Q}_2$ have equal distances, we can multiply by a power of $2$ and move one point to $0$. Then all three lie in $\mathbb{Z}_2$ with all distances $1$, in three different classes modulo $2$. But there are only two classes.

If $K$ has the characteristic $p > 0$, then $p = 0$ in $\mathcal{O}_K$ and so also in $k$. If $K$ has the characteristic $0$, both $0$ and $p$ are possible for $k$. The case of $\mathbb{Q}_p$, with $0$ for $K$ and $p$ for $k$, is called *mixed characteristic*.

## Discrete or dense

The sizes $\lvert K^\times \rvert = \{\lvert x \rvert : x \in K^\times\}$ form a subgroup of the positive real numbers. Under $-\log_c$ it becomes the [[value-group|value group]] $v(K^\times) \subseteq \mathbb{R}$. We use the words "value group" for both. Subgroups of $\mathbb{R}$ come in two kinds.

::: proposition prop:labs-value-group (Discrete or dense)
Let $\Gamma \subseteq \mathbb{R}$ be a subgroup of the additive group. Then either $\Gamma = a\mathbb{Z}$ for exactly one $a \geq 0$, or $\Gamma$ is dense in $\mathbb{R}$.
:::

::: proof
Let $\Gamma \neq 0$. Then $\Gamma$ has positive elements. Let $a \geq 0$ be their infimum.

Let $a > 0$. If $a \notin \Gamma$, there are two different elements of $\Gamma$ between $a$ and $2a$, because $a$ is the infimum and is not reached. Their difference is an element of $\Gamma$ between $0$ and $a$, a contradiction. So $a \in \Gamma$. For $\gamma \in \Gamma$ we choose $n \in \mathbb{Z}$ with $0 \leq \gamma - na < a$. This difference lies in $\Gamma$, so it is $0$. Hence $\Gamma = a\mathbb{Z}$. The number $a$ is the smallest positive element, so it is unique, and $a\mathbb{Z}$ is not dense.

Let $a = 0$. For each $\varepsilon > 0$ there is $\gamma \in \Gamma$ with $0 < \gamma < \varepsilon$. The multiples of $\gamma$ meet every interval of length $\varepsilon$. So $\Gamma$ is dense.
:::

::: lean prop:labs-value-group
:::

The absolute value is called *discrete* if it is not trivial and $v(K^\times) = a\mathbb{Z}$ with $a > 0$. Then we can choose the constant factor so that the value group is $\mathbb{Z}$. This normalized valuation is a [[discrete-valuation|discrete valuation]], and we write $v_K$ for it. An element $\pi$ with $v_K(\pi) = 1$ is a [[uniformizer]]. Every $x \in K^\times$ is $x = \pi^nu$ with $n = v_K(x)$ and $\lvert u \rvert = 1$. The ring $\mathcal{O}_K$ is a discrete valuation ring, and its nonzero ideals are $\pi^n\mathcal{O}_K$ with $n \geq 0$.

If the value group is dense, there is no uniformizer.

::: example ex:labs-dense (A dense value group)
Let $k$ be a field and $t_0 = t$. For each $n \geq 0$ we add a square root, $t_{n + 1}^2 = t_n$. The field $K$ is the union of the fields $k(t_0) \subset k(t_1) \subset k(t_2) \subset \cdots$. On $k(t_n)$ let $w_n(f)$ be the order of $f$ at $t_n = 0$, divided by $2^n$. Since $t_n = t_{n + 1}^2$, the order at $t_{n + 1} = 0$ is twice the order at $t_n = 0$. So $w_{n + 1}(f) = w_n(f)$ for $f \in k(t_n)$, and we get one valuation $v$ on $K$. Its value group is the set of all fractions with a power of $2$ as denominator, and this is dense in $\mathbb{R}$. The residue field is $k$. In this field $\mathfrak{m}_K = \mathfrak{m}_K^2$, because $t_n = t_{n + 1} \cdot t_{n + 1}$ and every element of $\mathfrak{m}_K$ is divisible by $t_n$ for large $n$.
:::

For a nontrivial absolute value the ideal $\mathfrak{m}_K$ is principal exactly when the absolute value is discrete. If $\mathfrak{m}_K = \pi\mathcal{O}_K$, then $\lvert \pi \rvert$ is the largest size below $1$, and $\pi \neq 0$. So the value group is not dense. The other direction we have seen above.

## A place is a ring

A nonarchimedean place gives a valuation ring, and nothing is lost.

::: proposition prop:labs-same-ring (The ring decides)
Let $\lvert x \rvert_1$ and $\lvert x \rvert_2$ be nonarchimedean absolute values on a field $K$, with the valuation rings $\mathcal{O}_1$ and $\mathcal{O}_2$.

1. If $\mathcal{O}_1 \subseteq \mathcal{O}_2$ and $\mathcal{O}_2 \neq K$, then the two absolute values are equivalent, and $\mathcal{O}_1 = \mathcal{O}_2$.
2. The two absolute values are equivalent exactly when $\mathcal{O}_1 = \mathcal{O}_2$.
:::

::: proof
1. Both absolute values are nontrivial, since neither ring is $K$. Let $\lvert x \rvert_2 < 1$ and $x \neq 0$. Then $\lvert x^{-1} \rvert_2 > 1$, so $x^{-1} \notin \mathcal{O}_2$. Hence $x^{-1} \notin \mathcal{O}_1$, and this means $\lvert x \rvert_1 < 1$. So part 3 of @prop:padl-equivalent holds, with the two absolute values exchanged. So they are equivalent. A power of $\lvert x \rvert$ has the same unit disc, so the rings are equal.

2. We have seen that equivalent absolute values have the same ring. Conversely let $\mathcal{O}_1 = \mathcal{O}_2$. If this ring is not $K$, we use part 1. If it is $K$, then $\lvert x \rvert \leq 1$ and $\lvert x^{-1} \rvert \leq 1$ for all $x \neq 0$. So both absolute values are trivial, and they are equal.
:::

::: lean prop:labs-same-ring
:::

Part 1 says that no other ring of this kind lies between $\mathcal{O}_1$ and $K$. In fact no ring at all lies strictly between $\mathcal{O}_K$ and $K$. Let $R \subseteq K$ be a ring that contains $\mathcal{O}_K$ and one more element $y$, so $\lvert y \rvert > 1$. For each $x \in K$ there is $n$ with $\lvert x \rvert \leq \lvert y \rvert^n$. So $xy^{-n} \in \mathcal{O}_K$ and $x \in R$. We use this in @exr:labs-rank-two to find valuation rings that no absolute value gives.

So one nonarchimedean place has three descriptions: a class of absolute values, a real valuation up to a factor, and a valuation ring.

::: check chk:labs-valuation
1. Let $K = \mathbb{Q}$ with $v = v_3$. Which of $\frac{9}{5}$, $\frac{5}{9}$, $\frac{10}{7}$ lie in $\mathcal{O}_K$, which in $\mathfrak{m}_K$, and which are units? Find the class of $\frac{10}{7}$ in $\mathbb{F}_3$.
2. The value group of a valued field contains $\frac12$ and $\frac13$ as sizes. Is the absolute value discrete?
3. Let $\lvert x \rvert_1 = \lvert x \rvert_5$ and $\lvert x \rvert_2 = \lvert x \rvert_5^2$ on $\mathbb{Q}$. Compare their valuation rings and their normalized valuations.
:::
