---
title: The converse
---

The height theorem bounds the height of a prime by the number of generators of an ideal over which it is minimal. The bound is reached by some ideal.

::: theorem thm:kpit-converse (Converse of the height theorem)
Let $A$ be a Noetherian ring and $\mathfrak{p}$ a prime of height $n$.

1. There are $x_1, \dots, x_n \in \mathfrak{p}$ such that $\mathfrak{p}$ is minimal over $(x_1, \dots, x_n)$. They can be chosen so that, for each $i \le n$, every prime minimal over $(x_1, \dots, x_i)$ has height $i$.
2. If $(A, \mathfrak{m})$ is local of dimension $d$, there are $x_1, \dots, x_d \in \mathfrak{m}$ with $\operatorname{rad}(x_1, \dots, x_d) = \mathfrak{m}$.
:::

::: proof
1. Put $I_i = (x_1, \dots, x_i)$, with $I_0 = (0)$. We choose $x_1, \dots, x_n$ in turn, so that every prime minimal over $I_i$ has height $i$. For $i = 0$ these are the minimal primes of $A$, of height $0$. Let $1 \le i \le n$, and let $\mathfrak{q}_1, \dots, \mathfrak{q}_s$ be the primes minimal over $I_{i - 1}$. There are finitely many by @thm:prsp-components. Each has height $i - 1 < n$, so $\mathfrak{p} \not\subseteq \mathfrak{q}_j$. By @prop:kpit-avoidance there is $x_i \in \mathfrak{p}$ outside every $\mathfrak{q}_j$.

Let $\mathfrak{q}$ be minimal over $I_i$. It contains $I_{i - 1}$, so it contains some $\mathfrak{q}_j$, by @prop:prsp-minimal-exist. It contains $x_i$ too, so $\mathfrak{q} \neq \mathfrak{q}_j$ and $\operatorname{ht}(\mathfrak{q}) \ge \operatorname{ht}(\mathfrak{q}_j) + 1 = i$. By @thm:kpit-height, $\operatorname{ht}(\mathfrak{q}) \le i$.

At the end $I_n \subseteq \mathfrak{p}$, so $\mathfrak{p}$ contains a prime $\mathfrak{q}$ minimal over $I_n$, of height $n$. If $\mathfrak{q} \neq \mathfrak{p}$, then $\operatorname{ht}(\mathfrak{p}) \ge n + 1$. So $\mathfrak{p} = \mathfrak{q}$ is minimal over $I_n$.

2. By @cor:kpit-local-finite, $d = \operatorname{ht}(\mathfrak{m})$ is finite. Apply part 1 to $\mathfrak{m}$. Every prime lies in $\mathfrak{m}$, so $\mathfrak{m}$ is the only prime that contains $(x_1, \dots, x_d)$, and that ideal has radical $\mathfrak{m}$.
:::

::: lean thm:kpit-converse
:::

The proof chooses each $x_i$ by prime avoidance, as @fig:kpit-converse shows. Part 1 does not say that $\mathfrak{p}$ is the radical of $(x_1, \dots, x_n)$. Other primes may be minimal over it too, as for the twisted cubic in @sec:kpit-examples. The elements of part 2 are a system of parameters, a notion that Chapter 9 studies.

::: figure fig:kpit-converse {fig=a7-kpit-converse width=0.9}
Choosing generators one at a time in $k[x, y, z]$ for $\mathfrak{p} = (x, y, z)$, of height $3$. The first element $x_1 = x$ cuts out a plane. The second, $x_2 = y$, avoids the minimal prime $(x)$ and cuts out a line. The third, $x_3 = z$, avoids $(x, y)$ and leaves the origin.
:::

Together with @thm:kpit-height, the theorem describes the height without chains. In a Noetherian ring, the height of a prime $\mathfrak{p}$ is the least $n$ such that $\mathfrak{p}$ is minimal over an ideal with $n$ generators.

::: check chk:kpit-converse
1. In $k[x, y]$, the prime $(x, y)$ has height $2$. Is $x_1 = x$, $x_2 = x + y^2$ a valid choice in the proof?
2. Can $x_2 = x^2$ follow $x_1 = x$ in the proof for $\mathfrak{p} = (x, y)$? Why not?
:::
