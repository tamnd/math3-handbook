---
title: Codes from polynomials
---

Two points determine a line, and $k$ points determine a polynomial of degree less than $k$. If we send more than $k$ points of the graph, there is redundancy, and the graph can survive some errors.

::: example ex:rsb-f13 (Two errors on a cubic)
The polynomial of @fig:rsb-opening is $f = x^3 + 3x^2 + 1$ over $\mathbb{F}_{13}$. Its values at $1, 2, \dots, 12$ are
$$ 5, \ 8, \ 3, \ 9, \ 6, \ 0, \ 10, \ 3, \ 11, \ 1, \ 5, \ 3 . $$
The receiver gets 2 in place of 9 at $x = 4$, and 6 in place of 11 at $x = 9$. The cubic $f$ agrees with 10 of the 12 received values. Another polynomial of degree at most 3 agrees with $f$ in at most 3 points. So it agrees with at most $3 + 2 = 5$ of the received values, and $f$ is the only good candidate.
:::

## Values at chosen points

::: definition def:rsb-evaluation (Evaluation code)
Let $\alpha_1, \dots, \alpha_n$ be distinct elements of $\mathbb{F}_q$, and let $L$ be a subspace of $\mathbb{F}_q[x]$. The **evaluation code** of $L$ at these points is
$$ \{ (f(\alpha_1), f(\alpha_2), \dots, f(\alpha_n)) : f \in L \} \subseteq \mathbb{F}_q^n . $$
:::

::: lean def:rsb-evaluation
:::

The points are distinct, so $n \le q$. The element 0 is allowed as a point. The map $f \mapsto (f(\alpha_1), \dots, f(\alpha_n))$ is linear, so an evaluation code is a linear code. For the space of all polynomials of degree less than $n$ the code is $\mathbb{F}_q^n$, by interpolation: each word belongs to exactly one [[interpolating-polynomial|interpolating polynomial]] of degree less than $n$ (@prop:dual-lagrange). So every linear code of length $n \le q$ is an evaluation code. The good ones come from a good choice of $L$.

In this chapter "degree less than $k$" includes the polynomial 0.

::: algorithm alg:rsb-encode (Encoding by evaluation)
1. input: points $\alpha_1, \dots, \alpha_n$, nonzero multipliers $v_1, \dots, v_n$ and a message $m_0, \dots, m_{k-1}$
2. for $i = 1, \dots, n$:
3. set $y \leftarrow 0$, then $y \leftarrow y \alpha_i + m_j$ for $j = k - 1, \dots, 0$
4. $c_i \leftarrow v_i y$
5. output: $c$
:::

::: lean alg:rsb-encode
:::

The multipliers come in Section 7.2, and here they are all 1. Step 3 is the rule of Horner. The function `Encode` in `examples/D5/rs` uses at most $kn$ additions and $(k + 1) n$ multiplications in $\mathbb{F}_q$.

::: check chk:rsb-opening
1. A polynomial of degree at most 1 over $\mathbb{F}_5$ has the values $4, 2, 0$ at $1, 2, 3$. Find its value at 4.
2. In @ex:rsb-f13, how many wrong values can the same argument allow?
3. Which code is the evaluation code of the constant polynomials at $n$ points?
:::
