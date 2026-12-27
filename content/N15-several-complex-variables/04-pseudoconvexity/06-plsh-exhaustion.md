---
title: Smooth exhaustion functions
---

The function $\lvert z \rvert^2 - \log d_\Omega(z)$ is continuous, but it is not smooth. It has a corner where two boundary points are equally near. In Chapters 5 and 6 we need a function with derivatives of all orders and a positive definite Levi form. We also want to choose what happens near a given compact set. The next theorem gives both.

::: theorem thm:plsh-exhaustion (Smooth strictly plurisubharmonic exhaustion) {lean="none: not in Mathlib"}
Let $\Omega \subseteq \mathbb{C}^n$ be a pseudoconvex domain, $K \subseteq \Omega$ compact and $U \subseteq \Omega$ open with $\hat K_\Omega^{\mathrm{psh}} \subseteq U$. Then there is a real function $p \in C^\infty(\Omega)$ with these properties.

1. $L_p(z; w) > 0$ for all $z \in \Omega$ and $w \in \mathbb{C}^n \setminus \{0\}$.
2. The set $\{ z \in \Omega : p(z) \le c \}$ is compact for each $c \in \mathbb{R}$.
3. $p < 0$ on $K$, and $p > 0$ on $\Omega \setminus U$.
:::

The sets $K$ and $U$ may be empty, and $U$ may come up to the boundary of $\Omega$. In @fig:plsh-exhaustion we see sublevel sets for a plane domain.

::: figure fig:plsh-exhaustion {fig=n15-plsh-exhaustion width=0.7}
The domain $\Omega$ of all $z \in \mathbb{C}$ with $\lvert z \rvert < 2$ and $\lvert z - 1 \rvert > \frac12$, and level lines of $p(z) = \lvert z \rvert^2 - \log d_\Omega(z)$ for four values. The larger the value, the closer the line comes to both boundary circles.
:::

The proof has two steps. Step 1 finds a continuous function with properties 2 and 3: for each bad point there is a function in $\operatorname{PSH}(\Omega)$ that is large at this point, and finitely many of them are enough. Step 2 makes the function smooth on larger and larger sets, with a sum of convex functions.

::: proof
**Step 1: a continuous function.** Let $p_0$ be a continuous plurisubharmonic exhaustion function of $\Omega$. We subtract a constant, so that $p_0 < 0$ on $K$. The sets
$$ L = \{ p_0 \le 2 \} \qquad \text{and} \qquad L' = \{ z \in \Omega \setminus U : p_0(z) \le 0 \} $$
are compact. We look for a continuous function $u_1$ that is plurisubharmonic on a neighborhood of $L$, with $u_1 < 0$ on $K$ and $u_1 > 0$ on $L'$.

Let $x \in L'$. Then $x \notin \hat K_\Omega^{\mathrm{psh}}$. So there is $v \in \operatorname{PSH}(\Omega)$ with $v(x) > 0$ and $v < 0$ on $K$, after we subtract a constant. (For $K = \emptyset$ take $v = 1$.) Replace $v$ by $\max(v, -1)$, which is locally bounded. For small $\varepsilon$ the mollified function $v_\varepsilon$ of @eq:plsh-psh-mollified is continuous and plurisubharmonic on a neighborhood of $L$, and $v_\varepsilon(x) \ge v(x) > 0$. The compact sets $\{ z \in K : v_\varepsilon(z) \ge 0 \}$ decrease as $\varepsilon \to 0$, and no point lies in all of them. So one of them is empty. We fix such an $\varepsilon$. The function $v_\varepsilon$ is negative on $K$ and positive on a neighborhood of $x$.

Finitely many of these neighborhoods cover $L'$. Let $u_1$ be the maximum of the finitely many functions, or $u_1 = -1$ if $L' = \emptyset$. Choose $C \ge 1$ with $u_1 \le C$ on $L$, and let
$$ u = \max(u_1, C p_0) \ \text{ on } \{ p_0 < 2 \} , \qquad u = C p_0 \ \text{ on } \{ p_0 > 1 \} . $$ {#eq:plsh-glued-exhaustion}
For $1 < p_0 < 2$ we have $u_1 \le C < C p_0$, so the two definitions agree. Hence $u$ is continuous and plurisubharmonic on $\Omega$. The set $\{ u \le c \}$ is a closed subset of the compact set $\{ p_0 \le c / C \}$. On $K$ both functions are negative, so $u < 0$. On $\Omega \setminus U$ we have $u \ge u_1 > 0$ if $p_0 \le 0$, and $u \ge C p_0 > 0$ if not.

**Step 2: a smooth function.** Let $K_j = \{ u \le j \}$ for $j = 0, 1, 2, \ldots$, and choose $\eta \in (0, 1]$ with $u < -\eta$ on $K$. For each $j$ there is $v_j \in C^\infty(\Omega)$ such that near $K_j$
$$ u < v_j < u + \eta , \qquad v_j \text{ is strictly plurisubharmonic} . $$ {#eq:plsh-local-smooth}
To find it, replace $u$ by 0 outside $K_{j+1}$, mollify the result with a small $\varepsilon$, and add $\varepsilon (1 + \lvert z \rvert^2)$. Near $K_j$ the mollified function is at least $u$ and plurisubharmonic by @prop:plsh-calculus, and it tends to $u$ uniformly there, since $u$ is continuous.

Let $\chi \in C^\infty(\mathbb{R})$ be 0 for $t \le 0$ with $\chi' > 0$ and $\chi'' > 0$ for $t > 0$. For example, let $\chi$ be the function with $\chi(0) = \chi'(0) = 0$ and $\chi''(t) = e^{-1/t}$ for $t > 0$. We put
$$ p = v_0 + \sum_{j=1}^\infty a_j \, \chi(v_j + 1 - j) $$ {#eq:plsh-smooth-sum}
with numbers $a_j > 0$ that we choose below. Let $q_m$ be the sum of $v_0$ and the terms with $j \le m$.

*The sum is locally finite.* Near $K_{j-2}$ we have $v_j + 1 - j < u + 2 - j$, and on $K_{j-2}$ the right side is at most 0. So the term with the index $j$ is 0 near $K_{j-2}$, and $p = q_{m+1}$ near $K_m$.

*The choice of $a_m$.* We claim that $a_1, a_2, \ldots$ can be chosen so that for each $m$
$$ q_m > u \ \text{ and } \ q_m \text{ is strictly plurisubharmonic, on a neighborhood of } K_m . $$ {#eq:plsh-induction}
For $m = 0$ this is @eq:plsh-local-smooth. Let it be true for $m - 1$ on the neighborhood $N$ of $K_{m-1}$. The function $\chi(v_m + 1 - m)$ is nonnegative and plurisubharmonic near $K_m$. So on $N \cap K_m$ the claim for $q_m$ is true with each $a_m > 0$. On the compact set $K_m \setminus N$ we have $u > m - 1$, so $v_m + 1 - m > 0$. There $\chi(v_m + 1 - m)$ is positive, and by @eq:plsh-levi-chi its Levi form is at least $\chi'(v_m + 1 - m) \, L_{v_m}$. This is positive for $\lvert w \rvert = 1$, so it has a positive minimum. Hence @eq:plsh-induction holds on $K_m \setminus N$ if $a_m$ is large. Both properties are open conditions, so they hold near $K_m$.

*The properties of $p$.* By the last two points $p > u$ and $p$ is strictly plurisubharmonic on $\Omega$. The set $\{ p \le c \}$ is closed in $\Omega$ and lies in the compact set $\{ u \le c \}$, so it is compact. On $\Omega \setminus U$ we have $p > u > 0$. On $K$ we have $v_1 < u + \eta < 0$ and $p = v_0 + a_1 \chi(v_1) = v_0 < u + \eta < 0$.
:::

::: corollary cor:plsh-hull (The hull is compact) {lean="none: not in Mathlib"}
Let $\Omega \subseteq \mathbb{C}^n$ be pseudoconvex, $K \subseteq \Omega$ compact and $x \in \Omega \setminus \hat K_\Omega^{\mathrm{psh}}$. Then there is a strictly plurisubharmonic exhaustion function $p \in C^\infty(\Omega)$ with $p < 0$ on $K$ and $p(x) > 0$. The hull $\hat K_\Omega^{\mathrm{psh}}$ is compact.
:::

::: proof
Use the theorem with $U = \Omega \setminus \{ x \}$. The open neighborhood $\{ p > 0 \}$ of $x$ does not meet the hull. So the hull is closed in $\Omega$. It lies in a compact subset of $\Omega$ by @thm:plsh-pseudoconvex.
:::

So in a pseudoconvex domain the hull does not change if we test it with smooth functions only.

::: check chk:plsh-exhaustion
1. Where does Step 1 use that $\hat K_\Omega^{\mathrm{psh}} \subseteq U$?
2. Take $\Omega = \mathbb{C}^n$ and $K = \overline{B}(0, 1)$, and let $U$ be the open ball of radius 2. Give a function $p$ as in the theorem.
3. Why is the term $a_j \, \chi(v_j + 1 - j)$ of class $C^\infty$ on all of $\Omega$, although we know $v_j$ only near $K_j$?
:::
