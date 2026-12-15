---
title: Archimedes' cattle problem
---

In 1773 Lessing published a Greek poem that he had found in the library at Wolfenbüttel [@lenstra2002]. In 22 elegiac couplets, addressed to Eratosthenes, it asks for the number of the cattle of the Sun god. It is now generally credited to Archimedes. Its answer is a solution of a Pell equation, and this section follows Lenstra's account [@lenstra2002].

## The conditions

There are four herds of bulls: white, black, dappled and brown, with $W$, $X$, $Y$ and $Z$ bulls. The cows of the same colours number $w$, $x$, $y$ and $z$. The first seven conditions are linear:
$$
\begin{aligned} W &= \left(\tfrac12 + \tfrac13\right) X + Z, & X &= \left(\tfrac14 + \tfrac15\right) Y + Z, & Y &= \left(\tfrac16 + \tfrac17\right) W + Z, \\ w &= \left(\tfrac13 + \tfrac14\right)(X + x), & x &= \left(\tfrac14 + \tfrac15\right)(Y + y), \\ y &= \left(\tfrac15 + \tfrac16\right)(Z + z), & z &= \left(\tfrac16 + \tfrac17\right)(W + w). \end{aligned}
$$
The bulls solve the first three exactly when $(W, X, Y, Z) = m(2226, 1602, 1580, 891)$ for a positive integer $m$. The cows are then integers exactly when $4657 \mid m$. With $m = 4657 l$ the cows are $l(7206360, 4893246, 3515820, 5439213)$. The poem says that whoever solves this much is competent but not yet wise.

For wisdom, two more conditions: $W + X$ is a square, and $Y + Z$ is a triangular number. Here $W + X = 4657 \cdot 3828 \, l$ and $4657 \cdot 3828 = 2^2 \cdot 3 \cdot 11 \cdot 29 \cdot 4657$. So $W + X$ is a square exactly when $l = a t^2$ with $a = 3 \cdot 11 \cdot 29 \cdot 4657$ and an integer $t$. A number $T$ is triangular exactly when $8T + 1$ is a square. With $T = Y + Z = 4657 \cdot 2471 \, l$ this becomes
$$
h^2 - D t^2 = 1, \qquad D = 2 \cdot 3 \cdot 7 \cdot 11 \cdot 29 \cdot 353 \cdot (2 \cdot 4657)^2 = 410286423278424 .
$$
By @thm:pell-existence the problem has infinitely many solutions.

## The size of the answer

The period of $\sqrt D$ has length 203254, so @alg:pell-fundamental is out of reach by hand. In 1880 Amthor used the square factor of $D$. Write $D = D_0 \cdot 9314^2$ with $D_0 = 4729494$. The period of $\sqrt{D_0}$ has length only 92, and it gives the fundamental solution $u$ of $x^2 - D_0 y^2 = 1$, an integer with 45 digits. A solution $u^n = h + 9314 t\sqrt{D_0}$ solves the cattle equation exactly when $9314$ divides the coefficient of $\sqrt{D_0}$. The least such $n$ is 2329 [@lenstra2002].

So the least $h$ has 103273 digits, and the least number of cattle is $50389082 \, a t^2$. Amthor found that it has 206545 digits. He gave its first four digits as 7766, but the fourth was wrong. The full number was first computed in 1965 by Williams, German and Zarnke at the University of Waterloo [@williams1965]. It starts with 77602714 and ends with 55081800, and a printout of it fills 47 pages [@lenstra2002].

Lenstra pointed out that the answer has a short closed form [@lenstra2002]. With
$$
w = 300426607914281713365\sqrt{609} + 84129507677858393258\sqrt{7766},
$$
we have $w^2 = u$, and the $j$-th solution has $l = k_j$ with
$$
k_j = \frac{\left(w^{4658 j} - w^{-4658 j}\right)^2}{368238304} .
$$
The total number of cattle in it is $50389082 \, k_j$. So a problem whose answer cannot be written out on a page has an answer that can be written in two lines. The difference between solving an equation and writing its solution in digits is the theme of Lenstra's survey.

::: check chk:pell-cattle
1. Check that $(W, X, Y, Z) = (2226, 1602, 1580, 891)$ satisfies the three conditions on the bulls.
2. Why is $T$ triangular exactly when $8T + 1$ is a square?
3. Check that $609 \cdot 7766 = 4729494$.
:::
