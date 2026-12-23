---
title: One power moves one level down
---

Take $u = 6$ in $\mathbb{Z}_5$ and raise it to the fifth power again and again.

| $n$ | $0$ | $1$ | $2$ | $3$ |
| --- | --- | --- | --- | --- |
| $6^{5^n}$ modulo $5^5$ | $6$ | $1526$ | $1376$ | $626$ |
| $v_5(6^{5^n} - 1)$ | $1$ | $2$ | $3$ | $4$ |

The reason is the binomial formula. Let $u = 1 + 5^ny$ with $n \geq 1$ and with $y \in \mathbb{Z}_5$ not divisible by $5$. We say that $u$ has the *level* $n$. Then
$$ u^5 = 1 + 5 \cdot 5^ny + 10 \cdot 5^{2n}y^2 + 10 \cdot 5^{3n}y^3 + 5 \cdot 5^{4n}y^4 + 5^{5n}y^5 . $$ {#eq:lcdv-fifth-power}
All terms from the third on are divisible by $5^{n + 2}$. So $u^5 \equiv 1 + 5^{n + 1}y \pmod{5^{n + 2}}$. The unit $u$ moves from level $n$ to level $n + 1$, and its first digit there is the old one.

The same formula says more. Modulo higher and higher powers of $5$, the map $1 + 5^ny \mapsto 5^ny$ turns products into sums, up to an error of the size $5^{2n}$. We want a map without an error, and the series of analysis is the candidate:
$$ \log(1 + x) = x - \frac{x^2}2 + \frac{x^3}3 - \frac{x^4}4 + \cdots $$
In $\mathbb{Q}_5$ the term $x^n/n$ can be larger than $x^n$, since we divide by $n$. The division by $5$, by $25$ and so on costs digits. Is $x^n$ small enough to pay for this?

::: example ex:lcdv-level-jump (Irregular jumps for $p = 2$)
In $\mathbb{Z}_2$ the unit $5 = 1 + 4$ has level $2$, and $5^2 - 1 = 24$ has level $3$. The unit $3 = 1 + 2$ has level $1$, but $3^2 - 1 = 8$ has level $3$. For $7 = 1 + 6$ the level goes from $1$ to $4$, because $7^2 - 1 = 48$. And $-1$ has level $1$, while $(-1)^2 - 1 = 0$ lies in every level. So two units of the same level can have squares of different levels. We shall see that this happens for one level at most, here for the level $1$.
:::

If there is a logarithm on the whole group $1 + 2\mathbb{Z}_2$ that turns products into sums, then $2\log(-1) = \log 1 = 0$. So it cannot be injective. The roots of unity in $K$ are an obstacle for the logarithm, and we must know them.

## The same question for Laurent series

In $\mathbb{F}_5((t))$ take $u = 1 + t^n$. Now $u^5 = 1 + t^{5n}$, because the binomial coefficients in the middle are $0$. The level is not raised by $1$, it is multiplied by $5$. The fields $\mathbb{Q}_5$ and $\mathbb{F}_5((t))$ look alike as trees, but their unit groups are not isomorphic. In $\mathbb{Q}_5$ each unit of level $2$ is a fifth power of a unit of level $1$. In $\mathbb{F}_5((t))$ no unit of level $2$ is a fifth power.

## Digits that respect products

Now take a unit that is not near $1$, and raise it to the fifth power again and again. Modulo $5^5 = 3125$ the sequence from $2$ is
$$ 2 , \quad 2^5 = 32 , \quad 2^{25} \equiv 1307 , \quad 2^{125} \equiv 1432 , \quad 2^{625} \equiv 2057 , \quad 2^{3125} \equiv 2057 . $$ {#eq:lcdv-powers-of-two}
It becomes constant. The limit in $\mathbb{Z}_5$ is a number $\zeta$ with $\zeta^5 = \zeta$ and $\zeta \equiv 2 \pmod 5$, so $\zeta$ is a fourth root of unity. We found an element of order $4$ in the class of $2$ without any choice. The four limits from $1, 2, 3, 4$ form a group, and it is a copy of $\mathbb{F}_5^\times$ in $\mathbb{Z}_5^\times$.

So the group $\mathbb{Q}_5^\times$ has three parts: the powers of $5$, four roots of unity, and the units near $1$. The first two are easy. The rest of the chapter makes this exact for every local field, and it determines the third part.

::: check chk:lcdv-opening
1. What is $v_7(8^{49} - 1)$?
2. What is the level of $(1 + t^2)^{25}$ in $\mathbb{F}_5((t))$, and what is the level of $26^{25}$ in $\mathbb{Q}_5$?
3. Why is $v_2(u^2 - 1) \geq 3$ for each odd integer $u$?
:::
