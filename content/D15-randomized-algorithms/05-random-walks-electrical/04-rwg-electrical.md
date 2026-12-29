---
title: Electrical networks
---

We need two laws. The law of Ohm says that the current in a wire is the drop of the voltage divided by the resistance. The node law of Kirchhoff says that at each vertex the current in equals the current out. Here both laws are definitions.

::: definition def:rwg-electrical-network (Electrical network) {lean="none: planned for Math3/D15/Ch05RandomWalks.lean"}
An **electrical network** is a finite connected graph $G = (V, E)$ without loops, perhaps with multiple edges, and a resistance $r(e) > 0$ on each edge $e$. The conductance of $e$ is $c(e) = 1/r(e)$.

1. Each edge $e$ with the ends $x$ and $y$ has two orientations, $\vec e = (x, y)$ and $-\vec e = (y, x)$. A flow is a function $\theta$ on the oriented edges with $\theta(-\vec e) = -\theta(\vec e)$. Its divergence at $x$ is $\operatorname{div}\theta(x) = \sum \theta(\vec e)$, the sum over the oriented edges that start at $x$.
2. Let $u \ne v$ be vertices. A unit flow from $u$ to $v$ is a flow with $\operatorname{div}\theta(u) = 1$, $\operatorname{div}\theta(v) = -1$ and $\operatorname{div}\theta(x) = 0$ for every other $x$. The last condition is the node law.
3. The energy of a flow is $\mathcal{E}(\theta) = \sum_{e \in E} r(e)\,\theta(\vec e)^2$, with one orientation of each edge.
4. A unit current flow from $u$ to $v$ is a unit flow $i$ for which there is a function $\varphi : V \to \mathbb{R}$, the voltage, with $i(\vec e) = c(e)\bigl(\varphi(x) - \varphi(y)\bigr)$ for each edge $e$ oriented as $(x, y)$. This is the law of Ohm.
:::

Write $c(x, y)$ for the sum of the conductances of the edges between $x$ and $y$, and $c(x) = \sum_y c(x, y)$. For a voltage $\varphi$, the node law at $x$ reads
$$ \operatorname{div} i(x) = \sum_y c(x, y)\bigl(\varphi(x) - \varphi(y)\bigr) = (L\varphi)(x) , $$ {#eq:rwg-node-law}
where $(L\varphi)(x) = c(x)\varphi(x) - \sum_y c(x, y)\varphi(y)$. For unit resistances, $c(x, y)$ is the number of edges between $x$ and $y$, and $L$ is the [[graph-laplacian|Laplacian]] $D - A$ of A1 Chapter 9. So a unit current flow from $u$ to $v$ is the same as a solution of $L\varphi = \mathbf{1}_u - \mathbf{1}_v$. At each $x \ne u, v$ we get $\varphi(x) = \sum_y Q(x, y)\varphi(y)$ with $Q(x, y) = c(x, y)/c(x)$. So the voltage is harmonic off the two poles (@def:drift-harmonic), for the walk that crosses each edge with a probability proportional to its conductance.

::: lemma lem:rwg-current (The unit current flow) {lean="none: planned for Math3/D15/Ch05RandomWalks.lean"}
For $u \ne v$ there is exactly one unit current flow $i$ from $u$ to $v$. Its voltage is unique up to an added constant.
:::

::: proof
Let $\varphi$ and $\varphi'$ be voltages of unit current flows from $u$ to $v$. Then $L(\varphi - \varphi') = 0$, so $f = \varphi - \varphi' - (\varphi(v) - \varphi'(v))$ satisfies $f(x) = \sum_y Q(x, y) f(y)$ for every $x$, and $f(v) = 0$. Here we need that $G$ is connected. By @lem:rwg-maximum with $D = V \setminus \{v\}$, $f = 0$. So $\varphi - \varphi'$ is constant, and the two currents are equal by the law of Ohm.

For the existence, view $L$ as a linear map from $\mathbb{R}^V$ to $\mathbb{R}^V$. Its image lies in the subspace $W$ of vectors with the sum $0$. Indeed, in $\sum_x (L\varphi)(x)$ each pair $x, y$ gives $c(x, y)(\varphi(x) - \varphi(y))$ and $c(y, x)(\varphi(y) - \varphi(x))$, which cancel. The argument of the first paragraph shows that $L\varphi = 0$ only for constant $\varphi$. So the kernel of $L$ has dimension $1$. By the rank-nullity theorem (@thm:rank-nullity-maps), the image has dimension $n - 1$, which is the dimension of $W$. So the image is $W$, and it contains $\mathbf{1}_u - \mathbf{1}_v$.
:::

::: definition def:rwg-effective-resistance (Effective resistance) {lean="none: planned for Math3/D15/Ch05RandomWalks.lean"}
Let $i$ be the unit current flow from $u$ to $v$, with the voltage $\varphi$. The **effective resistance** between $u$ and $v$ is $R(u, v) = \varphi(u) - \varphi(v)$. We put $R(u, u) = 0$.
:::

The unit current flow from $v$ to $u$ is $-i$, so $R(v, u) = R(u, v)$. The next identity links the resistance with the energy. For every flow $\theta$ and every function $\psi$ on $V$,
$$ \sum_{e \in E} \bigl(\psi(x) - \psi(y)\bigr)\,\theta(\vec e) = \sum_{x \in V} \psi(x)\operatorname{div}\theta(x) , $$ {#eq:rwg-parts}
where each edge $e$ is oriented as $\vec e = (x, y)$; the product on the left does not depend on this choice. To prove @eq:rwg-parts, write the right side as a sum over all oriented edges $(x, y)$ of $\psi(x)\theta(x, y)$. The two orientations of $e$ give $\psi(x)\theta(\vec e) + \psi(y)\theta(-\vec e) = (\psi(x) - \psi(y))\theta(\vec e)$. This is summation by parts. With $\theta = i$ and $\psi = \varphi$, the law of Ohm turns the left side into the energy:
$$ \mathcal{E}(i) = \sum_{e \in E} r(e)\,i(\vec e)^2 = \sum_{x} \varphi(x)\operatorname{div} i(x) = \varphi(u) - \varphi(v) = R(u, v) . $$ {#eq:rwg-energy}
In particular $R(u, v) > 0$ for $u \ne v$, since a unit flow is not $0$.

::: example ex:rwg-network (A network of five vertices)
Take unit resistances on the graph with the vertices $0, \dots, 4$ and the seven edges $01$, $02$, $12$, $13$, $23$, $24$, $34$. Connect a battery of $8$ volts to $0$ and $4$, as in @fig:rwg-network. The voltages $8, 5, 4, 3, 0$ satisfy the node law at $1$, $2$ and $3$. The currents along the edges, from the smaller vertex to the larger, are $3, 4, 1, 2, 1, 4, 3$. So $7$ units leave $0$, and the current divided by $7$ is the unit current flow. Its voltage at $0$ is $\frac{8}{7}$, so $R(0, 4) = \frac{8}{7}$.
:::

::: figure fig:rwg-network {fig=d15-rwg-network width=0.75}
The network of @ex:rwg-network, with a battery of $8$ volts. Each vertex carries its voltage, and each edge carries its current, with an arrow from the higher voltage to the lower one.
:::

Two rules make many networks simple; @fig:rwg-series shows them.

1. Series: let $w \ne u, v$ be a vertex with exactly two edges, $e_1$ to $x$ and $e_2$ to $y$. Replace $w$, $e_1$ and $e_2$ by one edge $xy$ with the resistance $r(e_1) + r(e_2)$.
2. Parallel: replace two edges between $x$ and $y$ by one edge with the conductance $c(e_1) + c(e_2)$.

Neither rule changes $R(u, v)$. In the first, the node law at $w$ gives the same current $a$ in $e_1$ and $e_2$, and the voltage drops by $(r(e_1) + r(e_2))a$. In the second, the currents for the same drop $\delta$ add to $(c(e_1) + c(e_2))\delta$. So the old voltages, without $w$ in the first case, satisfy the law of Ohm in the new network. By @lem:rwg-current, they are its voltages.

::: figure fig:rwg-series {fig=d15-rwg-series width=0.8}
Left: two resistors $r_1$ and $r_2$ in series act as one resistor $r_1 + r_2$. Middle: two resistors side by side act as one resistor with the conductance $1/r_1 + 1/r_2$. Right: the cycle $C_4$ with the chord, from $0$ to $2$, is three paths of resistances $2$, $2$ and $1$ side by side, so $R(0, 2) = \frac{1}{2}$.
:::

::: example ex:rwg-complete-resistance (The complete graph)
Take $K_n$ with unit resistances and $u \ne v$. By symmetry the voltage of the unit current flow is $a$ at $u$, $0$ at $v$ and the same value $b$ at the other $n - 2$ vertices. The node law at such a vertex $x$ reads $(b - a) + (b - 0) = 0$, since the edges from $x$ to the other vertices with the voltage $b$ carry no current. So $b = a/2$. At $u$ the current out is $a + (n - 2)(a - b) = na/2$, and it must be $1$. So $R(u, v) = a = 2/n$.
:::

The programs find resistances from the Laplacian. Put $\varphi(v) = 0$ and remove the row and the column of $v$ from $L$. By @lem:rwg-current the smaller matrix $L_v$ is invertible, and $R(u, v)$ is the entry $(u, u)$ of $L_v^{-1}$.

The unit current flow is the cheapest way to send one unit of current from $u$ to $v$. This is **Thomson's principle**.

::: proposition prop:rwg-thomson (The principle of Thomson) {lean="none: planned for Math3/D15/Ch05RandomWalks.lean"}
Let $u \ne v$, and let $i$ be the unit current flow from $u$ to $v$. For every unit flow $\theta$ from $u$ to $v$, $\mathcal{E}(\theta) \ge \mathcal{E}(i) = R(u, v)$, with equality only for $\theta = i$. So $R(u, v)$ is the least energy of a unit flow from $u$ to $v$.
:::

::: proof
Let $\eta = \theta - i$. It is a flow with $\operatorname{div}\eta = 0$ at every vertex, since $\theta$ and $i$ have the same divergence. Then
$$ \mathcal{E}(\theta) = \sum_e r(e)\bigl(i(\vec e) + \eta(\vec e)\bigr)^2 = \mathcal{E}(i) + 2\sum_e r(e)\,i(\vec e)\,\eta(\vec e) + \mathcal{E}(\eta) . $$
By the law of Ohm, $r(e)\,i(\vec e) = \varphi(x) - \varphi(y)$ for $\vec e = (x, y)$. So @eq:rwg-parts turns the middle sum into $\sum_x \varphi(x)\operatorname{div}\eta(x) = 0$. Hence $\mathcal{E}(\theta) = \mathcal{E}(i) + \mathcal{E}(\eta) \ge \mathcal{E}(i)$. Equality holds only if $\mathcal{E}(\eta) = 0$, that is $\eta = 0$, since all resistances are positive. Finally $\mathcal{E}(i) = R(u, v)$ by @eq:rwg-energy.
:::

So the energy of each unit flow is an upper bound on $R(u, v)$. For lower bounds we use cuts, as in @exr:rwg-recurrence. A consequence is **Rayleigh monotonicity**.

::: corollary cor:rwg-rayleigh (Monotonicity of Rayleigh) {lean="none: planned for Math3/D15/Ch05RandomWalks.lean"}
Let $r$ and $r'$ be resistances on the same graph $G$, with $r'(e) \le r(e)$ for each edge. Let $R$ and $R'$ be their effective resistances. Then $R'(u, v) \le R(u, v)$ for all $u$ and $v$. Also, adding an edge with any resistance to a network does not increase any effective resistance.
:::

::: proof
Let $u \ne v$, and let $i$ be the unit current flow for $r$. It is a unit flow for $r'$ as well, since the divergence does not depend on the resistances. Let $\mathcal{E}'$ be the energy for $r'$. By @prop:rwg-thomson for $r'$, and then for $r$,
$$ R'(u, v) \le \mathcal{E}'(i) = \sum_e r'(e)\,i(\vec e)^2 \le \sum_e r(e)\,i(\vec e)^2 = R(u, v) . $$
If we add an edge $f$ to $G$, extend $i$ by $i(\vec f) = 0$. This is a unit flow in the larger network with the same energy, so the same argument applies.
:::

The chord of @sec:rwg-opening lowers $R(0, 2)$ from $1$ to $\frac{1}{2}$. For walks this is not obvious: an added edge may lead the walk away, and some hitting times increase (@exr:rwg-asymmetric).

::: check chk:rwg-electrical

1. Use the series and parallel rules to find $R(0, 1)$ on $C_4$.
2. In @ex:rwg-network, check the node law at the vertex $3$.
:::
