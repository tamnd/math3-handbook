---
title: The exchange lemma
---

An independent list and a spanning list pull in opposite directions. An independent list cannot be too long, since more than $m$ vectors of $\mathbb{R}^m$ are dependent. A spanning list cannot be too short, since one vector spans only a line. The exchange lemma says that in any vector space the independent lists are never longer than the spanning lists.

::: theorem thm:exchange (Exchange lemma)
Let $\mathbf{u}_1, \dots, \mathbf{u}_m$ be linearly independent vectors that lie in $\operatorname{span}(\mathbf{w}_1, \dots, \mathbf{w}_n)$. Then $m \le n$.
:::

::: proof
Each $\mathbf{u}_j$ is a combination of the $\mathbf{w}_i$. Write
$$ \mathbf{u}_j = a_{1j}\mathbf{w}_1 + a_{2j}\mathbf{w}_2 + \dots + a_{nj}\mathbf{w}_n \qquad (j = 1, \dots, m), $$
and let $A$ be the $n \times m$ matrix with the entries $a_{ij}$. Suppose $m > n$. Then $A$ has more columns than rows, and by @cor:more-unknowns there is a nonzero $\mathbf{c}$ in $\mathbb{R}^m$ with $A\mathbf{c} = \mathbf{0}$. For this $\mathbf{c}$,
$$ c_1\mathbf{u}_1 + \dots + c_m\mathbf{u}_m = \sum_{j=1}^{m} c_j \sum_{i=1}^{n} a_{ij}\mathbf{w}_i = \sum_{i=1}^{n} \Bigl( \sum_{j=1}^{m} a_{ij}c_j \Bigr) \mathbf{w}_i = \sum_{i=1}^{n} (A\mathbf{c})_i \, \mathbf{w}_i = \mathbf{0} . $$
This is a dependence among the $\mathbf{u}_j$, with the weights $c_j$ not all 0. That contradicts their independence, so $m \le n$.
:::

The proof does not ask the $\mathbf{w}_i$ to be independent, and it does not ask the space to be $\mathbb{R}^n$. It turns the question into a homogeneous system with $n$ equations, one for each $\mathbf{w}_i$, and $m$ unknowns, one for each $\mathbf{u}_j$. The matrix $A$ need not be unique when the $\mathbf{w}_i$ are dependent, but any choice of $A$ works.

::: example ex:exchange-uses (Three uses of the lemma)
1. Any $n + 1$ vectors of $\mathbb{R}^n$ are dependent, because $\mathbf{e}_1, \dots, \mathbf{e}_n$ span $\mathbb{R}^n$. This is @cor:more-unknowns again.
2. The polynomials $1, x, \dots, x^n$ span $\mathcal{P}_n$. So any $n + 2$ polynomials of degree at most $n$ are dependent. For example, $1 + x$, $x - x^2$, $x^2$ and $5$ are dependent in $\mathcal{P}_2$, and we know it with no computation.
3. No list of $n$ vectors spans $\mathcal{P}$. The $n + 1$ monomials $1, x, \dots, x^n$ are independent (@ex:independent-polynomials), so they cannot lie in the span of $n$ vectors.
:::

## Steinitz's exchange

The lemma has its name from an older proof, which Ernst Steinitz published in 1913 [@steinitz1913]. That proof moves the vectors $\mathbf{u}_j$ into the spanning list one at a time, and moves a vector $\mathbf{w}_i$ out at each step, so that the list keeps its length and still spans. The step rests on one fact.

Let $\mathbf{w}_1, \dots, \mathbf{w}_n$ span a space $W$, and let $\mathbf{u} = b_1\mathbf{w}_1 + \dots + b_n\mathbf{w}_n$ with $b_k \neq 0$. Replace $\mathbf{w}_k$ by $\mathbf{u}$. The new list still spans $W$, because
$$ \mathbf{w}_k = \frac{1}{b_k}\Bigl( \mathbf{u} - \sum_{i \neq k} b_i\mathbf{w}_i \Bigr) $$
is in the span of the new list, and so by @eq:span-extra the span does not change. @fig:exchange-step draws one step in $\mathbb{R}^3$.

::: figure fig:exchange-step {fig=a1-exchange-step width=0.9}
One exchange step. (a) The vectors $\mathbf{w}_1$ and $\mathbf{w}_2$ span a plane $W$, and $\mathbf{u} = \mathbf{w}_1 + \mathbf{w}_2$ lies in it. (b) The weight of $\mathbf{w}_1$ is not 0, so $\mathbf{u}$ takes the place of $\mathbf{w}_1$, and $\mathbf{u}$, $\mathbf{w}_2$ span the same plane.
:::

Now take $\mathbf{u}_1, \dots, \mathbf{u}_m$ independent in $W$. Write $\mathbf{u}_1$ as a combination of the $\mathbf{w}_i$. Not all weights are 0, since $\mathbf{u}_1 \neq \mathbf{0}$, so one $\mathbf{w}_i$ can leave and $\mathbf{u}_1$ enters. After $j$ steps the list is $\mathbf{u}_1, \dots, \mathbf{u}_j$ and $n - j$ of the $\mathbf{w}_i$, and it spans $W$. Write $\mathbf{u}_{j+1}$ as a combination of this list. If all the weights on the remaining $\mathbf{w}_i$ were 0, then $\mathbf{u}_{j+1}$ would be a combination of $\mathbf{u}_1, \dots, \mathbf{u}_j$, which @prop:independence-criterion forbids. So a $\mathbf{w}_i$ with a nonzero weight is left, and it makes room for $\mathbf{u}_{j+1}$. Each step needs a $\mathbf{w}_i$ to leave, so the steps cannot outrun the $\mathbf{w}_i$, and $m \le n$.

Steinitz's proof gives more than the count: after the last step, the $\mathbf{u}_j$ together with $n - m$ of the $\mathbf{w}_i$ span $W$. This is the form of the lemma that @sec:bases uses to extend a list to a basis. The first proof is shorter, because @cor:more-unknowns did the work in Chapter 2.

::: example ex:exchange-run (Exchange in $\mathbb{R}^3$)
Let $\mathbf{w}_1, \mathbf{w}_2, \mathbf{w}_3 = \mathbf{e}_1, \mathbf{e}_2, \mathbf{e}_3$, and let $\mathbf{u}_1 = (1, 1, 0)$ and $\mathbf{u}_2 = (0, 1, 1)$. First $\mathbf{u}_1 = \mathbf{e}_1 + \mathbf{e}_2$, so $\mathbf{u}_1$ replaces $\mathbf{e}_1$, and $\mathbf{u}_1, \mathbf{e}_2, \mathbf{e}_3$ span $\mathbb{R}^3$. Next $\mathbf{u}_2 = 0\mathbf{u}_1 + \mathbf{e}_2 + \mathbf{e}_3$. The weight of $\mathbf{e}_2$ is not 0, so $\mathbf{u}_2$ replaces $\mathbf{e}_2$. The list $\mathbf{u}_1, \mathbf{u}_2, \mathbf{e}_3$ spans $\mathbb{R}^3$, and it holds the two given vectors and one standard vector.
:::

The Lean library of this book proves @thm:exchange through Mathlib, which compares the length of an independent list with the size of a spanning set. The statement is the one of the text, for lists indexed by `Fin m` and `Fin n`.

::: lean thm:exchange
:::

::: check chk:exchange
1. Can four vectors of $\mathbb{R}^3$ be independent? Can two vectors span $\mathbb{R}^3$?
2. The vectors $\mathbf{u}_1, \mathbf{u}_2, \mathbf{u}_3$ lie in the span of $\mathbf{w}_1, \mathbf{w}_2$. What does the exchange lemma say about them?
3. In @ex:exchange-run, could $\mathbf{u}_2$ replace $\mathbf{e}_3$ in place of $\mathbf{e}_2$? Could it replace $\mathbf{u}_1$?
:::
