---
title: The hook length formula
---

The degree $f^\lambda$ counts standard tableaux, and the recurrence of @sec:symr-lattice computes it level by level. This section gives a closed formula, found by Frame, Robinson and Thrall, with the probabilistic proof of Greene, Nijenhuis and Wilf.

## Hooks

Write $(i, j)$ for the box in row $i$ and column $j$ of a diagram.

::: definition def:ytab-hook (Hook length)
Let $\lambda$ be a partition and $(i, j)$ a box of $\lambda$. The hook of $(i, j)$ is the set of the boxes $(i, j')$ with $j' \ge j$ and $(i', j)$ with $i' \ge i$. The **hook length** $h(i, j)$ is the number of boxes in the hook:
$$ h(i, j) = (\lambda_i - j) + (\lambda'_j - i) + 1 . $$
:::

::: lean def:ytab-hook
:::

The two terms count the boxes to the right of $(i, j)$ and the boxes below it. A box has $h(i, j) = 1$ exactly when it is a corner. Reflection in the diagonal sends the hook of $(i, j)$ in $\lambda$ to the hook of $(j, i)$ in $\lambda'$. @fig:ytab-hooks shows the hook lengths of $(4, 3, 2, 1)$.

::: figure fig:ytab-hooks {fig=a8-ytab-hooks width=0.95}
The hook lengths of $(4, 3, 2, 1)$, written in the boxes. The shaded boxes form the hook of $(1, 2)$, with the length $5$. The product of the ten hook lengths is $4725$.
:::

## The hook walk

Let $F(\lambda) = n!/\prod h(i, j)$ for $\lambda \vdash n$, with $F(\emptyset) = 1$. We want to prove $F(\lambda) = f^\lambda$. By @sec:symr-lattice, $f^\lambda$ is determined by $f^\emptyset = 1$ and the recurrence $f^\lambda = \sum_c f^{\lambda - c}$ over the corners $c$ of $\lambda$, where $\lambda - c$ is $\lambda$ without $c$. So it suffices to show
$$ \sum_c \frac{F(\lambda - c)}{F(\lambda)} = 1 . $$ {#eq:ytab-hook-sum}
Greene, Nijenhuis and Wilf found the reason why these numbers sum to $1$: they are the probabilities of the ends of a random walk.

The hook walk on $\lambda$ chooses a box of $\lambda$, each with the probability $1/n$. While the box $(a, b)$ is not a corner, it moves to one of the other $h(a, b) - 1$ boxes of its hook, each with the probability $1/(h(a, b) - 1)$. Each move goes right or down, so the walk ends at a corner. @fig:ytab-hook-walk shows one walk.

::: figure fig:ytab-hook-walk {fig=a8-ytab-hook-walk width=0.95}
A hook walk on $(4, 3, 2, 1)$. It starts at $(1, 1)$, moves along the hook of $(1, 1)$ to $(1, 3)$, and then along the hook of $(1, 3)$ to the corner $(2, 3)$. Its probability is $\frac{1}{10} \cdot \frac{1}{6} \cdot \frac{1}{2}$.
:::

::: theorem thm:ytab-hook-length (The hook length formula) {lean="none: Mathlib does not have the hook length formula, and its proof is long and left to a later pass"}
For every partition $\lambda$ of $n$,
$$ f^\lambda = \frac{n!}{\prod_{(i, j) \in \lambda} h(i, j)} . $$ {#eq:ytab-hook-length}
:::

::: proof
Fix a corner $c = (\alpha, \beta)$. When we remove $c$, the factor $n!$ becomes $(n - 1)!$, the hook length $h(\alpha, \beta) = 1$ goes away, and the hook lengths in row $\alpha$ and in column $\beta$ drop by $1$. The other hook lengths stay. So
$$ \frac{F(\lambda - c)}{F(\lambda)} = \frac{1}{n}\prod_{i < \alpha}\Big(1 + \frac{1}{h(i, \beta) - 1}\Big)\prod_{j < \beta}\Big(1 + \frac{1}{h(\alpha, j) - 1}\Big) . $$ {#eq:ytab-hook-ratio}
We show that this is the probability that the walk ends at $c$. Then @eq:ytab-hook-sum holds, since the walk always ends at a corner, and $F(\lambda) = f^\lambda$ by induction on $n$.

A walk to $c$ visits a set $A$ of rows and a set $B$ of columns, with $\max A = \alpha$ and $\max B = \beta$, and it starts at $(\min A, \min B)$. Let $p(A, B)$ be the probability that the walk started at $(a, b) = (\min A, \min B)$ visits the rows $A$ and the columns $B$ and ends at $c$. We claim
$$ p(A, B) = \prod_{i \in A, i \ne \alpha}\frac{1}{h(i, \beta) - 1}\prod_{j \in B, j \ne \beta}\frac{1}{h(\alpha, j) - 1} . $$
We use induction on $|A| + |B|$. If $A = \{\alpha\}$ and $B = \{\beta\}$, the walk starts at $c$ and stops, and both sides are $1$. Otherwise $(a, b) \ne c$, and the first move goes to the next row of $A$ in column $b$, or to the next column of $B$ in row $a$. So
$$ p(A, B) = \frac{1}{h(a, b) - 1}\big(p(A \setminus \{a\}, B) + p(A, B \setminus \{b\})\big) , $$
where a term is left out if $a = \alpha$, or if $b = \beta$. By induction, the first term in the bracket is $p(A, B)$ times $h(a, \beta) - 1$, and the second is $p(A, B)$ times $h(\alpha, b) - 1$. From the formula for hook lengths,
$$ h(a, \beta) + h(\alpha, b) = h(a, b) + h(\alpha, \beta) = h(a, b) + 1 . $$
So the bracket is $p(A, B)\,(h(a, b) - 1)$, and the claim follows. If a term is left out, the same count works, since then $h(a, \beta) - 1 = h(a, b) - 1$ or $h(\alpha, b) - 1 = h(a, b) - 1$.

Now sum $\frac{1}{n}p(A, B)$ over all $A \subseteq \{1, \dots, \alpha\}$ with $\alpha \in A$ and $B \subseteq \{1, \dots, \beta\}$ with $\beta \in B$. Expanding the products of @eq:ytab-hook-ratio gives the same sum.
:::

This is the **hook length formula**. For $\lambda = (3, 2)$ the hook lengths are $4, 3, 1$ and $2, 1$, so $f^{(3, 2)} = 120/24 = 5$, the five tableaux of @fig:ytab-opening. For $(4, 3, 2, 1)$, @fig:ytab-hooks gives $f^{(4, 3, 2, 1)} = 10!/4725 = 768$. This is the largest $f^\lambda$ for $n = 10$. The formula also shows $f^{\lambda'} = f^\lambda$, since the hook lengths of $\lambda'$ are those of $\lambda$.

## Computing the degrees

::: algorithm alg:ytab-hook (Degrees by the hook length formula)
Input: a partition $\lambda$ of $n$. Output: $f^\lambda$.

1. For each box $(i, j)$, compute $h(i, j) = (\lambda_i - j) + (\lambda'_j - i) + 1$.
2. Return $n!$ divided by the product of the $h(i, j)$.
:::

```go file=examples/A8/young/young.go region=hook
f := new(big.Int).MulRange(1, int64(size(lam)))
p := big.NewInt(1)
for _, row := range Hooks(lam) {
    for _, h := range row {
        p.Mul(p, big.NewInt(int64(h)))
    }
}
f.Quo(f, p)
```

The program uses big integers, since $n!$ overflows $64$ bits for $n \ge 21$. The test checks $f^{(3, 2)} = 5$, $f^{(4, 3, 2, 1)} = 768$, the count of @alg:ytab-standard, and @prop:ytab-sum-squares for $n = 10$.

::: check chk:ytab-hooks
1. Find the hook lengths of $(2, 2, 1)$, and $f^{(2, 2, 1)}$.
2. Use the formula to show $f^{(n - 1, 1)} = n - 1$.
3. In @fig:ytab-hook-walk, what is the probability that a walk started at $(1, 1)$ moves first to $(1, 3)$?
:::
