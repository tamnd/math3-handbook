---
title: Cycle type and conjugacy
---

The decomposition of @thm:alt-cycle-decomposition gives each permutation a shape: how many cycles of each length it has. Conjugation keeps the shape and changes only the names of the points. This section shows that the shape is all that conjugation keeps, and counts the permutations of each shape.

## Cycle type

::: definition def:alt-cycle-type (Cycle type)
Let $\sigma \in S_n$. Write the lengths of the cycles of $\sigma$ in decreasing order, with each fixed point as a cycle of length 1. This list of positive integers, with sum $n$, is the **cycle type** of $\sigma$. We write it as a sum, such as $4 + 3 + 2$.
:::

::: lean def:alt-cycle-type
:::

The permutation of @fig:alt-cycle-arrows has the cycle type $4 + 3 + 2$, and a transposition in $S_5$ has the cycle type $2 + 1 + 1 + 1$. A list of positive integers in decreasing order with sum $n$ is a partition of the number $n$. Each partition of $n$ is the cycle type of some permutation: cut $1, 2, \dots, n$ into consecutive blocks of the given lengths, and turn each block as a cycle. The number 5 has seven partitions, and they are the seven boxes of @fig:alt-classes-s5. The cycle type gives the order, by @prop:grp-permutation-order: it is the lcm of the parts.

## Conjugation renames the points

@ex:hom-conjugate-permutations found the rule for conjugates in $S_n$. If $\tau(i) = j$, then $\sigma\tau\sigma^{-1}$ sends $\sigma(i)$ to $\sigma(j)$. So the arrow picture of $\sigma\tau\sigma^{-1}$ is the picture of $\tau$ with each label $i$ replaced by $\sigma(i)$:
$$ \sigma\,(a_1\ a_2\ \dots\ a_k)\,\sigma^{-1} = (\sigma(a_1)\ \sigma(a_2)\ \dots\ \sigma(a_k)) . $$ {#eq:alt-relabel}
For a product of disjoint cycles we apply @eq:alt-relabel to each factor, since $\sigma(c_1 c_2)\sigma^{-1} = (\sigma c_1 \sigma^{-1})(\sigma c_2 \sigma^{-1})$. @fig:alt-conjugate-relabel shows the rule for $\tau = (1\ 2\ 3)(4\ 5)$ and $\sigma = (1\ 4)(2\ 5)$.

::: figure fig:alt-conjugate-relabel {fig=a3-alt-conjugate-relabel width=0.85}
Conjugation as a relabelling. Left: $\tau = (1\ 2\ 3)(4\ 5)$ as two loops. Right: the same loops with each label $i$ replaced by $\sigma(i)$, for $\sigma = (1\ 4)(2\ 5)$. The result is $\sigma\tau\sigma^{-1} = (4\ 5\ 3)(1\ 2)$, with the same cycle type $3 + 2$.
:::

::: theorem thm:alt-conjugacy (Conjugacy in $S_n$)
Two permutations in $S_n$ are conjugate exactly when they have the same cycle type. So the conjugacy classes of $S_n$ match the partitions of $n$.
:::

::: proof
If $\rho = \sigma\tau\sigma^{-1}$, then by @eq:alt-relabel the cycles of $\rho$ are the cycles of $\tau$ with new labels, and they have the same lengths. The fixed points of $\rho$ are the images under $\sigma$ of the fixed points of $\tau$. So $\rho$ and $\tau$ have the same cycle type.

Conversely, let $\tau$ and $\rho$ have the same cycle type. Write the cycles of $\tau$, fixed points included, one after the other in a row, longest first. Write the cycles of $\rho$ below them in the same way, so that each cycle of $\rho$ stands below a cycle of $\tau$ of the same length. Each of the numbers $1, \dots, n$ appears once in each row. Let $\sigma$ be the permutation that sends each number of the top row to the number below it. Then $\sigma$ sends each cycle $(a_1\ \dots\ a_k)$ of $\tau$ to the cycle $(\sigma(a_1)\ \dots\ \sigma(a_k))$ of $\rho$ below it, so $\sigma\tau\sigma^{-1} = \rho$ by @eq:alt-relabel.
:::

::: lean thm:alt-conjugacy
:::

For example, let $\tau = (1\ 2\ 3)(4\ 5)$ and $\rho = (2\ 5\ 4)(1\ 3)$ in $S_5$. Write
$$ \begin{matrix} (1 & 2 & 3) & (4 & 5) \\ (2 & 5 & 4) & (1 & 3) \end{matrix} $$
and read off $\sigma$: $1 \mapsto 2$, $2 \mapsto 5$, $3 \mapsto 4$, $4 \mapsto 1$, $5 \mapsto 3$. So $\sigma = (1\ 2\ 5\ 3\ 4)$ and $\sigma\tau\sigma^{-1} = \rho$. Other ways to write $\rho$ give other $\sigma$. Starting the 3-cycle at 5, as $(5\ 4\ 2)$, gives a second one. @exr:alt-conjugators counts them all.

## The size of a class

To count the permutations of a given cycle type, fill a template. For the type $3 + 2$ in $S_5$, the template is $(\cdot\ \cdot\ \cdot)(\cdot\ \cdot)$. There are $5! = 120$ ways to write the numbers $1, \dots, 5$ in the five places. Each permutation of the type comes from $3 \cdot 2 = 6$ fillings, since the 3-cycle can start at any of its 3 points and the transposition at either of its 2 points. So there are $120/6 = 20$ permutations of the type $3 + 2$. When several cycles have the same length, the fillings can also exchange whole cycles.

::: proposition prop:alt-class-size (The size of a class)
Let a partition of $n$ have $m_k$ parts equal to $k$, for $k = 1, \dots, n$. The number of permutations in $S_n$ with this cycle type is
$$ \frac{n!}{\prod_{k} k^{m_k}\, m_k!} . $$ {#eq:alt-class-size}
The centralizer of each such permutation has $\prod_k k^{m_k} m_k!$ elements.
:::

::: proof
Make a template with $m_k$ empty cycles of length $k$ for each $k$, fixed points included as cycles of length 1. Filling the $n$ places with $1, \dots, n$ in all $n!$ ways gives every permutation of the type. By the uniqueness in @thm:alt-cycle-decomposition, two fillings give the same permutation exactly when they differ by the starting points of some cycles and the order of the cycles of equal length. Each cycle of length $k$ has $k$ starting points, and the $m_k$ cycles of length $k$ can be put in $m_k!$ orders. So each permutation comes from exactly $\prod_k k^{m_k} m_k!$ fillings, which gives @eq:alt-class-size. By @thm:alt-conjugacy the permutations of the type form one conjugacy class, and by @prop:act-class-size its size is $[S_n : C_{S_n}(\sigma)]$. So $|C_{S_n}(\sigma)| = \prod_k k^{m_k} m_k!$.
:::

::: lean prop:alt-class-size
:::

For $S_5$, the seven partitions give the classes of @fig:alt-classes-s5. Their sizes are
$$ 1 + 10 + 15 + 20 + 20 + 30 + 24 = 120 . $$
For instance, the type $2 + 2 + 1$ has $m_2 = 2$ and $m_1 = 1$, so its class has $120/(2^2 \cdot 2! \cdot 1) = 15$ elements. The class of 5-cycles has $120/5 = 24$ elements. The classes of $S_4$ in @fig:act-classes-s4 come from the same formula.

::: figure fig:alt-classes-s5 {fig=a3-alt-classes-s5 width=1.0}
The seven conjugacy classes of $S_5$, one for each partition of 5. Each box shows the shape of the cycles, the size of the class and the order of its elements. The four shaded classes consist of even permutations (@sec:alt-sign); together they hold 60 elements.
:::

::: example ex:alt-centralizer (A centralizer)
The class of $(1\ 2\ 3)$ in $S_5$ has the type $3 + 1 + 1$ and $120/(3 \cdot 1 \cdot 2!) = 20$ elements. So its centralizer has $120/20 = 6$ elements. Six are easy to find: the powers of $(1\ 2\ 3)$ commute with it, and so does $(4\ 5)$, which is disjoint from it. So the centralizer is $\{ (1\ 2\ 3)^i (4\ 5)^j : 0 \leq i \leq 2,\ 0 \leq j \leq 1 \}$, a cyclic group of order 6 generated by $(1\ 2\ 3)(4\ 5)$.
:::

::: check chk:alt-conjugacy
1. Are $(1\ 2)(3\ 4\ 5)$ and $(1\ 4\ 2)(3\ 5)$ conjugate in $S_5$? Find a $\sigma$ that conjugates the first to the second.
2. How many 4-cycles does $S_6$ have?
3. How many elements does the centralizer of $(1\ 2)(3\ 4)$ in $S_4$ have? List them.
:::
