---
title: A convex function on the cube
---

A subset of $E$ is a corner of the cube $[0, 1]^E$: the vector $\chi^S$ has the entry 1 for $e \in S$ and 0 for the other elements. So a function $f$ on sets gives values at the corners of the cube. Can we give values to the points between the corners, so that calculus and convexity can help?

Take the path with the vertices 1, 2, 3 and two edges of capacity 1, and let $f(U)$ be the capacity of the cut of $U$. The values for $\emptyset$, 1, 2, 3 are 0, 1, 2, 1, and for 12, 13, 23, 123 they are 1, 2, 1, 0. What should the value at $w = (0.5, 0.2, 0.9)$ be? Let a number $t$ rise from 0 to 1, and look at the set of the elements with $w_e \ge t$. @fig:subm-level-sets shows how this set shrinks.

::: figure fig:subm-level-sets {fig=c7-subm-level-sets width=0.75}
The entries of $w = (0.5, 0.2, 0.9)$ as columns. The dashed lines are the levels 0.2, 0.5 and 0.9. Between two lines the elements that reach this level form one set, and the sets $\{1, 2, 3\}$, $\{1, 3\}$, $\{3\}$ form a chain. On the right are the values of $f$ for the path.
:::

Choose $t$ at random in $[0, 1]$, with equal chances for equal lengths. It is in the lowest strip with probability 0.2, in the next one with probability 0.3, and in the third one with probability 0.4. Above 0.9 the set is empty. So the mean of $f$ over all levels is
$$ 0.2 \cdot f(\{1, 2, 3\}) + 0.3 \cdot f(\{1, 3\}) + 0.4 \cdot f(\{3\}) = 0 + 0.6 + 0.4 = 1.0 . $$ {#eq:subm-path-value}
This mean is the value that we want. The same number appears in the greedy algorithm, and we use that form for the definition, because it works for all vectors.

::: definition def:subm-lovasz-extension (Lovász extension)
Let $f$ be a function from the subsets of a finite set $E$ to $\mathbb{R}$ with $f(\emptyset) = 0$, and let $n = \lvert E \rvert \ge 1$. For $w \in \mathbb{R}^E$ order the elements such that $w_{e_1} \ge \dots \ge w_{e_n}$, and let $E_i = \{e_1, \dots, e_i\}$. The **Lovász extension** of $f$ is the function $\hat f \colon \mathbb{R}^E \to \mathbb{R}$ with
$$ \hat f(w) = \sum_{i=1}^{n-1} (w_{e_i} - w_{e_{i+1}}) f(E_i) + w_{e_n} f(E) = \sum_{i=1}^{n} w_{e_i} \bigl( f(E_i) - f(E_{i-1}) \bigr) . $$ {#eq:subm-extension}
:::

The two sums are equal by @eq:subm-abel, read with the greedy vector. The function $f$ does not need to be submodular. Equal entries of $w$ allow several orders. But then the factor $w_{e_i} - w_{e_{i+1}}$ of each set that splits equal entries is 0. The other sets $E_i$ consist of all elements with $w_e \ge t$ for some number $t$, and they do not depend on the order. So $\hat f$ is well defined. For $f(\emptyset) \neq 0$ extend $f - f(\emptyset)$.

::: example ex:subm-path-extension (The cut function of a path)
For $w = (0.5, 0.2, 0.9)$ the order is 3, 1, 2. The extra values are $f(\{3\}) = 1$, then $f(\{1, 3\}) - f(\{3\}) = 1$, then $0 - 2 = -2$. So $\hat f(w) = 0.9 \cdot 1 + 0.5 \cdot 1 - 0.2 \cdot 2 = 1.0$, as in @eq:subm-path-value.

There is a shorter form for cuts. An edge between $u$ and $v$ is in the cut of the level $t$ exactly if $t$ lies between $w_u$ and $w_v$. So it adds its capacity times $\lvert w_u - w_v \rvert$, and here we get $\lvert 0.5 - 0.2 \rvert + \lvert 0.2 - 0.9 \rvert = 0.3 + 0.7 = 1.0$.
:::

## Four properties

They hold for each function $f$ with $f(\emptyset) = 0$.

1. $\hat f(\chi^S) = f(S)$ for each $S$. In a falling order the elements of $S$ come first. For $\emptyset \neq S \neq E$ the only factor that is not 0 belongs to $S$, and it is 1. For $S = E$ only $w_{e_n} = 1$ remains, and for $S = \emptyset$ all terms are 0.
2. $\hat f(\lambda w) = \lambda \hat f(w)$ for each number $\lambda \ge 0$, because the order stays and all factors are multiplied by $\lambda$.
3. For $w \in [0, 1]^E$
$$ \hat f(w) = \int_0^1 f(\{e : w_e \ge t\}) \, dt . $$ {#eq:subm-level-sets}
The set under the integral is $E$ for $t \le w_{e_n}$, it is $E_i$ for $w_{e_{i+1}} < t \le w_{e_i}$, and it is $\emptyset$ for larger $t$. The lengths of these intervals are the factors in @eq:subm-extension.
4. *The smallest value of $\hat f$ on the cube is the smallest value of $f$.* By part 3, $\hat f(w)$ is a mean of values of $f$, so it is at least the smallest one. By part 1 the smallest value is reached at a corner.

Part 4 even gives the set. For a point $w$ of the cube, one of the sets $\emptyset, E_1, \dots, E_n$ has a value of at most $\hat f(w)$. So a good point of the cube is rounded to a set without any loss.

But for which $f$ can we find the smallest value on the cube? This is where submodularity comes in. @fig:subm-extension shows two functions on two elements.

::: figure fig:subm-extension {fig=c7-subm-extension width=0.95}
Two Lovász extensions over the unit square. Each graph has two flat pieces, which meet over the dotted diagonal. (a) For a submodular function the pieces form a valley, and the extension is convex. (b) Here $f(\{1\}) + f(\{2\}) < f(\{1, 2\})$. The pieces form a ridge, and the extension is not convex.
:::

::: theorem thm:subm-convex (Lovász: submodular means convex) {lean="none: Mathlib has no Lovász extension; checked by the Go tests"}
Let $f$ be a function from the subsets of a finite set $E \neq \emptyset$ to $\mathbb{R}$ with $f(\emptyset) = 0$. Its Lovász extension $\hat f$ is convex if and only if $f$ is submodular. In this case
$$ \hat f(w) = \max \{wx : x \in B(f)\} \qquad \text{for all } w \in \mathbb{R}^E . $$ {#eq:subm-support}
:::

::: proof
Let $f$ be submodular. The number @eq:subm-greedy-value in @thm:subm-greedy is $\hat f(w)$. This is @eq:subm-support. For each fixed $x$ the function $w \mapsto wx$ is linear, and a maximum of linear functions is convex (@prop:cvxf-supremum).

Conversely let $\hat f$ be convex, and let $A, B \subseteq E$. The vector $w = \chi^A + \chi^B$ has the entry 2 on $A \cap B$, the entry 1 on the elements that are in exactly one of the sets, and 0 elsewhere. So a falling order takes first $A \cap B$, then the rest of $A \cup B$. The sets $A \cap B$ and $A \cup B$ have the factor 1 each, if they are different and not empty. If they are equal, this set has the factor 2, and $\emptyset$ adds nothing since $f(\emptyset) = 0$. In all cases $\hat f(w) = f(A \cap B) + f(A \cup B)$. By part 2 and by convexity
$$ f(A \cap B) + f(A \cup B) = \hat f(\chi^A + \chi^B) = 2 \hat f \bigl( \tfrac12 \chi^A + \tfrac12 \chi^B \bigr) \le \hat f(\chi^A) + \hat f(\chi^B) = f(A) + f(B) . $$
:::

So to minimize a submodular function on $2^n$ sets is to minimize a convex function on a cube, with the same value and with a rounding that loses nothing. The next section turns this into a theorem with a certificate. And the formula @eq:subm-support says more: the base polytope and the extension determine each other. A linear function on $B(f)$ is maximized by the greedy algorithm, and its best values are the values of $\hat f$.

::: pitfall pit:subm-extension-convex (The extension exists for each function)
It is not correct that each function on sets gives a convex extension. Take $f(\{1\}) = f(\{2\}) = 1$ and $f(\{1, 2\}) = 3$. At $(\tfrac12, \tfrac12)$ the extension is $\tfrac32$. But the point is the mean of $(1, 0)$ and $(0, 1)$, where the values are 1. The formula @eq:subm-support fails too: no $x$ satisfies $x_1 \le 1$, $x_2 \le 1$ and $x_1 + x_2 = 3$, so $B(f)$ is empty.
:::

::: check chk:subm-lovasz-extension
1. Compute $\hat f(0.2, 0.9, 0.5)$ and $\hat f(-1, 2, 0)$ for the path.
2. What is the Lovász extension of a modular function $f(S) = x(S)$?
3. Let $f$ be submodular with $f(\emptyset) = 0$. Show that $\hat f(w + w') \le \hat f(w) + \hat f(w')$.
4. The point $w = (0.5, 0.2, 0.9)$ has the value 1.0 for the path. Which level sets have a value of at most 1.0?
:::
