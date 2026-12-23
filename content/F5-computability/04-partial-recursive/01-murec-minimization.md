---
title: "Unbounded search"
---

Bounded minimization of Chapter 3 searches for the least $y \le z$ with a property, and reports $z + 1$ when there is none. It always stops. Many searches in mathematics come with no bound known in advance: the least $y$ with $y^2 > x$ has the bound $x + 1$, but the least counterexample to a conjecture has none. Drop the bound, and the search may run for ever.

::: definition def:murec-minimization (Minimization)
Let $f \colon \mathbb{N}^{k + 1} \rightharpoonup \mathbb{N}$ be a partial function. The **minimization** of $f$ is the partial function $\mathbb{N}^k \rightharpoonup \mathbb{N}$
$$ x \mapsto \mu y \, [\, f(x, y) = 0 \,], $$ {#eq:murec-mu}
whose value at $x = (x_1, \dots, x_k)$ is the number $y$ such that $f(x, y) = 0$ and $f(x, z)$ is defined and nonzero for every $z < y$. If there is no such $y$, the value is undefined. For a relation $P \subseteq \mathbb{N}^{k + 1}$ we write $\mu y \, [\, P(x, y) \,]$ for $\mu y \, [\, \overline{\operatorname{sg}}(\chi_P(x, y)) = 0 \,]$, the least $y$ with $P(x, y)$.
:::

::: lean def:murec-minimization
:::

The operator $\mu$ is also called the μ operator, or unbounded search. The value is found by the obvious algorithm: compute $f(x, 0)$, $f(x, 1)$, $f(x, 2)$, and so on in turn, and stop at the first value $0$. The definition says exactly what this algorithm returns. Its value is undefined in two cases, drawn in @fig:murec-search:

1. every $f(x, y)$ is defined and none is $0$, so the search never stops;
2. some $f(x, z)$ is undefined before the first $0$ is reached, so the computation of $f(x, z)$ never stops and the search never gets past $z$.

The second case is not a technicality. An algorithm cannot skip $f(x, z)$, because it cannot know that the computation of $f(x, z)$ will never end. A $\mu$ that looked past undefined values would decide whether a program halts. Let $g(e, 0)$ be $0$ when the program $P_e$ halts on the input $e$ and undefined otherwise. A program computes this by running $P_e$ on $e$ and then writing $0$. Let $g(e, 1) = 0$. (Chapter 6 builds the universal program that runs $P_e$.) A search that skipped undefined values would return $0$ when $P_e$ halts on $e$ and $1$ when it does not. Chapter 6 proves that no program does that.

::: figure fig:murec-search {fig=f5-murec-search width=1.0}
Two searches. Above, $\mu y \, [\, (x + 1) \mathbin{\dot -} (y + 1)^2 = 0 \,]$ at $x = 10$: the values $10$, $7$, $2$, $0$ for $y = 0, 1, 2, 3$, so the search stops at $3$, the integer square root of $10$. Below, a function that is $2$ at $y = 0$, undefined at $y = 1$ and $0$ at $y = 2$: the search waits for ever at $y = 1$, and the minimization is undefined, although $f(x, 2) = 0$.
:::

A few examples show the range of the operator.

- The integer square root $\lfloor \sqrt{x} \rfloor$ is $\mu y \, [\, (y + 1)^2 > x \,]$, the upper search of @fig:murec-search. It is total, and it is primitive recursive too, since the search stops at $y \le x$ (@exr:murec-isqrt).
- $\mu y \, [\, x + y = 3 \,]$ is $3 - x$ for $x \le 3$ and undefined for $x > 3$.
- $\mu y \, [\, x + 1 = 0 \,]$ is undefined for every $x$: it is the empty function, with the empty domain.
- $\mu y \, [\, 2y = x \,]$ is $x / 2$ for even $x$ and undefined for odd $x$. It inverts $y \mapsto 2y$, and @prop:murec-inverse does the same for every strictly increasing function.

When the property $P$ is decidable and some $y$ with $P(x, y)$ exists for every $x$, the search always stops, and $x \mapsto \mu y \, [\, P(x, y) \,]$ is total. The search then needs no bound written in advance, only a proof that it ends. The Ackermann-Péter function of Chapter 3 is of this kind: its graph is a primitive recursive predicate (@exr:prec-ackermann-graph), so $A(m, n) = \mu v \, [\, G(m, n, v) \,]$ for the primitive recursive predicate $G(m, n, v)$: "$A(m, n) = v$". The search stops because $A$ is total. No primitive recursive function bounds this search, by @thm:prec-ackermann-not-pr.

::: check chk:murec-minimization
1. Compute $\mu y \, [\, y^2 \ge x \,]$ for $x = 0, 1, 5, 9$.
2. Let $f(x, y) = 1$ for $y < x$ and $f(x, y)$ undefined for $y \ge x$. Where is $\mu y \, [\, f(x, y) = 0 \,]$ defined?
3. Why does the integer square root need no unbounded search?
:::
