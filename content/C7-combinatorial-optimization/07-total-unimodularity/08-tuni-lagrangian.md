---
title: Prices for the hard conditions
---

Suppose that the five things of Section 7.7 also need time: $2, 3, 2, 3, 6$ hours, and there are 7 hours. Now there are two conditions, and the table for one knapsack no longer works. What if we *sell* the hours? Each hour that we use costs $\lambda$, and we get $\lambda$ for each of the 7 hours that we do not use. Then we have a knapsack problem with one condition again, but with other values. For $\lambda = 1$ the best choice is the things 1 and 5: their value is 77, they use 8 hours, and $77 + 1 \cdot (7 - 8) = 76$. A set that keeps the time limit gets at least its own value from this game. So 76 is an upper bound for the problem with both conditions.

## The relaxation

::: definition def:tuni-lagrangian (Lagrangian relaxation) {lean="none: Mathlib has no integer programs"}
Let $X \subseteq \mathbb{Z}^n$ be nonempty, and consider the problem $\operatorname{opt} = \max \{cx : Ax \le b, \ x \in X\}$. For a row $\lambda \ge 0$ the **Lagrangian relaxation** with the prices $\lambda$ is the problem
$$ L(\lambda) = \max \{cx + \lambda (b - Ax) : x \in X\} . $$ {#eq:tuni-lagrange}
The best of these bounds is $\inf_{\lambda \ge 0} L(\lambda)$.
:::

The conditions $Ax \le b$ are the *hard* ones, and those in $X$ are the *easy* ones. The splitting is our choice. If $x \in X$ satisfies $Ax \le b$, then $\lambda (b - Ax) \ge 0$, so $\operatorname{opt} \le L(\lambda)$ for each $\lambda \ge 0$. This is weak duality, as in @thm:ldual-weak. For equations $Ax = b$ the term is 0, and the prices may have any sign.

::: example ex:tuni-lagrange (One price)
In the example $X$ has 19 points, one for each set of things that weighs at most 15. Each of them gives a line $\lambda \mapsto cx + \lambda (b - Ax)$. The function $L$ is the largest of these lines, the upper border of @fig:tuni-lagrange:
$$ L(\lambda) = \begin{cases} 78 - 5\lambda & 0 \le \lambda \le \frac14 \quad \text{(things 2, 4, 5)}, \\ 77 - \lambda & \frac14 \le \lambda \le 3 \quad \text{(things 1, 5)}, \\ 65 + 3\lambda & \lambda \ge 3 \quad \text{(things 1, 3)} . \end{cases} $$
The best price is $\lambda = 3$ with the bound 74. The linear relaxation has the value $78.8$. The best set with both conditions is $\{1, 3\}$ with the value 65. So the bound is better than the linear one, but there is still a gap.
:::

::: figure fig:tuni-lagrange {fig=c7-tuni-lagrange width=0.95}
The 19 lines of the example. Their upper border is $L(\lambda)$, with corners at $\frac14$ and 3. The dot is the best bound 74. The dashed line is the value of the linear relaxation, and the dotted line is the best value of a whole solution.
:::

## What is the best bound?

At $\lambda = 3$ the lines of the sets $\{1, 5\}$ and $\{1, 3\}$ meet. The first set uses 8 hours, one too many, and the second one uses 4 hours, three too few. The mixture $\frac34 \{1, 5\} + \frac14 \{1, 3\}$ uses exactly 7 hours, and its value is $\frac34 \cdot 77 + \frac14 \cdot 65 = 74$. This is no accident.

::: theorem thm:tuni-geoffrion (Geoffrion) {lean="none: needs the duality theorem for the integer hull"}
Let $Q = \{x : Cx \le d\}$ be a rational polyhedron, let $X = Q \cap \mathbb{Z}^n$, and let there be a point $x \in Q_I$ with $Ax \le b$. Then
$$ \inf_{\lambda \ge 0} L(\lambda) = \sup \{cx : Ax \le b, \ x \in Q_I\} . $$ {#eq:tuni-geoffrion}
If this number is finite, some $\lambda$ and some $x$ attain it. The number is at most $\operatorname{lp} = \sup \{cx : Ax \le b, \ Cx \le d\}$, and it is equal to $\operatorname{lp}$ if $Q$ is integral. For equations $Ax = b$ the same holds with free prices $\lambda$.
:::

::: proof
The integer hull is a polyhedron $Q_I = \{x : C'x \le d'\}$, by @prop:tuni-integer-hull if $Q$ is bounded, and in general by the theorem that we stated in Section 7.2. A linear function has the same supremum on $X$ and on its hull. So for all $\lambda \ge 0$
$$ L(\lambda) = \lambda b + \sup \{(c - \lambda A)x : C'x \le d'\} . $$
Let $v$ be the right side of @eq:tuni-geoffrion. For each $x \in Q_I$ with $Ax \le b$ we have $L(\lambda) \ge cx + \lambda(b - Ax) \ge cx$. So $L(\lambda) \ge v$. If $v = \infty$, we are done.

Let $v$ be finite. By @prop:pldy-duality the program $\max \{cx : Ax \le b, \ C'x \le d'\}$ attains $v$, and its dual has an optimal solution $\lambda, \mu \ge 0$ with $\lambda A + \mu C' = c$ and $\lambda b + \mu d' = v$. For this $\lambda$ and each $x \in Q_I$ we have $(c - \lambda A)x = \mu C'x \le \mu d'$. So $L(\lambda) \le \lambda b + \mu d' = v$, and the infimum is attained.

Since $Q_I \subseteq Q$, the number is at most $\operatorname{lp}$. If $Q$ is integral, then $Q_I = Q$ (for a bounded $Q$ by @prop:tuni-integer-hull; in general each nonempty face contains an integer point, so all linear functions have the same supremum on $Q$ and $Q_I$). For equations the dual unknowns $\lambda$ are free, and the proof is the same.
:::

So the bound of Lagrange is never worse than the linear relaxation (Geoffrion [@geoffrion1974]). It has a chance to be better only if the easy polyhedron is *not* integral. In the example the easy set is a knapsack, and the hull of its 19 points is smaller than its linear relaxation. If the easy part is a flow, a matching in a bipartite graph or a spanning tree, given by an integral system, then the best bound is $\operatorname{lp}$. Even then it can be a good way to *compute* $\operatorname{lp}$, because a combinatorial algorithm replaces the simplex method.

What if no point of $Q_I$ satisfies $Ax \le b$? If $X$ is finite, the lemma of Farkas gives prices for which $L(t\lambda)$ goes to $-\infty$ for $t \to \infty$. The prices prove that there is no solution.

## Finding good prices

The function $L$ is a maximum of linear functions, so it is convex. Let $\hat x$ attain $L(\lambda)$. For each $\mu \ge 0$ we have
$$ L(\mu) \ge c\hat x + \mu (b - A\hat x) = L(\lambda) + (\mu - \lambda)(b - A\hat x) . $$
So $b - A\hat x$ is a subgradient of $L$ at $\lambda$. It says what to do: if a condition is violated, raise its price, and if there is room, lower it. The *subgradient method* takes steps $\lambda \leftarrow \max(0, \lambda - \tau (b - A\hat x))$ with step lengths $\tau$ that become small. It needs only an algorithm for the easy problem.

With one price there is an exact way. Take one line that falls and one line that rises, and go to the price where they cross. If a line is higher there, it replaces one of the two. The example needs two crossings: first $\{2, 4, 5\}$ and $\{1, 3\}$ at $\frac{13}{8}$, then $\{1, 5\}$ and $\{1, 3\}$ at 3.

::: pitfall pit:tuni-lagrange (The best price does not give the best solution)
At the best price an optimal set of the easy problem can violate the hard condition, as $\{1, 5\}$ does. And if it satisfies the condition, it need not be optimal. It is certainly optimal only if also $\lambda (b - A\hat x) = 0$. Then $L(\lambda) = c\hat x$, and the bound is reached.
:::

::: check chk:tuni-lagrangian
1. Compute $L(2)$ in the example with the formula. Which set attains it?
2. Why is $L$ for equations defined for negative prices too?
3. The easy conditions are $0 \le x_j \le 1$ only, and $x$ is whole. Can the bound be better than the linear relaxation?
4. Find the slope of $L$ at $\lambda = 1$. Which condition does it describe?
:::
