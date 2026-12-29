---
title: A pattern in a table
---

@fig:freu-table shows the groups $\pi_k(S^n)$ for $k \le 8$ and $n \le 6$. A few of them come from Chapters 8 and 9 and from this chapter. Most of them are classical facts about spaces, which we cite from Toda [@toda1962] and check against a second source [@hottbook2013, Table 8.1]. This book proves none of these cited entries.

::: figure fig:freu-table {fig=f11-freu-table width=0.85}
The groups $\pi_k(S^n)$ for $1 \le k \le 8$ and $1 \le n \le 6$. Below the diagonal $k = n$ all groups are $0$. Each diagonal stripe holds one stem $k - n$. The shaded places satisfy $k \le 2n - 2$, and there the group is equal to the next group down the stripe, when the table has it.
:::

Read the table along the stripes from top left to bottom right. One step down and one step to the right changes $(n, k)$ to $(n + 1, k + 1)$, so it keeps the stem $s := k - n$. The diagonal $s = 0$ holds $\mathbb{Z}$ at each place. The stripe $s = 1$ holds $0$, $\mathbb{Z}$, and then $\mathbb{Z}/2$ at each later place. The stripe $s = 3$ holds $0$, $\mathbb{Z}/2$, $\mathbb{Z}/12$, $\mathbb{Z} \times \mathbb{Z}/12$, and then $\mathbb{Z}/24$. Each stripe changes for a while and then stays the same, as far as the table goes.

Where does a stripe settle? Mark the last change on each stripe. On the stripe $s = 1$ the last change is from $n = 2$ to $n = 3$, and on the stripe $s = 3$ it is from $n = 4$ to $n = 5$. In both cases the groups agree from $n = s + 2$ on, that is, for $k \le 2n - 2$. The Go program of @exr:freu-stable-table finds the change places in the data, and no stripe of the table breaks this rule.

This chapter proves the rule for types. The tool is the map $\sigma : X \to \Omega \Sigma X$ of @thm:hits-suspension-loops, which sends a point to a loop through the two poles of the suspension. The theorem of Freudenthal says that $\sigma$ is $2n$-connected when $X$ is $n$-connected. With the long exact sequence of Chapter 9 this gives isomorphisms $\pi_k(S^n) \cong \pi_{k+1}(S^{n+1})$ for $k \le 2n - 2$, and so $\pi_n(S^n) \cong \mathbb{Z}$ for every $n \ge 1$.

The proof has three parts. @sec:freu-wedge extends two maps on the axes of a product to the whole product. @sec:freu-codes builds a family of codes over the paths from the north pole, as in Chapter 8 for the circle. @sec:freu-proof shows that each type of codes is contractible.

::: check chk:freu-opening

1. Which groups are on the stripe $s = 0$ of @fig:freu-table?
2. From which $n$ on does the stripe $s = 2$ stay the same in the table?
3. Is $\pi_7(S^4)$ in the shaded part?
:::
