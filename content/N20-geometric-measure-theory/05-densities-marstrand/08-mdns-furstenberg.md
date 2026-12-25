---
title: Sets of directions and lines
---

This section states three recent theorems without proof. The state of publication is that of the records on December 24, 2026. No proof in this volume uses these theorems.

## The sharp bound for exceptional directions

::: theorem thm:mdns-sharp-exceptional (Sharp exceptional bound)
Let $A \subset \mathbb{R}^2$ be a Borel set and $0 \le u \le \min(\dim_H A, 1)$. Then
$$ \dim_H \{ \theta \in [0, \pi) : \dim_H p_\theta(A) < u \} \le \max(2u - \dim_H A, \, 0) . $$ {#eq:mdns-sharp-exceptional}
:::

This is a theorem in the preprint of Ren and Wang [@renwang2023]. It rests on their theorem on Furstenberg sets below and on the methods of Orponen and Shmerkin [@orponenshmerkin2023; @orponenshmerkin2026]. An older bound for $\dim_H A > 1$ is $\max(u + 1 - \dim_H A, 0)$, which [@renwang2023] attributes to Peres and Schlag. @fig:mdns-exceptional compares the three.

::: figure fig:mdns-exceptional {fig=n20-mdns-exceptional width=0.8}
Three upper bounds for the dimension of the set of the directions with $\dim_H p_\theta(A) < u$, for $\dim_H A = \log 4/\log 3 = 1.2619$. The sharp bound is $0$ up to $u = \frac12 \dim_H A = 0.6309$.
:::

Take the set $C \times C$ of @ex:mdns-product. For $u \le 0.6309$ the set of the directions with $\dim_H p_\theta < u$ has dimension $0$. For $u = 1$ the bound is $2 - 1.2619 = 0.7381$, while Kaufman's bound is $1$.

## Furstenberg sets

A line in the plane has two parameters, for instance the slope and the height at $0$ if it is not vertical. So a family of lines has a Hausdorff dimension between $0$ and $2$.

::: definition def:mdns-furstenberg (Furstenberg set)
Let $0 < s \le 1$ and $0 < t \le 2$. A set $E \subset \mathbb{R}^2$ is an $(s, t)$-**Furstenberg set** if there is a family $\mathcal{L}$ of lines with $\dim_H \mathcal{L} \ge t$ such that $\dim_H(E \cap \ell) \ge s$ for every $\ell \in \mathcal{L}$.
:::

::: theorem thm:mdns-furstenberg (Furstenberg sets in the plane)
Every $(s, t)$-Furstenberg set $E$ satisfies
$$ \dim_H E \ge \min \Big( s + t, \ \frac{3s + t}{2}, \ s + 1 \Big) . $$ {#eq:mdns-furstenberg}
:::

Orponen and Shmerkin proved $\dim_H E \ge 2s + \varepsilon$ with some $\varepsilon = \varepsilon(s, t) > 0$ for all $s \in (0, 1)$ and $t \in (s, 2]$ [@orponenshmerkin2023]. They then proved @eq:mdns-furstenberg for families $\mathcal{L}$ whose Hausdorff and packing dimensions agree, in a paper that appeared in 2026 [@orponenshmerkin2026]. Ren and Wang treated all families [@renwang2023]. Their paper is a preprint of 2023, with a third version of January 2025.

The case of one line in every direction has $t = 1$, and the bound is $\frac{3s + 1}{2}$. For $s = 1$ the bound is $2$ for every $t \ge 1$. So a plane set that contains a line in every direction has the dimension $2$.

A point $(a, b)$ of a set $A$ gives the line $y = ax + b$. At the place $x$ the heights $ax + b$ of these lines are, up to a factor, a projection of $A$. So exceptional directions become vertical lines that the family meets in a small set.

## Kakeya sets in space

A compact set $K \subset \mathbb{R}^n$ is a Kakeya set if it contains a segment of length $1$ in every direction. Such sets can be null sets. In the plane they have the dimension $2$, a theorem of Davies [@davies1971].

::: theorem thm:mdns-kakeya (Kakeya sets in space)
Every Kakeya set in $\mathbb{R}^3$ has the Hausdorff dimension $3$.
:::

This is the theorem of Wang and Zahl [@wangzahl2025]. It is a preprint of February 2025. A shorter proof by Guth, Wang and Zahl appeared in 2026 [@guthwangzahl2026]. The theorem does not cover $\mathbb{R}^n$ for $n \ge 4$.

::: check chk:mdns-furstenberg
1. For which $u$ is the bound of @thm:mdns-sharp-exceptional equal to Kaufman's bound?
2. Which of the three terms in @eq:mdns-furstenberg is the smallest for $s = \frac12$ and $t = 1$?
3. For which $s$ and $t$ is $E = \mathbb{R}^2$ an $(s, t)$-Furstenberg set (@def:mdns-furstenberg)? Is a single line $E$ such a set for some $s$ and $t$?
:::
