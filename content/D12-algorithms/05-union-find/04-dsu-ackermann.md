---
title: Ackermann's function
---

The tower $t(j)$ comes from iterating $x \mapsto 2^x$. The better bound of @sec:dsu-alpha needs a function that grows faster than each finite stack of such iterations. Ackermann's function builds a sequence of functions in which each function iterates the one before it.

::: definition def:dsu-ackermann (Ackermann's function)
For integers $k \geq 0$ and $j \geq 0$, **Ackermann's function** is
$$ A_0(j) = j + 1, \qquad A_k(j) = A_{k-1}^{(j+1)}(j) \quad (k \geq 1) , $$
where $f^{(i)}$ is $f$ applied $i$ times, and $f^{(0)}$ is the identity.
:::

::: lean def:dsu-ackermann
:::

So $A_k$ applies $A_{k-1}$ to $j$ exactly $j + 1$ times. The level $k$ tells how often the iteration is nested. This form is the one of [@cormen2022, Section 19.4]. Other books use other forms with the same growth, and @sec:dsu-lean shows the form of Mathlib.

::: proposition prop:dsu-ackermann-values (Values of Ackermann's function)
For all $k \geq 0$ and $j \geq 0$:

1. $A_k(j) > j$, and $A_k$ is strictly increasing in $j$;
2. $A_k(j) \geq A_{k-1}(j)$ for $k \geq 1$, with equality only for $j = 0$, where $A_k(0) = 1$;
3. $A_1(j) = 2j + 1$ and $A_2(j) = 2^{j+1}(j + 1) - 1$;
4. $A_3(1) = 2047$, and $A_4(1) > 2^{2048}$.
:::

::: proof
For property 1, use induction on $k$. $A_0$ has both properties. If $A_{k-1}$ has them, then each application of $A_{k-1}$ makes a number larger, so $A_k(j) > j$. For $j < j'$, the iterate $A_{k-1}^{(j+1)}$ is increasing, so $A_{k-1}^{(j+1)}(j) < A_{k-1}^{(j+1)}(j') \le A_{k-1}^{(j'+1)}(j')$. The last step holds because one more application makes a number larger.

For property 2, $A_k(j) = A_{k-1}^{(j+1)}(j)$ applies $A_{k-1}$ at least once. A further application makes the number larger, so $A_k(j) \ge A_{k-1}(j)$, with equality exactly when $j + 1 = 1$. Then $A_k(0) = A_{k-1}(0) = \dots = A_0(0) = 1$.

For property 3, $A_0^{(i)}(j) = j + i$, so $A_1(j) = j + (j + 1) = 2j + 1$. By induction on $i$, $A_1^{(i)}(j) = 2^i (j + 1) - 1$, since $2(2^i(j + 1) - 1) + 1 = 2^{i+1}(j + 1) - 1$. Put $i = j + 1$.

For property 4, $A_3(1) = A_2(A_2(1)) = A_2(7) = 2^8 \cdot 8 - 1 = 2047$. Then $A_4(1) = A_3(A_3(1)) = A_3(2047)$. By property 2, this is at least $A_2(2047) = 2^{2048} \cdot 2048 - 1 > 2^{2048}$.
:::

::: lean prop:dsu-ackermann-values
:::

The bound for $A_4(1)$ is weak. $A_3(2047)$ applies $A_2$ to 2047 exactly 2048 times, and each application roughly takes 2 to the power of the number. So $A_4(1)$ is a tower of about 2048 twos. @fig:dsu-ackermann measures the values on the scale of the iterated logarithm, which counts the height of a tower. The values of $A_0$, $A_1$ and $A_2$ stay near the bottom. $A_3(j)$ climbs about one step for each step of $j$, and $A_4(1)$ is far above the figure.

::: figure fig:dsu-ackermann {fig=d12-dsu-ackermann width=0.9}
The values $A_k(j)$ for $k \le 3$ and $j \le 6$, on the scale of a smooth form of $\log^{*}$. That form is $x - 1$ for $0 < x \le 1$ and $1$ plus its value at $\log_2 x$ for $x > 1$, so it is $j$ at the tower $t(j)$. The arrow marks $A_4(1)$, near 2052 on this scale.
:::

## The inverse function

::: definition def:dsu-inverse-ackermann (Inverse Ackermann function)
For an integer $n \geq 1$, the **inverse Ackermann function** is
$$ \alpha(n) = \min \{ k \geq 0 : A_k(1) \geq n \} . $$
:::

::: lean def:dsu-inverse-ackermann
:::

The values $A_k(1)$ are 2, 3, 7, 2047 for $k = 0, 1, 2, 3$, and $A_4(1)$ is more than $2^{2048}$. So $\alpha(n) = 0$ for $n \le 2$, $\alpha(3) = 1$, $\alpha(n) = 2$ for $4 \le n \le 7$, and $\alpha(n) = 3$ for $8 \le n \le 2047$. The function $\alpha$ does not decrease, and it is not bounded: for each $k$, $\alpha(A_k(1) + 1) > k$.

::: proposition prop:dsu-alpha-small (The inverse is small)
$\alpha(n) \le 4$ for all $n \le 2^{2048}$. In particular, $\alpha(n) \le 4$ for all $n \le 10^{616}$.
:::

::: proof
$A_4(1) > 2^{2048}$ by @prop:dsu-ackermann-values, so $k = 4$ lies in the set of @def:dsu-inverse-ackermann for each $n \le 2^{2048}$. And $10^{616} < 2^{2048}$, since $2^{2048}$ has 617 decimal digits.
:::

::: lean prop:dsu-alpha-small
:::

A computer with $10^{80}$ bits could not hold more than $10^{80}$ elements, so in each real use $\alpha(n) \le 4$. The function grows slower than $\log^{*}$. For $n \geq 2$, $\alpha(n) \le \log^{*} n + 1$, since $A_k(1) \geq t(k - 1)$ for $k \geq 2$ (@exr:dsu-alpha-small).

## Ackermann's function of 1928

W. Ackermann defined a function of three arguments in 1928 [@ackermann1928]. It was the first example of a function that a program can compute but that is not primitive recursive. Roughly, the primitive recursive functions are those that programs compute with loops whose numbers of passes are fixed before each loop starts. Each of them grows slower than the function $n \mapsto A_k(n)$ for some fixed $k$, so the diagonal $n \mapsto A_n(n)$ is not one of them. F5 treats primitive recursion, and @sec:dsu-lean shows the statement in Mathlib.

::: check chk:dsu-ackermann
1. Compute $A_1(3)$, $A_2(2)$ and $A_2(3)$.
2. Compute $\alpha(5)$, $\alpha(100)$ and $\alpha(10^6)$.
3. Is $A_3(0)$ larger than $A_2(0)$?
:::
