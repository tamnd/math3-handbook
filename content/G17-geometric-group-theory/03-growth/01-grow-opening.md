---
title: Counting the balls
---

The table shows $b(n)$ for five groups. The group $\mathfrak{G}$ is Grigorchuk's group with four generators of order $2$, and @sec:grow-intermediate defines it. The groups $\mathbb{Z}^2$, $H(\mathbb{Z})$ and $L_2$ are in @sec:wmet-gallery, and $F_2$ is in @ex:wmet-first-balls, each with its usual generators.

| $n$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $\mathbb{Z}^2$ | 5 | 13 | 25 | 41 | 61 | 85 | 113 | 145 | 181 |
| $H(\mathbb{Z})$ | 5 | 17 | 53 | 135 | 299 | 593 | 1069 | 1793 | 2845 |
| $L_2$ | 4 | 10 | 22 | 44 | 84 | 155 | 278 | 490 | 850 |
| $\mathfrak{G}$ | 5 | 11 | 23 | 40 | 68 | 108 | 176 | 271 | 427 |
| $F_2$ | 5 | 17 | 53 | 161 | 485 | 1457 | 4373 | 13121 | 39365 |

For small $n$ the numbers do not show which group grows fastest in the end. At $n = 9$ the Heisenberg group is ahead of the lamplighter group. But the balls of $L_2$ grow like $1.618^n$ (@ex:grow-lamplighter), and the balls of $H(\mathbb{Z})$ only like a power of $n$.

Which power? A matrix in $H(\mathbb{Z})$ has three coordinates, so one expects $n^3$. The numbers say something else. If $b(n)$ is near $cn^d$, then $b(2n)/b(n)$ is near $2^d$. For $\mathbb{Z}^2$ we have $b(8)/b(4) = 3.54$, which goes to $2^2$ for larger $n$. For $H(\mathbb{Z})$ a computer finds
$$ b(12) = 8871 , \qquad b(24) = 141225 , \qquad \log_2 \frac{b(24)}{b(12)} = 3.993 . $$
So the power is $4$. The reason is the element $z = [x, y]$: with $4n$ steps we reach $z^{n^2}$ by @prop:wmet-heisenberg-centre. In the direction of $z$ the ball has the size $n^2$ and not $n$, and $1 + 1 + 2 = 4$.

A short relation such as $yx = xyz^{-1}$ makes many words equal, and then $b(n)$ stays small. Here is the question of this chapter. *Which groups have balls that grow at most as fast as a power of $n$?* The Heisenberg group is nilpotent. We shall see that this is no accident.

::: check chk:grow-opening
1. Compute $\log_2 (b(8)/b(4))$ for $H(\mathbb{Z})$ and for $F_2$ from the table. Which of the two numbers grows without bound if you take $b(2n)/b(n)$ for larger $n$?
2. Is $b(n)$ at most $1 + 4 + 4 \cdot 3 + \dots + 4 \cdot 3^{n-1}$ for each group with the generators $x^{\pm 1}, y^{\pm 1}$? Why?
:::
