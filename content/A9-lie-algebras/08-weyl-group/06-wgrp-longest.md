---
title: The longest element
---

By the length formula no element of $W$ is longer than $N = \lvert\Phi^+\rvert$. Exactly one element has this length.

::: proposition prop:wgrp-longest (The longest element) {lean="none: the existence and uniqueness of the longest element need Weyl chambers, which Mathlib does not have"}

1. There is exactly one $w_0 \in W$ with $w_0(\Phi^+) = \Phi^-$.
2. $\ell(w_0) = N$, and every other element of $W$ is shorter.
3. $w_0^2 = e$, and $\ell(ww_0) = \ell(w_0w) = N - \ell(w)$ for every $w \in W$.
:::

::: proof
1. The set $-\Delta$ is a base, and its set of positive roots is $\Phi^-$. A base and its set of positive roots determine each other (Section 7.5). So $w(\Phi^+) = \Phi^-$ holds exactly when $w\Delta = -\Delta$. By @thm:wgrp-regular there is exactly one such $w$.

2. By @prop:wgrp-length-inversions, $\ell(w)$ is the number of positive roots with negative image. It is $N$ exactly when all positive roots have a negative image, so only for $w = w_0$.

3. The element $w_0^2$ maps $\Phi^+$ to $\Phi^+$, so it maps $\Delta$ to $\Delta$. By @thm:wgrp-regular it is $e$. Let $w \in W$. The map $\beta \mapsto -w_0\beta$ is a permutation of $\Phi^+$. The root $ww_0\beta = -w(-w_0\beta)$ is negative exactly when $w(-w_0\beta)$ is positive. So $n(ww_0) = N - n(w)$. For the other side, $\ell(w_0w) = \ell(w^{-1}w_0) = N - \ell(w^{-1}) = N - \ell(w)$.
:::

::: definition def:wgrp-longest (Longest element)
The **longest element of the Weyl group** with respect to $\Delta$ is the element $w_0$ of @prop:wgrp-longest.
:::

::: lean def:wgrp-longest
:::

It sends the fundamental chamber $C$ to the opposite chamber $-C$. So all $N$ mirrors separate $C$ from $w_0C$, and a gallery of a shortest word of $w_0$ crosses each mirror once.

## Is it $-1$?

The map $-1$ sends $\Phi^+$ to $\Phi^-$. So $w_0 = -1$ exactly when $-1 \in W$. If it is not, then $-w_0$ is still a linear map that permutes the simple roots.

::: example ex:wgrp-longest-plane ($A_2$, $B_2$ and $G_2$)
In $A_2$ we have $N = 3$, and $w_0 = s_1s_2s_1$ is a reflection, so it is not $-1$. It exchanges $\varepsilon_1$ and $\varepsilon_3$, so $w_0(\alpha_1) = -\alpha_2$ and $w_0(\alpha_2) = -\alpha_1$. In $B_2$ the rotation $s_1s_2$ by $90^\circ$ has the square $-1$, so $w_0 = s_1s_2s_1s_2 = -1$. In $G_2$ the rotation $s_1s_2$ has an angle of $60^\circ$ in one direction, so $w_0 = (s_1s_2)^3 = -1$. The lengths of the words are $N = 4$ and $N = 6$. @fig:wgrp-longest shows the first two cases.
:::

::: figure fig:wgrp-longest {fig=a9-wgrp-longest width=1}
The longest element. (a) In $A_2$ it exchanges $\alpha_1$ with $-\alpha_2$ and $\alpha_2$ with $-\alpha_1$. (b) In $B_2$ it is $-1$. The chambers $C$ and $w_0C$ are shaded.
:::

In the classical types @prop:wgrp-classical decides the question.

- $A_n$: the positive roots are $\varepsilon_i - \varepsilon_j$ with $i < j$, so $w_0$ is the permutation $i \mapsto n + 2 - i$ that reverses the order. It sends $\alpha_i$ to $-\alpha_{n+1-i}$, and it is $-1$ only for $n = 1$.
- $B_n$ and $C_n$: the change of all signs is in $W$, so $w_0 = -1$.
- $D_n$: the map $-1$ has $n$ sign changes. So $w_0 = -1$ exactly when $n$ is even.

For Lie algebras this has a meaning that Chapter 11 explains: $-w_0$ describes how a module and its dual are related.

## Counting by length

The table lists the number of elements of each length.

| Type | $N$ | Elements of length $0, 1, \dots, N$ |
| --- | --- | --- |
| $A_2$ | $3$ | $1, 2, 2, 1$ |
| $B_2$ | $4$ | $1, 2, 2, 2, 1$ |
| $G_2$ | $6$ | $1, 2, 2, 2, 2, 2, 1$ |
| $A_3$ | $6$ | $1, 3, 5, 6, 5, 3, 1$ |

The first three rows can be read from the figures of the chambers: there are two ways around the origin, and they meet at $w_0C$. Each row is the same from both ends, since $w \mapsto ww_0$ is a bijection of $W$ that changes the length from $k$ to $N - k$. @exr:wgrp-a3-counts finds the last row as the coefficients of a product of polynomials.

::: check chk:wgrp-longest
1. Write $w_0$ of $A_3$ as a list $w(1)w(2)w(3)w(4)$, find its length, and give a shortest word.
2. How long is the longest element for $B_3$, $D_4$ and $A_n$?
3. Show that a word of $w \in W$ with $\ell(w) = k$ can be continued on the right to a shortest word of $w_0$, if it is a shortest word of $w$.
:::
