---
title: P-partitions
---

The fillings of the opening are maps from the three cells to the integers that grow along the order of the cells. In this section we replace the cells by any finite [[partial-order|poset]]. A label on each element then decides which of the inequalities are strict. The sum over all such maps is a quasisymmetric function, and it has a short expansion in the basis $F_\alpha$.

## Labeled posets

Let $P$ be a finite poset with $n$ elements. We write $s <_P t$ for the strict order of $P$. A *labeling* of $P$ is a bijection $\theta \colon P \to \{1, \dots, n\}$. It need not respect the order.

::: definition def:qsym-p-partition (P-partition) {lean="none: Mathlib has no P-partitions"}
Let $P$ be a finite poset with a labeling $\theta$. A **P-partition**, or $(P, \theta)$-partition, is a map $\sigma \colon P \to \{1, 2, 3, \dots\}$ such that for all $s <_P t$:

1. $\sigma(s) \le \sigma(t)$;
2. $\sigma(s) < \sigma(t)$ if also $\theta(s) > \theta(t)$.

Its generating function is

$$ K_{P, \theta} = \sum_\sigma \prod_{t \in P} x_{\sigma(t)} , $$ {#eq:qsym-p-partition}

over all $(P, \theta)$-partitions $\sigma$.
:::

So a P-partition grows weakly along the order. It grows strictly where the labels fall. Two kinds of labeling are extreme. A labeling is *natural* if $s <_P t$ implies $\theta(s) < \theta(t)$. Then no inequality is strict, and the P-partitions are all maps that grow weakly along the order. A labeling is *strict* if $s <_P t$ implies $\theta(s) > \theta(t)$. Then all the inequalities are strict.

Take the poset $V$ with three elements $a <_P b$ and $a <_P c$, as in @fig:qsym-poset. It is the order of the three cells of the opening. Here $a$ is the corner, $b$ is the second cell of the first row, and $c$ is the cell of the second row. The labeling $\theta(a), \theta(b), \theta(c) = 1, 2, 3$ is natural. Its P-partitions are the fillings of the opening with the values raised by $1$. The labeling $3, 1, 2$ is strict, and its P-partitions have $\sigma(a) < \sigma(b)$ and $\sigma(a) < \sigma(c)$.

If $P$ is a chain $t_1 <_P \dots <_P t_n$, then $K_{P, \theta}$ is a fundamental function. Indeed, put $w_j = \theta(t_j)$. The condition asks $\sigma(t_1) \le \dots \le \sigma(t_n)$, with a strict step from $t_j$ to $t_{j+1}$ exactly when $w_j > w_{j+1}$. A pair $t_a <_P t_b$ with $a + 1 < b$ adds no condition. Indeed, if $w_a > w_b$, then some step between them is a descent, so $\sigma(t_a) < \sigma(t_b)$ already. So the condition is that of @eq:qsym-fundamental with $D = \operatorname{Des}(w)$, the descent set of the permutation $w$ (@def:pst-descent). So

$$ K_{P, \theta} = F_{n, \operatorname{Des}(w)} \quad \text{for a chain with the labels } w_1, \dots, w_n \text{ from the bottom up.} $$

## Linear extensions

A *linear extension* of $P$ is a list $t_1, \dots, t_n$ of all elements of $P$ in which $t_a <_P t_b$ implies $a < b$. In words, each element comes after all elements below it. The labeling turns the list into the word $w = \theta(t_1) \theta(t_2) \cdots \theta(t_n)$, a permutation in $S_n$. Let $\mathcal{L}(P, \theta)$ be the set of these words. It has one word for each linear extension, because $\theta$ is a bijection.

The poset $V$ has two linear extensions, $a, b, c$ and $a, c, b$. With the natural labeling they give the words $123$ and $132$, with the descent sets $\varnothing$ and $\{2\}$. With the strict labeling they give $312$ and $321$, with the descent sets $\{1\}$ and $\{1, 2\}$.

::: figure fig:qsym-poset {fig=d6-qsym-poset width=0.97}
The poset $V$ with $a$ below $b$ and $c$. Each element carries its label in a circle. Left: the natural labeling $1, 2, 3$. Right: the strict labeling $3, 1, 2$. Below each copy are the words of its two linear extensions with their descent sets.
:::

Each linear extension is a chain that contains the order of $P$. The next theorem says that the P-partitions of $P$ split into the P-partitions of these chains, with no overlap.

## The fundamental lemma

First we look at one example of the bijection. Take $V$ with the strict labeling $3, 1, 2$. Let $\sigma(a) = 1$, $\sigma(b) = 2$ and $\sigma(c) = 2$. Sort the elements by their values, and sort equal values by their labels. So $a$ comes first, then $b$ with the label $1$, then $c$ with the label $2$. This is the linear extension $a, b, c$, with the word $312$ and the values $1, 2, 2$ in this order. The values increase weakly, and they increase strictly at the descent $1$ of $312$. For $\sigma(b) = 3$ and $\sigma(c) = 2$ the order is $a, c, b$. It gives the word $321$ and the values $1, 2, 3$, which increase strictly at both descents.

::: theorem thm:qsym-fundamental-lemma (The fundamental lemma of P-partitions) {lean="none: Mathlib has no P-partitions"}
Let $P$ be a finite poset with $n$ elements and a labeling $\theta$. Consider the pairs $(w, i)$ of a word $w \in \mathcal{L}(P, \theta)$ and a sequence $i_1 \le \dots \le i_n$ of positive integers with $i_j < i_{j+1}$ for all $j \in \operatorname{Des}(w)$. Let $w$ come from the linear extension $t_1, \dots, t_n$. Then $\sigma(t_j) = i_j$ defines a bijection from these pairs to the $(P, \theta)$-partitions. Hence

$$ K_{P, \theta} = \sum_{w \in \mathcal{L}(P, \theta)} F_{n, \operatorname{Des}(w)} , $$ {#eq:qsym-fundamental-lemma}

and $K_{P, \theta}$ is a homogeneous quasisymmetric function of degree $n$.
:::

::: proof
From $\sigma$ to a pair. Order $P$ as follows: $s$ comes before $t$ if $\sigma(s) < \sigma(t)$, or if $\sigma(s) = \sigma(t)$ and $\theta(s) < \theta(t)$. The labels are distinct, so this is a total order. Let $t_1, \dots, t_n$ be the list of $P$ in this order, let $w_j = \theta(t_j)$ and $i_j = \sigma(t_j)$.

1. The list is a linear extension. Let $s <_P t$. Then $\sigma(s) \le \sigma(t)$. If $\sigma(s) < \sigma(t)$, then $s$ comes first. If $\sigma(s) = \sigma(t)$, then $\theta(s) < \theta(t)$, because otherwise the definition asks for a strict step. So $s$ comes first in this case too.
2. The values $i_1 \le \dots \le i_n$ increase weakly, by the order. Let $j \in \operatorname{Des}(w)$, so $\theta(t_j) > \theta(t_{j+1})$. If $i_j = i_{j+1}$, the order sorts the two elements by their labels, and $\theta(t_j) < \theta(t_{j+1})$. This is false, so $i_j < i_{j+1}$.

From a pair to $\sigma$. Let $(w, i)$ be a pair as in the statement, and put $\sigma(t_j) = i_j$. Let $s = t_a$ and $t = t_b$ with $s <_P t$. Then $a < b$, since the list is a linear extension, and so $\sigma(s) = i_a \le i_b = \sigma(t)$. Now let also $\theta(s) > \theta(t)$, that is $w_a > w_b$. The word cannot increase at each step from place $a$ to place $b$. So some $j$ with $a \le j < b$ is a descent of $w$, and then $i_a \le i_j < i_{j+1} \le i_b$. So $\sigma$ is a $(P, \theta)$-partition.

The two maps are inverse to each other. Start with a pair $(w, i)$ and let $a < b$. If $i_a < i_b$, the sorted order puts $t_a$ before $t_b$. If $i_a = i_b$, then all values from place $a$ to place $b$ are equal. So no place between them is a descent, the word increases from $w_a$ to $w_b$, and the tie break also puts $t_a$ first. Hence the sorted order of $\sigma$ is $t_1, \dots, t_n$ again, and it gives back $w$ and $i$. In the other direction, the pair made from $\sigma$ gives back the values $\sigma(t_j) = i_j$ by its definition.

The monomial of $\sigma$ is $\prod_t x_{\sigma(t)} = x_{i_1} \cdots x_{i_n}$. So the P-partitions with a given $w$ contribute exactly the terms of $F_{n, \operatorname{Des}(w)}$ in @eq:qsym-fundamental. This proves @eq:qsym-fundamental-lemma. Each $F_{n, D}$ lies in $\operatorname{QSym}^n$, so $K_{P, \theta}$ does too.
:::

For the poset $V$ the lemma gives

$$ K_{V, (1, 2, 3)} = F_{3, \varnothing} + F_{3, \{2\}} , \qquad K_{V, (3, 1, 2)} = F_{3, \{1\}} + F_{3, \{1, 2\}} . $$

In the first sum, the word $123$ collects the P-partitions with $\sigma(b) \le \sigma(c)$. The word $132$ collects those with $\sigma(c) < \sigma(b)$, with the one strict step at the place $2$. This is the split of the opening into two chains.

The package computes the right side of @eq:qsym-fundamental-lemma from the list of linear extensions.

```go file=examples/D6/quasi/quasi.go region=fundamental-lemma
for _, ext := range p.LinearExtensions() {
    w := make([]int, len(ext))
    for j, t := range ext {
        w[j] = theta[t]
    }
    r = r.Add(F(p.N, Des(w)), 1)
}
```

Another function of the package counts the P-partitions directly. For each composition $\alpha$ it counts the $\sigma$ with the monomial $x_1^{\alpha_1} \cdots x_k^{\alpha_k}$, which is the coefficient of $M_\alpha$. The test compares the two sides for all $219$ partial orders on four given elements and all $24$ labelings of each, which is $5256$ cases.

## Values from zero

The opening used entries $\ge 0$ and one variable $q$. Let $\sigma$ be a map from $P$ to $\{0, 1, 2, \dots\}$ with the two conditions of @def:qsym-p-partition. Then $\sigma + 1$ is a $(P, \theta)$-partition, and each $(P, \theta)$-partition arises so from exactly one $\sigma$. The sum of the values grows by $n$. Put $x_i = q^i$ in @eq:qsym-p-partition and divide by $q^n$:

$$ \sum_{\sigma \colon P \to \{0, 1, \dots\}} q^{\sum_t \sigma(t)} = q^{-n} K_{P, \theta}(q, q^2, q^3, \dots) = K_{P, \theta}(1, q, q^2, \dots) . $$ {#eq:qsym-from-zero}

The last step holds because $K_{P, \theta}$ is homogeneous of degree $n$. So the count with values from $0$ is the principal specialization $x_i = q^{i-1}$ of $K_{P, \theta}$, as in @def:symf-principal. @sec:qsym-major-index computes this specialization for each $F_{n, D}$. Then @eq:qsym-fundamental-lemma explains the numerator $1 + q$ of @eq:qsym-opening-second: one term for each word of $V$.

::: check chk:qsym-p-partitions
1. Let $P$ be the chain $t_1 <_P t_2 <_P t_3$ with the labels $2, 3, 1$ from the bottom up. Write $K_{P, \theta}$ as one function $F_{3, D}$.
2. Let $P$ be an antichain with two elements (@def:mob-antichain), labeled $1$ and $2$. Find $\mathcal{L}(P, \theta)$ and expand $K_{P, \theta} = h_1^2$ in the basis $F_\alpha$.
3. For $V$ with the strict labeling, which pair $(w, i)$ belongs to $\sigma(a) = 2$, $\sigma(b) = 5$, $\sigma(c) = 3$?
:::
