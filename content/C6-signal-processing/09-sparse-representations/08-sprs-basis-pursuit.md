---
title: Basis pursuit
---

The number $\lVert x \rVert_0$ is not convex and not continuous in $x$. The 1-norm is both, and it also prefers sparse vectors. @fig:sprs-balls shows why in the plane. We enlarge the ball of a norm until it touches the line of the solutions of one equation. The ball of the 1-norm has its corners on the axes, and it usually touches with a corner.

::: figure fig:sprs-balls {fig=c6-sprs-balls width=0.95}
The smallest balls of the 1-norm, the Euclidean norm and the max norm that touch the line $x_1 + 2x_2 = 2$. They touch it at $(0, 1)$, $(0.4, 0.8)$ and $(\frac23, \frac23)$. Only the first point has an entry $0$.
:::

::: definition def:sprs-basis-pursuit (Basis pursuit)
Let $A$ be a dictionary and $y \in \mathbb{K}^m$. **Basis pursuit** is the problem
$$ \text{minimize } \lVert x \rVert_1 \quad \text{subject to} \quad Ax = y . $$ {#eq:sprs-basis-pursuit}
:::

It has a solution for every $y$: some representation $z$ exists, and the search can be limited to the compact set of the $x$ with $Ax = y$ and $\lVert x \rVert_1 \le \lVert z \rVert_1$. For $\mathbb{K} = \mathbb{R}$ it is a linear program. Write $x = u - v$ with $u, v \ge 0$ and solve
$$ \text{minimize } \sum_j (u_j + v_j) \quad \text{subject to} \quad Au - Av = y , \ \ u, v \ge 0 . $$ {#eq:sprs-lp}
In a solution $u_j$ and $v_j$ are not both positive, because we could subtract the smaller one from both. So $\sum_j (u_j + v_j) = \lVert x \rVert_1$ (@exr:sprs-lp). The simplex method ends at an extreme point, and there the columns that belong to positive entries are independent (@prop:lpsx-bfs-extreme). So it returns a solution $x$ with at most $m$ nonzero entries.

## A certificate

How do we prove that a given $x$ solves basis pursuit? One vector $\nu \in \mathbb{R}^m$ is enough. For real $x$ let $\operatorname{sign}(x_S)$ be the vector of the signs of the entries with indices in $S$.

::: proposition prop:sprs-dual-certificate (Dual certificate)
Let $\mathbb{K} = \mathbb{R}$, $y = Ax$ and $S = \operatorname{supp} x$. Suppose that the columns of $A_S$ are independent, and that there is a vector $\nu \in \mathbb{R}^m$ with
$$ A_S^{\mathsf T} \nu = \operatorname{sign}(x_S) \quad \text{and} \quad |\langle a_j, \nu \rangle| < 1 \ \text{ for } j \notin S . $$ {#eq:sprs-certificate}
Then $x$ is the only solution of basis pursuit for $y$.
:::

Such a vector is a **dual certificate** for $x$. The plan of the proof is short. Every $z$ with $Az = y$ satisfies $\langle \nu, y \rangle = \sum_j z_j \langle a_j, \nu \rangle \le \lVert z \rVert_1$, and for $z = x$ both sides are equal. @exr:sprs-certificate asks for the details and for the uniqueness. With $\le$ in place of $<$, the same argument shows that $x$ is a solution, but perhaps not the only one. The name comes from duality. The vector $\nu$ is a feasible point of the dual program, which maximizes $\langle \nu, y \rangle$ subject to $|\langle a_j, \nu \rangle| \le 1$ for all $j$.

::: example ex:sprs-certificate (Two vectors with the same support)
Let the columns of $A$ be $a_1 = (1, 0)$, $a_2 = (0, 1)$ and $a_3 = \frac15 (3, 4)$.

First let $x = (1, 0, 1)$. We need $\langle a_1, \nu \rangle = 1$ and $\langle a_3, \nu \rangle = 1$. So $\nu_1 = 1$ and $\frac35 + \frac45 \nu_2 = 1$, which gives $\nu = (1, \frac12)$. Then $\langle a_2, \nu \rangle = \frac12 < 1$. So $\nu$ is a dual certificate, and $x$ is the only solution of basis pursuit for $y = Ax = (\frac85, \frac45)$.

Now let $x = (-1, 0, 1)$. We need $\nu_1 = -1$ and $-\frac35 + \frac45 \nu_2 = 1$, so $\nu = (-1, 2)$, and $\langle a_2, \nu \rangle = 2$ is too large. In fact $y = Ax = (-\frac25, \frac45)$ has the representation $(-\frac25, \frac45, 0)$ with the 1-norm $\frac65$, and $\lVert x \rVert_1 = 2$. Basis pursuit does not find this $x$.
:::

So the signs matter, and not only the support. The coherence here is $\mu = \frac45$, and $\frac12(1 + \frac1\mu) = 1.125$. The next theorem promises nothing for two nonzero entries, and the example shows that it cannot.

## Recovery from coherence

::: theorem thm:sprs-basis-pursuit (Exact recovery by basis pursuit)
Let $A$ be a dictionary over $\mathbb{R}$ or $\mathbb{C}$ with coherence $\mu > 0$, and let $k = \lVert x \rVert_0 < \frac12 \big( 1 + \frac1\mu \big)$. Then $x$ is the only solution of basis pursuit for $y = Ax$. It is also the only sparsest representation of $y$.
:::

::: proof
Let $Az = Ax$ with $z \ne x$, and let $h = z - x$. Then $Ah = 0$ and $h \ne 0$. Let $S = \operatorname{supp} x$. For $j \in S$ we have $|x_j + h_j| \ge |x_j| - |h_j|$, and for $j \notin S$ we have $|x_j + h_j| = |h_j|$. So
$$ \lVert z \rVert_1 \ge \lVert x \rVert_1 - \sum_{j \in S} |h_j| + \sum_{j \notin S} |h_j| = \lVert x \rVert_1 + \lVert h \rVert_1 - 2 \sum_{j \in S} |h_j| . $$ {#eq:sprs-bp-step}
By @lem:sprs-null-vector, $\sum_{j \in S} |h_j| \le \frac{k\mu}{1 + \mu} \lVert h \rVert_1$. The condition on $k$ says that $k\mu < \frac12 (1 + \mu)$. So the sum is less than $\frac12 \lVert h \rVert_1$, and $\lVert z \rVert_1 > \lVert x \rVert_1$. The last claim is @thm:sprs-uniqueness.
:::

The proof needs only that each nonzero $h$ in the null space has less than half of its 1-norm on $S$. Chapter 10 makes this a definition and checks it for random matrices.

So under one condition on $k$ and $\mu$ the greedy method, basis pursuit and the exhaustive search give the same answer. Beyond the condition they differ. @fig:sprs-recovery shows an experiment with the $128$ spikes and cosines in $\mathbb{R}^{64}$. For each $k$ we made $50$ random vectors with $k$ nonzero entries of random signs and of sizes between $1$ and $2$, and gave $y = Ax$ to both methods.

::: figure fig:sprs-recovery {fig=c6-sprs-recovery width=0.72}
The share of the $50$ random vectors that each method finds, against the number $k$ of nonzero entries, for $64$ spikes and $64$ cosines. The dashed line marks $k = 3$, the limit of the two theorems.
:::

Both methods find all vectors for $k \le 9$, three times the limit of the theorems. At $k = 20$ the greedy method finds $23$ of the $50$ vectors, and basis pursuit still finds all. At $k = 25$ the numbers are $0$ and $26$. This order is not a law. With entries of different scales the greedy method does better, because the large entries are found first.

The greedy method is much faster. Its $k$ steps cost about $2kmN$ operations. For the simplex method one step alone costs about $2mN$ operations on the table of the program, and it needs at least as many steps as the solution has entries outside the first basis.

If $y$ has noise, the constraint $Ax = y$ is too strict. A penalty takes its place, and the problem becomes the [[lasso]] (@def:prox-lasso), which C4 solves with proximal methods. Section 10.4 bounds its error for sparse vectors.

::: check chk:sprs-basis-pursuit
1. What does basis pursuit return if the columns of $A$ are an orthonormal basis?
2. Let $\nu$ satisfy @eq:sprs-certificate for $x$. For which other vectors is it a certificate?
3. Let $\mathbb{K} = \mathbb{R}$, and let $x$ be the only solution of basis pursuit for $y = Ax$. Show that the columns of $A_S$ with $S = \operatorname{supp} x$ are independent.
:::
