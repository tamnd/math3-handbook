---
title: Subspaces
---

The sequences that obey the Fibonacci rule live inside the space of all sequences. The solutions of $A\mathbf{x} = \mathbf{0}$ live inside $\mathbb{R}^n$, and the polynomials live inside the functions on $\mathbb{R}$. In each case a smaller vector space sits inside a larger one and uses its operations. This section names such sets and gives a short test for them.

::: definition def:subspace (Subspace)
Let $V$ be a [[vector-space|vector space]]. A **subspace** of $V$ is a subset $S$ of $V$ that is a vector space with the addition and the scalar multiplication of $V$.
:::

::: lean def:subspace
:::

To check the definition as it stands, we would check that sums and multiples of vectors of $S$ stay in $S$, find a zero and negatives in $S$, and then check the eight rules. Most of this work is already done, because the rules hold for all vectors of $V$ and the vectors of $S$ are among them. The next theorem keeps the part that is left.

::: theorem thm:subspace-test (The subspace test)
Let $V$ be a vector space. A subset $S$ of $V$ is a subspace if and only if

1. $S$ contains the zero vector $\mathbf{0}$ of $V$;
2. $\mathbf{u} + \mathbf{v}$ is in $S$ for all $\mathbf{u}$ and $\mathbf{v}$ in $S$;
3. $c\mathbf{v}$ is in $S$ for each $\mathbf{v}$ in $S$ and each real number $c$.
:::

::: proof
Suppose first that $S$ is a subspace. Conditions 2 and 3 hold, because the operations of $V$ must give vectors of $S$ when $S$ is a vector space with them. For condition 1, let $\mathbf{z}$ be the zero of the vector space $S$. Rule 3 in $S$ gives $\mathbf{z} + \mathbf{z} = \mathbf{z}$, and this is an equation in $V$, so $\mathbf{z} = \mathbf{0}$ by @eq:self-sum. Hence $\mathbf{0}$ is in $S$.

Now suppose that the three conditions hold. By conditions 2 and 3 the operations of $V$ give vectors of $S$ when we apply them to vectors of $S$. The zero $\mathbf{0}$ is in $S$ by condition 1. For $\mathbf{v}$ in $S$, the negative $-\mathbf{v} = (-1)\mathbf{v}$ (@prop:scalar-rules) is in $S$ by condition 3. The eight rules hold for all vectors of $V$, so they hold for the vectors of $S$. Hence $S$ is a vector space with the operations of $V$.
:::

Condition 1 can be replaced by the condition that $S$ is not empty. If $S$ contains some vector $\mathbf{v}$, then condition 3 with $c = 0$ puts $0\mathbf{v} = \mathbf{0}$ in $S$. In practice condition 1 is the faster check, and it is the first one to try: a set that misses $\mathbf{0}$ is not a subspace, and nothing else needs checking.

Conditions 2 and 3 together say that $S$ is closed under linear combinations. If $\mathbf{v}_1, \dots, \mathbf{v}_k$ are in $S$, then each $c_i\mathbf{v}_i$ is in $S$ by condition 3, and their sum is in $S$ by condition 2, used $k - 1$ times. So a subspace contains every linear combination of its vectors.

## Examples

::: example ex:subspaces (Subspaces)
1. In each vector space $V$, the set $\{\mathbf{0}\}$ and $V$ itself are subspaces. We call $\{\mathbf{0}\}$ the zero subspace.
2. Let $\mathbf{v} \neq \mathbf{0}$ be in $\mathbb{R}^n$. The line $\{t\mathbf{v} : t \in \mathbb{R}\}$ through the origin is a subspace: it contains $0\mathbf{v} = \mathbf{0}$, and $s\mathbf{v} + t\mathbf{v} = (s + t)\mathbf{v}$ and $c(t\mathbf{v}) = (ct)\mathbf{v}$ are on it.
3. Let $A$ be an $m \times n$ matrix. The solutions of $A\mathbf{x} = \mathbf{0}$ form a subspace of $\mathbb{R}^n$. It contains $\mathbf{0}$, and conditions 2 and 3 are @prop:homogeneous-closed. @sec:column-and-null-space calls it the null space of $A$.
4. The symmetric $n \times n$ matrices form a subspace of $\mathbb{R}^{n \times n}$. The zero matrix is symmetric, and if $A^{\mathsf T} = A$ and $B^{\mathsf T} = B$, then $(A + B)^{\mathsf T} = A^{\mathsf T} + B^{\mathsf T} = A + B$ and $(cA)^{\mathsf T} = cA^{\mathsf T} = cA$.
5. Each $\mathcal{P}_n$ is a subspace of $\mathcal{P}$, and $\mathcal{P}$ is a subspace of $\mathcal{F}(\mathbb{R})$, with the operations by values.
6. The polynomials $p$ in $\mathcal{P}_2$ with $p(1) = 0$ form a subspace. The zero polynomial has the value 0 at 1, and if $p(1) = q(1) = 0$, then $(p + q)(1) = 0 + 0 = 0$ and $(cp)(1) = c \cdot 0 = 0$.
7. The sequences that obey the Fibonacci rule @eq:fibonacci-rule form a subspace of the space of sequences, by @ex:fibonacci-sum.
:::

In example 6 the condition $p(1) = 0$ is a linear equation in the coefficients: $a_0 + a_1 + a_2 = 0$. In example 4 the condition $A^{\mathsf T} = A$ is a list of linear equations $a_{ij} - a_{ji} = 0$. The Fibonacci rule is a list of linear equations $a_{k+2} - a_{k+1} - a_k = 0$, one for each $k$. In all these cases the subspace is the set of solutions of homogeneous linear equations, and the proof of @prop:homogeneous-closed works for it. When the right side of an equation is not 0, the set fails condition 1. The polynomials with $p(1) = 1$ do not form a subspace, since the zero polynomial has $p(1) = 0$.

@fig:subspace-or-not shows four subsets of the plane, one subspace and three sets that fail. Each failure is a different condition of the test.

::: figure fig:subspace-or-not {fig=a1-subspace-or-not width=0.95}
One subspace of $\mathbb{R}^2$ and three subsets that are not subspaces. (a) The line $y = x/2$ through the origin holds $\mathbf{u}$, $\mathbf{v}$ and $\mathbf{u} + \mathbf{v}$. (b) The line $y = x/2 + 1$ misses $\mathbf{0}$, and the sum of two of its points, the hollow dot, is off the line. (c) The union of the two axes holds $\mathbf{u}$ and $\mathbf{v}$ but not $\mathbf{u} + \mathbf{v}$. (d) The quarter plane $x \ge 0$, $y \ge 0$ is closed under sums but holds $\mathbf{v}$ and not $-\mathbf{v}$.
:::

::: example ex:not-subspaces (Subsets that fail the test)
1. The line $y = x/2 + 1$ fails condition 1. It fails condition 2 as well: $(-1.6, 0.2)$ and $(0.8, 1.4)$ are on it, but their sum $(-0.8, 1.6)$ has $x/2 + 1 = 0.6 \neq 1.6$.
2. The union of the $x$-axis and the $y$-axis contains $\mathbf{0}$ and is closed under multiples, since a multiple of a point on an axis stays on that axis. It fails condition 2: $(1, 0) + (0, 1) = (1, 1)$ is on neither axis.
3. The quarter plane of the vectors $(x, y)$ with $x \ge 0$ and $y \ge 0$ contains $\mathbf{0}$ and is closed under sums. It fails condition 3: $(-1)(1, 1) = (-1, -1)$ is not in it.
4. The vectors of $\mathbb{R}^2$ with whole number entries contain $\mathbf{0}$ and are closed under sums and negatives, but $\tfrac12 (1, 0)$ is not among them. They fail condition 3.
:::

::: pitfall pit:sums-not-enough
Closure under sums does not make a subspace, and closure under multiples does not either. Examples 3 and 4 above are closed under sums and fail condition 3, and example 2 is closed under multiples and fails condition 2. Check all three conditions, and check them with arbitrary vectors of $S$ and arbitrary numbers $c$, not with a few chosen ones. A test of one pair of vectors can show that a set is not a subspace, but it cannot show that a set is one.
:::

::: remark rem:subspaces-of-r3
The subspaces of $\mathbb{R}^2$ are the zero subspace, the lines through the origin and $\mathbb{R}^2$ itself (@exr:subspaces-of-plane). The subspaces of $\mathbb{R}^3$ are the zero subspace, the lines through the origin, the planes through the origin and $\mathbb{R}^3$. A line or a plane that does not pass through the origin is never a subspace, since it misses $\mathbf{0}$. The proof that there are no other subspaces of $\mathbb{R}^3$ uses the dimension of Chapter 5.
:::

The Lean library of this book states the definition for a subset `S` of `V`. The set is a subspace when it is the set of vectors of a Mathlib `Submodule`, the Mathlib form of a subspace. The library states the subspace test with the three conditions of the text and proves it in both directions. It works over any field `K` in place of $\mathbb{R}$, as @sec:other-fields does.

::: lean thm:subspace-test
:::

::: check chk:subspaces
1. Is the set of the vectors $(x, y, z)$ of $\mathbb{R}^3$ with $x + y + z = 0$ a subspace? With $x + y + z = 1$? With $xyz = 0$?
2. Is the set of the $2 \times 2$ matrices with trace $a_{11} + a_{22} = 0$ a subspace of $\mathbb{R}^{2 \times 2}$?
3. Is the set of the polynomials in $\mathcal{P}_3$ with $p(0) = p(1)$ a subspace? What about $p(0) = 1$?
:::
