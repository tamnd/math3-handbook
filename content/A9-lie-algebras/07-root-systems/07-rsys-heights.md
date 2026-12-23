---
title: Positive roots and heights
---

Fix a base $\Delta$ of $\Phi$ with the positive roots $\Phi^+$. We now go in the other direction and build all roots from $\Delta$.

## One simple root at a time

::: proposition prop:rsys-add-simple (Positive roots from simple roots)
Let $\beta \in \Phi^+$.

1. If $\beta \notin \Delta$, then there is $\alpha \in \Delta$ with $(\beta, \alpha) > 0$. For each such $\alpha$, both $\beta - \alpha$ and $s_\alpha(\beta)$ are positive roots.
2. There are simple roots $\alpha_{i_1}, \dots, \alpha_{i_k}$, with repetitions allowed, such that $\beta = \alpha_{i_1} + \dots + \alpha_{i_k}$ and every partial sum $\alpha_{i_1} + \dots + \alpha_{i_j}$ with $1 \leq j \leq k$ is a root.
3. There are simple roots $\alpha, \alpha'_1, \dots, \alpha'_p$ with $p \geq 0$ and $\beta = s_{\alpha'_1} \cdots s_{\alpha'_p}(\alpha)$.
:::

::: proof
Write $\beta = \sum_{\alpha \in \Delta} k_\alpha\alpha$ with integers $k_\alpha \geq 0$.

1. We have $0 < (\beta, \beta) = \sum k_\alpha(\beta, \alpha)$. So some $\alpha \in \Delta$ has $(\beta, \alpha) > 0$. Let $\alpha$ be such a simple root. Since $\beta$ is positive and not simple, $\beta \neq \pm\alpha$. By @cor:rsys-difference, $\beta - \alpha$ is a root, and $s_\alpha(\beta) = \beta - \langle\beta, \alpha\rangle\alpha$ is a root by (R3). By (R2), $\beta$ is not a multiple of $\alpha$. So there is $\alpha' \in \Delta$ with $\alpha' \neq \alpha$ and $k_{\alpha'} > 0$. In both roots the coefficient of $\alpha'$ is still $k_{\alpha'} > 0$. By (B2) they are positive.

2. We use induction on the integer $n = \sum k_\alpha \geq 1$. If $\beta \in \Delta$, the sum has one term. This includes the case $n = 1$. Otherwise part 1 gives a positive root $\beta - \alpha$ with the sum $n - 1$ of its coefficients. By induction it is a sum of simple roots with all partial sums in $\Phi$. We add $\alpha$ as the last term.

3. We use the same induction. If $\beta \in \Delta$, take $p = 0$. Otherwise choose $\alpha$ as in part 1. The positive root $s_\alpha(\beta)$ has a smaller sum of coefficients, since $\langle\beta, \alpha\rangle > 0$. By induction it is $s_{\alpha'_1} \cdots s_{\alpha'_p}(\alpha'')$ with simple roots. Apply $s_\alpha$ to both sides.
:::

::: lean prop:rsys-add-simple
:::

Part 1 needs (R2) twice: for the difference and for the second positive coefficient.

By part 3 the simple roots and their reflections determine $\Phi$. A negative root is also reached, since $-\beta = s_{\alpha'_1} \cdots s_{\alpha'_p}s_\alpha(\alpha)$. So we can compute $\Phi$ from $\Delta$.

::: algorithm alg:rsys-closure (A root system from its simple roots)
Input: a base $\Delta$ of a root system $\Phi$. Output: $\Phi$.

1. Put the simple roots in a list.
2. For each $\beta$ in the list and each $\alpha \in \Delta$ compute $s_\alpha(\beta)$. Append it to the list if it is new.
3. Stop when every element of the list has been treated, and return the list.
:::

All vectors in the list are roots, by (R3), so the list is finite and the algorithm stops. The final list contains $\Delta$ and is preserved by each $s_\alpha$ with $\alpha \in \Delta$. So by part 3 it contains all positive roots, and also the negative ones.

```go file=examples/A9/rootsys/rootsys.go region=closure
for i := 0; i < len(roots); i++ {
    for _, a := range simple {
        r := Reflect(roots[i], a) // s_a applied to the root
        if !found[r.key()] {
            found[r.key()] = true
            roots = append(roots, r)
        }
    }
}
```

## Heights

::: definition def:rsys-height (Height)
Let $\beta = \sum_{\alpha \in \Delta} k_\alpha\alpha$ be a root. The **height of a root** $\beta$ with respect to $\Delta$ is $\operatorname{ht}(\beta) = \sum_{\alpha \in \Delta} k_\alpha$.
:::

::: lean def:rsys-height
:::

The height is a nonzero integer. It is positive exactly for the positive roots. The simple roots have height $1$, and no other root has: a positive root with the sum $1$ of its coefficients is simple. By part 2 of @prop:rsys-add-simple, a root of height $k$ comes from a root of height $k - 1$ by adding a simple root. So each height from $1$ to the largest one occurs.

::: definition def:rsys-root-lattice (Root lattice)
The **root lattice** $Q$ of $\Phi$ is the set of all sums $\sum_{\beta \in \Phi} n_\beta\beta$ with integers $n_\beta$.
:::

::: lean def:rsys-root-lattice
:::

It is a subgroup of $E$. By (B2) every element of $Q$ is a combination of $\Delta$ with integer coefficients, and by (B1) these coefficients are unique. So $Q$ consists of the integer points in the coordinates of any base. The height extends to a homomorphism $Q \to \mathbb{Z}$. For $\mu \in Q$ and $\alpha \in \Phi$ we have $\langle\mu, \alpha\rangle \in \mathbb{Z}$, since this is linear in $\mu$. So $s_\alpha(Q) = Q$. For a Lie algebra, $Q$ contains the weights of the adjoint module.

## The positive roots of $G_2$

First we show that the roots $\alpha_1$ and $\alpha_2$ of @ex:rsys-g2-coordinates form a base. Take $\gamma = \tfrac13(-1, -4, 5)$.

| $\beta$ | $\alpha_1$ | $\alpha_2$ | $-\varepsilon_1 + \varepsilon_3$ | $-\varepsilon_2 + \varepsilon_3$ | $\varepsilon_1 - 2\varepsilon_2 + \varepsilon_3$ | $-\varepsilon_1 - \varepsilon_2 + 2\varepsilon_3$ |
| --- | --- | --- | --- | --- | --- | --- |
| $(\beta, \gamma)$ | $1$ | $1$ | $2$ | $3$ | $4$ | $5$ |

All values are positive integers, so a sum of two positive roots has at least the value $2$. So neither $\alpha_1$ nor $\alpha_2$ is such a sum, and both are in $\Delta(\gamma)$. This base has two elements, so it is $\{\alpha_1, \alpha_2\}$. Since $(\alpha_1, \gamma) = (\alpha_2, \gamma) = 1$, the values are the heights.

::: example ex:rsys-g2-positive (All positive roots of $G_2$ from two integers)
Let $\alpha_1$ and $\alpha_2$ be simple with $\langle\alpha_1, \alpha_2\rangle = -1$ and $\langle\alpha_2, \alpha_1\rangle = -3$, as in @ex:rsys-g2-coordinates. By part 2 of @prop:rsys-add-simple we find the roots of height $k + 1$ when we add $\alpha_1$ and $\alpha_2$ to the roots of height $k$. For a root $\beta \neq \alpha_i$ of height $k$, let $r$ and $q$ be the numbers of its string along $\alpha_i$. We know $r$ from the smaller heights, and $q = r - \langle\beta, \alpha_i\rangle$ by @prop:rsys-strings. So $\beta + \alpha_i$ is a root exactly when $r > \langle\beta, \alpha_i\rangle$.

| $\beta$ | Height | $r$, $\langle\beta, \alpha_1\rangle$ | $\beta + \alpha_1$ | $r$, $\langle\beta, \alpha_2\rangle$ | $\beta + \alpha_2$ |
| --- | --- | --- | --- | --- | --- |
| $\alpha_1$ | $1$ | | no, by (R2) | $0$, $-1$ | root |
| $\alpha_2$ | $1$ | $0$, $-3$ | root | | no, by (R2) |
| $\alpha_1 + \alpha_2$ | $2$ | $1$, $-1$ | root | $1$, $1$ | no |
| $2\alpha_1 + \alpha_2$ | $3$ | $2$, $1$ | root | $0$, $0$ | no |
| $3\alpha_1 + \alpha_2$ | $4$ | $3$, $3$ | no | $0$, $-1$ | root |
| $3\alpha_1 + 2\alpha_2$ | $5$ | $0$, $0$ | no | $1$, $1$ | no |

There is no root of height $6$, so there are no larger heights. The six positive roots have the heights $1, 1, 2, 3, 4, 5$, and with their negatives we get twelve.
:::

The computation used only the two integers. The same steps work for every root system. So the integers $\langle\alpha_i, \alpha_j\rangle$ of a base determine all roots as combinations of the simple roots. Chapter 9 collects these integers in a matrix and classifies the root systems with it.

## The order of the positive roots

For $\beta, \beta' \in \Phi^+$ write $\beta \preceq \beta'$ if we can reach $\beta'$ from $\beta$ by adding simple roots, one at a time, with a root at each step. Zero steps are allowed. This is a [[partial-order|partial order]] on $\Phi^+$. It is reflexive and transitive by definition, and it is antisymmetric because each step raises the height by $1$. For the same reason $\beta'$ covers $\beta$ exactly when $\beta' - \beta \in \Delta$. So the Hasse diagram (@def:hasse-diagram) has the heights as its levels, and part 2 of @prop:rsys-add-simple says that every root lies above a simple one. @fig:rsys-heights-g2 shows it for $G_2$.

::: figure fig:rsys-heights-g2 {fig=a9-rsys-heights-g2 width=0.5}
The Hasse diagram of the positive roots of $G_2$, with the height on the left. Each line is labeled with the simple root that is added.
:::

::: check chk:rsys-heights
1. Find the positive roots of $A_2$ and $B_2$ with their heights.
2. The root system of $\mathfrak{sl}_{n+1}$ has the base $\alpha_i = \varepsilon_i - \varepsilon_{i+1}$ (Section 7.9 proves this). What is the height of $\varepsilon_i - \varepsilon_j$ for $i < j$?
3. Is $2\alpha_1 + 2\alpha_2$ in the root lattice of $G_2$? Is it a root?
:::
