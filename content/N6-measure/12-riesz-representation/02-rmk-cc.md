---
title: Continuous functions with compact support
---

The [[function-support|support]] $\operatorname{supp} f$ of a function $f : X \to \mathbb{R}$ is the closure of the set $\{f \ne 0\}$. For example, the tent $\max(0, 1 - |x|)$ on $\mathbb{R}$ has support $[-1, 1]$.

::: definition def:rmk-cc (Continuous functions with compact support)
$C_c(X)$ is the set of the continuous functions $f : X \to \mathbb{R}$ whose support is compact. Its elements are the **continuous functions with compact support**.
:::

Since $\operatorname{supp}(f + g) \subseteq \operatorname{supp} f \cup \operatorname{supp} g$, and closed subsets of compact sets are compact, $C_c(X)$ is a vector space. It also holds $\max(f, g)$ and $\min(f, g)$ for $f, g \in C_c(X)$, and $f g$ for any continuous $g$. So the tent is in $C_c(\mathbb{R})$, and $e^{-x^2}$ is not. If $X$ is compact, $C_c(X)$ is the space of all continuous functions on $X$.

For a compact set $K$, an open set $U$ and a function $f$, we write $K \prec f$ when $f \in C_c(X)$, $0 \le f \le 1$ and $f = 1$ on $K$. We write $f \prec U$ when $f \in C_c(X)$, $0 \le f \le 1$ and $\operatorname{supp} f \subseteq U$. In a metric space, for $K \subseteq V$ with $V \ne X$ open, the function
$$ f(x) = \frac{d(x, X \setminus V)}{d(x, X \setminus V) + d(x, K)} $$
is $1$ on $K$ and $0$ outside $V$. If the closure of $V$ is compact and lies in $U$, then $K \prec f \prec U$, as in @fig:rmk-urysohn.

::: figure fig:rmk-urysohn {fig=n6-rmk-urysohn width=0.95}
The compact set $K = [0, 1] \cup [2, 2.5]$ (thick), the open set $U = (-0.5, 1.4) \cup (1.7, 3.2)$ (shaded), and the function $f$ of the formula above for $V = (-0.3, 1.25) \cup (1.85, 2.9)$. Its support $[-0.3, 1.25] \cup [1.85, 2.9]$ is compact and lies in $U$, so $K \prec f \prec U$.
:::

In a locally compact Hausdorff space there need not be a metric, and we use the one-point compactification $X^*$ instead.

::: theorem thm:rmk-urysohn-lch (Urysohn's lemma for locally compact spaces)
Let $K \subseteq U \subseteq X$ with $K$ compact and $U$ open.

1. There is an open set $V$ with compact closure $\overline{V}$ and $K \subseteq V \subseteq \overline{V} \subseteq U$.
2. There is a function $f$ with $K \prec f \prec U$.
:::

::: proof
1. Each $x \in K$ lies in an open set $W_x$ that lies in a compact set $C_x$. Finitely many $W_x$ cover $K$. Let $W$ be their union and $C$ the union of the corresponding $C_x$, a compact set with $K \subseteq W \subseteq C$. By @thm:tcpt-one-point, $X^*$ is a compact Hausdorff space, so it is normal by @thm:sax-compact-normal. In $X^*$ the set $K$ is closed by @thm:tcpt-compact-closed, and $X^* \setminus (W \cap U)$ is closed, since $W \cap U$ is open in $X$ and so in $X^*$. These closed sets are disjoint, so there are disjoint open sets $V \supseteq K$ and $H \supseteq X^* \setminus (W \cap U)$. The closure of $V$ in $X^*$ lies in the closed set $X^* \setminus H$, which lies in $W \cap U \subseteq C$. So this closure is closed in the compact set $C$, hence compact, and it lies in $U$.
2. The sets $K$ and $X^* \setminus V$ are disjoint and closed in $X^*$. By @thm:ury-urysohn there is a continuous $F : X^* \to [0, 1]$ with $F = 1$ on $K$ and $F = 0$ outside $V$. Let $f$ be the restriction of $F$ to $X$. Then $\{f \ne 0\} \subseteq V$, so $\operatorname{supp} f \subseteq \overline{V} \subseteq U$, and $\operatorname{supp} f$ is compact.
:::

The same tool splits a function into pieces with small supports.

::: proposition prop:rmk-partition-unity (Partitions of unity on compact sets)
Let $K$ be compact, and let $U_1, \dots, U_n$ be open sets that cover $K$. Then there are functions $h_i \prec U_i$ with $h_1 + \dots + h_n = 1$ on $K$.
:::

::: proof
Each $x \in K$ lies in some $U_i$. Part 1 of @thm:rmk-urysohn-lch, for $\{x\} \subseteq U_i$, gives an open set $W_x \ni x$ whose closure is compact and lies in $U_i$. Finitely many of the $W_x$ cover $K$. Let $F_i$ be the union of the closures of those of them that were chosen for $U_i$. It is a compact subset of $U_i$, and $K \subseteq F_1 \cup \dots \cup F_n$. By @thm:rmk-urysohn-lch there are $g_i$ with $F_i \prec g_i \prec U_i$. Let
$$ h_1 = g_1, \quad h_2 = (1 - g_1) g_2, \quad \dots, \quad h_n = (1 - g_1) \cdots (1 - g_{n-1}) g_n . $$
Then $0 \le h_i \le g_i$, so $h_i \prec U_i$. By induction on $n$, $h_1 + \dots + h_n = 1 - (1 - g_1) \cdots (1 - g_n)$. Each point of $K$ lies in some $F_i$, where $g_i = 1$, so the sum is $1$ on $K$.
:::

@fig:rmk-partition shows the functions $h_i$ for a cover of $[0, 3]$. The theorem in G1 (@thm:ury-partition) gives a partition of unity on all of a normal space. Here only $K$ is covered, and the functions have compact supports.

::: figure fig:rmk-partition {fig=n6-rmk-partition width=0.95}
The proof of @prop:rmk-partition-unity for $K = [0, 3]$ and $U_1 = (-0.5, 1.3)$, $U_2 = (0.7, 2.3)$, $U_3 = (1.7, 3.5)$ (bars). Here $g_i$ is $1$ on $F_i = [i - 1, i]$, $0$ outside $(i - 1.25, i + 0.25)$ and linear between. The functions $h_1, h_2, h_3$ have supports in $U_1, U_2, U_3$, and their sum (dashed) is $1$ on $K$.
:::

::: check chk:rmk-cc
1. Is $f(x) = 1/(1 + x^2)$ in $C_c(\mathbb{R})$?
2. Give a formula for a function $f$ on $\mathbb{R}$ with $[0, 1] \prec f \prec (-1, 2)$.
3. Let $K \prec f$ and $f \prec U$. Show that $\operatorname{supp} f$ lies between $K$ and $U$.
:::
