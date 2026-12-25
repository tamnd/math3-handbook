---
title: The (u | u + v) construction
---

The code $\operatorname{RM}(r, m)$ can be cut into two halves, the points with $x_m = 0$ and the points with $x_m = 1$. The relation between them makes sense for all codes.

::: definition def:rmc-uuv (The (u | u + v) construction)
Let $C_1$ and $C_2$ be linear codes of length $n$ over $\mathbb{F}_q$. The **(u | u + v) construction** makes from them the code of length $2n$
$$ \{ (u, u + v) : u \in C_1, \ v \in C_2 \} . $$ {#eq:rmc-uuv}
:::

::: lean def:rmc-uuv
:::

::: theorem thm:rmc-uuv (Parameters of the (u | u + v) construction)
Let $C_1$ be an $[n, k_1, d_1]_q$ code and $C_2$ an $[n, k_2, d_2]_q$ code with $k_1, k_2 \ge 1$. Then the code @eq:rmc-uuv is a $[2n, \, k_1 + k_2, \, \min(2 d_1, d_2)]_q$ code.
:::

::: proof
The map $(u, v) \mapsto (u, u + v)$ is linear. It is one to one, since the first half gives $u$ and then the second half gives $v$. So the dimension is $k_1 + k_2$.

Take a nonzero word $(u, u + v)$. If $v = 0$, then $u \ne 0$ and the weight is $2 \operatorname{wt}(u) \ge 2 d_1$. Let $v \ne 0$. At a position with $v_i \ne 0$, the letters $u_i$ and $u_i + v_i$ are different, so at least one of them is nonzero. So the weight is at least $\operatorname{wt}(v) \ge d_2$.

Both bounds are reached: by $(u, u)$ with $\operatorname{wt}(u) = d_1$, and by $(0, v)$ with $\operatorname{wt}(v) = d_2$.
:::

::: lean thm:rmc-uuv
:::

If one code is $\{0\}$, its distance has no meaning. For $C_2 = \{0\}$ and $C_1 \ne \{0\}$ the new code has distance $2 d_1$, and for $C_1 = \{0\}$ and $C_2 \ne \{0\}$ it has distance $d_2$.

## The recursion

::: proposition prop:rmc-recursion (Reed-Muller codes from shorter ones) {lean="none: needs the split of a Boolean polynomial by its last variable and a new numbering of the points of the cube; the proof is long"}
Let $1 \le r \le m - 1$. Then $\operatorname{RM}(r, m)$ is the code @eq:rmc-uuv for $C_1 = \operatorname{RM}(r, m - 1)$ and $C_2 = \operatorname{RM}(r - 1, m - 1)$.
:::

::: proof
Collect the terms with $x_m$ in a reduced polynomial of degree at most $r$:
$$ f = g + x_m h , $$ {#eq:rmc-split}
with $g$ and $h$ in the variables $x_1, \dots, x_{m-1}$. Then $\deg g \le r$ and $\deg h \le r - 1$, and all such $g$ and $h$ occur. In our order the first half of the points has $x_m = 0$, and there $f = g$. The second half has $x_m = 1$, and there $f = g + h$. So the word of $f$ is $(u, u + v)$, where $u$ is the word of $g$ and $v$ is the word of $h$.
:::

@fig:rmc-recursion shows how all codes grow from the two sides of a triangle.

::: figure fig:rmc-recursion {fig=d5-rmc-recursion width=1}
The codes $\operatorname{RM}(r, m)$ for $m \le 5$. Each code inside the triangle is the $(u \mid u + v)$ code of the two codes above it, $u$ from the right and $v$ from the left. The left side has the repetition codes and the right side the full spaces.
:::

::: theorem thm:rmc-distance (Minimum distance) {lean="none: rests on prop:rmc-recursion"}
For $0 \le r \le m$ the minimum distance of $\operatorname{RM}(r, m)$ is $2^{m-r}$.
:::

::: proof
Use induction on $m$. For $r = 0$ the code is the repetition code of length $2^m$, with distance $2^m$. For $r = m$ it is $\mathbb{F}_2^{2^m}$, with distance 1. Now let $1 \le r \le m - 1$. By the induction hypothesis the two shorter codes in @prop:rmc-recursion have the distances $2^{m-1-r}$ and $2^{m-r}$. So $d = \min(2 \cdot 2^{m-1-r}, 2^{m-r}) = 2^{m-r}$ by @thm:rmc-uuv.
:::

So $\operatorname{RM}(1, 5)$ is a $[32, 6, 16]$ code and corrects 7 errors by @thm:chan-correct-detect. The code $\operatorname{RM}(2, 5)$ is a $[32, 16, 8]$ code and corrects 3. The word of the monomial $x_1 x_2 \cdots x_r$ has the weight $2^{m-r}$, and its ones form a subcube as in @fig:rmc-cube.

## The dual code

::: theorem thm:rmc-dual (The dual is a Reed-Muller code)
For $0 \le r \le m$ the dual code of $\operatorname{RM}(r, m)$ is $\operatorname{RM}(m - r - 1, m)$.
:::

::: proof
Let $f$ and $g$ be reduced polynomials with $\deg f \le r$ and $\deg g \le m - r - 1$. Multiply them and replace every $x_i^2$ by $x_i$. This does not change the values, and it does not raise the degree. So the function $fg$ has degree at most $m - 1$. By @lem:rmc-sum the sum of all its values is 0. This sum is the dot product of the words of $f$ and $g$. So $\operatorname{RM}(m - r - 1, m)$ lies in the dual code.

The dual code has dimension $2^m - \sum_{i \le r} \binom{m}{i} = \sum_{i \ge r+1} \binom{m}{i}$ by @thm:lcod-dual-dimension. Replace $i$ by $m - i$: this is $\sum_{i \le m - r - 1} \binom{m}{i}$, the dimension of $\operatorname{RM}(m - r - 1, m)$. So the two codes are equal.
:::

::: lean thm:rmc-dual
:::

For $m = 2r + 1$ we have $m - r - 1 = r$, so the code $\operatorname{RM}(r, 2r + 1)$ is self-dual (@def:lcod-self-dual). Examples are $\operatorname{RM}(1, 3)$ and $\operatorname{RM}(2, 5)$.

::: proposition prop:rmc-extended-hamming (The extended Hamming codes) {lean="none: rests on prop:hgol-modify"}
Let $m \ge 2$. Then $\operatorname{RM}(m - 2, m)$ is the extended code of the binary Hamming code $\operatorname{Ham}(m, 2)$. The parity bit is the letter at the point 0.
:::

::: proof
By @thm:rmc-dual a word $c$ lies in $\operatorname{RM}(m - 2, m)$ exactly when it is orthogonal to the words of $1, x_1, \dots, x_m$. For the words $x_1, \dots, x_m$ this says that the vector $\sum_{x \ne 0} c(x) \, x$ is 0. The letter at the point 0 does not occur here. So the other $2^m - 1$ letters form a word of the code whose check matrix has all nonzero vectors as columns. This is $\operatorname{Ham}(m, 2)$ (@def:hgol-hamming). The word 1 says that the sum of all letters is 0, so $c(0)$ is the parity bit of the other letters.
:::

For $m = 2$ this is the repetition code of length 4, the extended code of $\operatorname{Ham}(2, 2)$.

::: check chk:rmc-plotkin
1. Give the parameters of $\operatorname{RM}(3, 7)$ and of its dual code.
2. Let $C_1$ be a $[24, 12, 8]$ code and $C_2$ a $[24, 1, 24]$ code. Find the parameters of the code @eq:rmc-uuv.
3. Which of the codes $\operatorname{RM}(r, 4)$ lie inside their dual code?
:::
