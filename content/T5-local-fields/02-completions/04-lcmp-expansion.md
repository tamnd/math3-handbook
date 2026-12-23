---
title: Expansions in a uniformizer
---

## Digits

Let $K$ have a discrete valuation with the uniformizer $\pi$. A *set of representatives* is a set $S \subseteq \mathcal{O}_K$ that contains exactly one element of each residue class in $k = \mathcal{O}_K/\mathfrak{m}_K$. We always take $0 \in S$. For $\mathbb{Q}_p$ the usual choice is $S = \{0, 1, \ldots, p - 1\}$. The digits $-2, -1, 0, 1, 2$ for $p = 5$ are allowed too.

::: theorem thm:lcmp-expansion (Expansion in a uniformizer) {lean="none: Mathlib has no expansion in a uniformizer for a complete field with a discrete valuation"}
Let $K$ be complete with a discrete valuation, let $\pi$ be a uniformizer, and let $S$ be a set of representatives with $0 \in S$.

1. For each $m \in \mathbb{Z}$ and all $s_i \in S$ the series $\sum_{i \geq m} s_i\pi^i$ converges in $K$.
2. Each $x \in K^\times$ is the sum of exactly one such series with $s_m \neq 0$, and then $m = v_K(x)$.
3. Let $x, y \in \mathcal{O}_K$ have the digits $s_i$ and $s_i'$ for $i \geq 0$, and let $n \geq 0$. Then $x \equiv y \pmod{\pi^n}$ exactly when $s_i = s_i'$ for all $i < n$.
:::

::: proof
The plan: a residue class gives the first digit, and division by $\pi$ gives the next problem of the same kind. For the uniqueness, look at the first place where two expansions differ.

1. We have $\lvert s_i\pi^i \rvert \leq \lvert \pi \rvert^i \to 0$, so the series converges by @prop:lcmp-series.

*Existence in part 2.* Let $x \in \mathcal{O}_K$ and $x_0 = x$. Suppose that $x_n \in \mathcal{O}_K$ is given. Let $s_n \in S$ be the representative of the class of $x_n$. Then $x_n - s_n \in \mathfrak{m}_K = \pi\mathcal{O}_K$, and we put
$$ x_{n + 1} = \frac{x_n - s_n}{\pi} \in \mathcal{O}_K . $$ {#eq:lcmp-digit-step}
By induction on $n$,
$$ x = s_0 + s_1\pi + \cdots + s_{n - 1}\pi^{n - 1} + \pi^nx_n . $$ {#eq:lcmp-digits}
Since $\pi^nx_n \to 0$, the series $\sum s_i\pi^i$ has the sum $x$. For $x \in K^\times$ let $m = v_K(x)$. Then $x\pi^{-m}$ is a unit, so its digit $s_0$ is not 0. Multiply its expansion by $\pi^m$.

*Part 3.* If the first $n$ digits agree, then $x - y$ is a sum of terms that are divisible by $\pi^n$, and so $x - y \in \pi^n\mathcal{O}_K$. Now let the digits differ, first at the place $j < n$. Then $x - y = (s_j - s_j')\pi^j + \pi^{j + 1}z$ with $z \in \mathcal{O}_K$. The digits $s_j$ and $s_j'$ represent different classes, so $s_j - s_j'$ is a unit. Hence $\lvert x - y \rvert = \lvert \pi \rvert^j > \lvert \pi \rvert^n$.

*Uniqueness in part 2.* Let $\sum_{i \geq m} s_i\pi^i$ with $s_m \neq 0$ have the sum $x$. The digit $s_m$ is a unit, since it does not represent the class 0, whose representative is 0. All later terms are smaller, so $\lvert x \rvert = \lvert \pi \rvert^m$ by @prop:lcmp-series, and $m = v_K(x)$. If two such series have the sum $x$, multiply both by $\pi^{-m}$. By part 3 for every $n$ all digits agree.
:::

The series $\sum_{i \geq m} s_i\pi^i$ is the **expansion in a uniformizer** $\pi$ of $x$ with the digits $s_i \in S$. For $\mathbb{Q}_p$ and $\pi = p$ it is the [[p-adic-expansion|$p$-adic expansion]] of T2.

Completeness is used in one place only, in part 1. If $K$ is not complete, each $x \in K^\times$ still has exactly one expansion, but not each sequence of digits belongs to an element of $K$. The sequence @eq:lcmp-root-two belongs to no rational number.

::: example ex:lcmp-digit-sets (Two sets of digits)
Take $x = \frac13$ in $\mathbb{Q}_5$. With $S = \{0, 1, 2, 3, 4\}$ the first digit is 2, since $3 \cdot 2 = 6 \equiv 1$. By @eq:lcmp-digit-step $x_1 = \frac15(\frac13 - 2) = -\frac13$, with the digit 3, then $x_2 = \frac15(-\frac13 - 3) = -\frac23$, with the digit 1, and $x_3 = \frac15(-\frac23 - 1) = -\frac13 = x_1$. The digits are $2, 3, 1, 3, 1, \ldots$

With $S = \{-2, -1, 0, 1, 2\}$ the first digit is 2 again and $x_1 = -\frac13$. Now the digit of $x_1$ is $-2$, and $x_2 = \frac15(-\frac13 + 2) = \frac13 = x$. The digits are $2, -2, 2, -2, \ldots$ Check: $2(1 - 5 + 25 - \cdots) = \frac{2}{1 + 5} = \frac13$.
:::

::: example ex:lcmp-f9 (A residue field with nine elements)
The polynomial $P = t^2 + 1$ is irreducible over $\mathbb{F}_3$. Let $K$ be the completion of $\mathbb{F}_3(t)$ at the place of $P$. By @thm:labs-rational-places and @prop:lcmp-invariants, $P$ is a uniformizer of $K$, and the residue field is $\mathbb{F}_3[t]/(t^2 + 1) = \mathbb{F}_9$. The nine polynomials $a + bt$ with $a, b \in \mathbb{F}_3$ are a set of representatives. So each element of $\mathcal{O}_K$ is a series
$$ (a_0 + b_0t) + (a_1 + b_1t)P + (a_2 + b_2t)P^2 + \cdots $$
in exactly one way. For $t^4$ we divide by $P$ with remainder: $t^2 = P - 1$, so $t^4 = P^2 - 2P + 1 = 1 + P + P^2$. The digits of $t^4$ are $1, 1, 1$ and then 0. For $\frac1t$ we use $t \cdot t = P - 1$, so $\frac1t = \frac{t}{P - 1} = -t(1 + P + P^2 + \cdots)$. All its digits are $-t = 2t$.

These digits are not closed under multiplication, since $t \cdot t = -1 + P$. As with the digits of $\mathbb{Z}_p$, a product can have carries, although $K$ has characteristic 3. @sec:lcmp-laurent finds better digits.
:::

## The ring of integers as a limit

The first $n$ digits of $x \in \mathcal{O}_K$ determine its class modulo $\pi^n$, and conversely. So an element of $\mathcal{O}_K$ is the same as a sequence of classes that fit together. The [[inverse-limit]] of the rings $\mathcal{O}_K/\pi^n\mathcal{O}_K$ makes this exact. Its elements are the sequences $(x_n)$ with $x_n \in \mathcal{O}_K/\pi^n\mathcal{O}_K$ and $x_{n + 1} \mapsto x_n$. Its topology is the coarsest one for which each projection to a ring $\mathcal{O}_K/\pi^n\mathcal{O}_K$ with the discrete topology is continuous.

::: proposition prop:lcmp-limit ($\mathcal{O}_K$ as an inverse limit) {lean="none: Mathlib has the adic completion of a ring, but not its link with the topology of the absolute value"}
Let $K$ have a discrete valuation with the uniformizer $\pi$.

1. If $K$ is complete, then
$$ \mathcal{O}_K \to \varprojlim_n \mathcal{O}_K/\pi^n\mathcal{O}_K , \qquad x \mapsto (x \bmod \pi^n)_{n \geq 1} , $$ {#eq:lcmp-limit}
is an isomorphism of rings and a homeomorphism.
2. In general, the ring of integers $\mathcal{O}_{\hat K}$ of the completion is the $\mathfrak{m}_K$-adic completion of the ring $\mathcal{O}_K$ in the sense of @def:acmp-completion.
:::

::: proof
1. The map is a homomorphism of rings. If $x$ goes to 0, then $\lvert x \rvert \leq \lvert \pi \rvert^n$ for all $n$, so $x = 0$. Let $(x_n)$ be in the limit, and choose $a_n \in \mathcal{O}_K$ in the class $x_n$. For $m \geq n$ we have $a_m \equiv a_n \pmod{\pi^n}$, so $(a_n)$ is a Cauchy sequence. It has a limit $a$, and $a \equiv a_n \pmod{\pi^n}$, because the disc $a_n + \pi^n\mathcal{O}_K$ is closed. So $a \mapsto (x_n)$.

The sets of all sequences $(x_n)$ with a given entry $x_N$ form a basis of the topology of the limit, since the entry $x_N$ determines the entries before it. The preimage of such a set is a disc $a + \pi^N\mathcal{O}_K$, and these discs form a basis of the topology of $\mathcal{O}_K$. So the map is a homeomorphism.

2. By @prop:lcmp-invariants $\mathcal{O}_K/\pi^n\mathcal{O}_K \cong \mathcal{O}_{\hat K}/\pi^n\mathcal{O}_{\hat K}$, and $\pi^n\mathcal{O}_K = \mathfrak{m}_K^n$. So the $\mathfrak{m}_K$-adic completion of $\mathcal{O}_K$ is $\varprojlim \mathcal{O}_{\hat K}/\pi^n\mathcal{O}_{\hat K}$. Apply part 1 to $\hat K$.
:::

@fig:lcmp-limit draws the tower for $\mathbb{Z}_3$. An element of $\mathcal{O}_K$ is a path that starts at the bottom and never ends. For $K = \mathbb{Q}$ with the $p$-adic absolute value, part 2 says that the completion of the local ring $\mathbb{Z}_{(p)}$ is $\mathbb{Z}_p$.

::: figure fig:lcmp-limit {fig=t5-lcmp-limit width=0.95}
The rings $\mathcal{O}_K/\pi^n$ for $K = \mathbb{Q}_3$ and $n = 1, 2, 3$. Each class modulo $3^n$ has three classes modulo $3^{n + 1}$ above it. The marked path is $\frac14$, with the classes 1, 7, 7 modulo 3, 9, 27 and the digits $1, 2, 0$.
:::

To know $x$ modulo $\pi^n$ is to know $n$ digits, and the projections are homomorphisms of rings. So the first $n$ digits of a sum or a product in $\mathcal{O}_K$ depend only on the first $n$ digits of the two elements. @sec:lcmp-computing uses this.

::: check chk:lcmp-expansion
1. Find the digits of $-2$ in $\mathbb{Q}_5$ for $S = \{0, 1, 2, 3, 4\}$ and for $S = \{-2, -1, 0, 1, 2\}$.
2. Why must $S$ contain 0 in the theorem? Try $S = \{1, 2, 3, 4, 5\}$ in $\mathbb{Q}_5$ and the element 5.
3. In @ex:lcmp-f9, find the digits of $t^3$.
:::
