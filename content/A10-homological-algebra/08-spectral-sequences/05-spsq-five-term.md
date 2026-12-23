---
title: What the low corner says
---

In many problems the differentials are not known, but most of the places are $0$. Then the form of the page gives exact sequences. This section has three of them. Two of them come from the exact sequences
$$ 0 \to E_\infty^{p,q} \to E_r^{p,q} \xrightarrow{\ d_r\ } E_r^{p+r,\,q-r+1} \to E_\infty^{p+r,\,q-r+1} \to 0 $$ {#eq:spsq-one-differential}
of a differential $d_r$, if from page $r$ on no other differential at its two ends can be nonzero. One joins them with the sequences of the layers of $H$.

## Five terms

::: theorem thm:spsq-five-term (Five-term exact sequence) {lean="none: the statement uses the convergence of a spectral sequence to a filtered limit, which Mathlib does not have"}
Let $E_2^{p,q} \Rightarrow H^{p+q}$ be in the first quadrant. The sequence
$$ 0 \to E_2^{1,0} \to H^1 \to E_2^{0,1} \xrightarrow{\ d_2\ } E_2^{2,0} \to H^2 $$ {#eq:spsq-five-term}
is exact. The morphisms other than $d_2$ are edge morphisms.
:::

::: proof
By @prop:spsq-first-quadrant, $E_\infty^{1,0} = E_2^{1,0}$, and the places $(0, 1)$ and $(2, 0)$ do not change after page $3$. The differential $d_2\colon E_2^{0,1} \to E_2^{2,0}$ is the only one that leaves $(0, 1)$ or arrives at $(2, 0)$ and can be nonzero. None arrives at $(0, 1)$ from the left, and none leaves $(2, 0)$. So @eq:spsq-one-differential for it is exact. By @eq:spsq-first-quadrant-filtration there is the exact sequence
$$ 0 \to E_\infty^{1,0} \to H^1 \to E_\infty^{0,1} \to 0 , $$
and $E_\infty^{2,0} \cong F^2H^2$ is a subobject of $H^2$. So the kernel of $H^1 \to E_2^{0,1}$ is $E_2^{1,0}$, and its image is $\ker d_2$. The kernel of $E_2^{2,0} \to H^2$ is $\operatorname{im} d_2$.
:::

This is the **five-term exact sequence**. @fig:spsq-five-term shows the corner. The sequence stops at $H^2$, since $H^2$ has two more layers. @exr:spsq-seven-term finds two more terms.

::: figure fig:spsq-five-term {fig=a10-spsq-five-term width=0.95}
The low corner of page $2$. The total degree $1$ has two places, and $d_2$ is the one differential that touches the places of the sequence.
:::

## Two rows

::: proposition prop:spsq-two-rows (Two rows) {lean="none: the statement uses the convergence of a spectral sequence to a filtered limit, which Mathlib does not have"}
Let $E_2^{p,q} \Rightarrow H^{p+q}$ be in the first quadrant, and let $s \geq 1$ be such that $E_2^{p,q} = 0$ for $q \notin \{0, s\}$. Then there is a long exact sequence
$$ \cdots \to E_2^{n,0} \to H^n \to E_2^{n-s,s} \xrightarrow{\ d_{s+1}\ } E_2^{n+1,0} \to H^{n+1} \to \cdots . $$ {#eq:spsq-two-rows}
:::

::: proof
A nonzero $d_r$ has to go from the row $s$ to the row $0$, so $s - r + 1 = 0$ and $r = s + 1$. So $E_{s+1} = E_2$ and $E_{s+2} = E_\infty$, and @eq:spsq-one-differential holds for $d_{s+1}\colon E_2^{n-s,s} \to E_2^{n+1,0}$. The diagonal of $H^n$ has the two places $(n - s, s)$ and $(n, 0)$. So
$$ 0 \to E_\infty^{n,0} \to H^n \to E_\infty^{n-s,s} \to 0 $$
is exact. Join these sequences for all $n$. The image of $H^n \to E_2^{n-s,s}$ is $E_\infty^{n-s,s} = \ker d_{s+1}$. The kernel of $E_2^{n+1,0} \to H^{n+1}$ is that of $E_2^{n+1,0} \to E_\infty^{n+1,0}$, which is $\operatorname{im} d_{s+1}$. The kernel of $H^n \to E_2^{n-s,s}$ is $E_\infty^{n,0}$, the image of $E_2^{n,0}$.
:::

@fig:spsq-two-rows shows the case $s = 2$.

::: figure fig:spsq-two-rows {fig=a10-spsq-two-rows width=0.95}
A page with the rows $0$ and $2$. Only $d_3$ can be nonzero. The colored path is one part of the long exact sequence: from $E_2^{3,0}$ to $H^3$, to $E_2^{1,2}$, and by $d_3$ to $E_2^{4,0}$.
:::

::: example ex:spsq-two-rows (From the answer to the page)
A first quadrant spectral sequence of vector spaces over $K$ has two equal rows, $E_2^{p,0} \cong E_2^{p,2} \cong V^p$, and all other rows are $0$. Its limit is $H^0 = K$, and $H^n = 0$ for $n > 0$. What are the $V^p$?

By @eq:spsq-two-rows with $s = 2$ the group $E_2^{n,0} = V^n$ stands between $E_2^{n-3,2} = V^{n-3}$ and $H^n$. For $n = 0$ the sequence gives $V^0 \cong H^0 = K$. For $n = 1$ and $n = 2$ the group $V^{n-3}$ is $0$, so $V^n$ is a subspace of $H^n = 0$. For $n \geq 3$ the terms $H^{n-1}$ and $H^n$ are $0$, so $d_3\colon V^{n-3} \to V^n$ is an isomorphism. So
$$ V^p \cong K \ \text{ for } \ p = 0, 3, 6, \dots , \qquad V^p = 0 \ \text{ for all other } p . $$
Such a spectral sequence exists. By the last part of the proof of @prop:spsq-adapted, a direct sum of pairs $x \mapsto y$ and one single element gives it.
:::

So a known limit, here $0$ in all positive degrees, forces the differentials.

## Two columns, and a count

::: proposition prop:spsq-two-columns (Two columns) {lean="none: the statement uses the convergence of a spectral sequence to a filtered limit, which Mathlib does not have"}
Let $E_2^{p,q} \Rightarrow H^{p+q}$ be a spectral sequence with $E_2^{p,q} = 0$ for $p \notin \{0, 1\}$. For all $n$ there is an exact sequence
$$ 0 \to E_2^{1,n-1} \to H^n \to E_2^{0,n} \to 0 . $$ {#eq:spsq-two-columns}
:::

@exr:spsq-two-columns asks for the proof. The universal coefficient theorem and the theorem of Künneth in Chapter 5 have this form, and Chapter 9 finds them in this way.

If only finitely many places are nonzero, and they are vector spaces of finite dimension, then
$$ \sum_{p,q} (-1)^{p+q} \dim E_r^{p,q} = \sum_n (-1)^n \dim H^n $$ {#eq:spsq-euler}
for each page $r$ (@exr:spsq-euler). So the page determines the *Euler characteristic* of the limit, even if no differential is known. For the complex of @sec:spsq-opening, @eq:spsq-euler gives $0$ on each page.

::: check chk:spsq-five-term
1. In @eq:spsq-five-term let $H^1 = H^2 = 0$. What follows for $E_2$?
2. Write down @eq:spsq-two-rows for $s = 1$ and $n = 0, 1$. Compare it with the five-term sequence.
3. Page $2$ in the first quadrant has $\dim E_2^{0,0} = \dim E_2^{2,1} = 1$ and $\dim E_2^{0,2} = 2$, and all other places are $0$. Find the dimensions of all $H^n$ in all possible cases.
:::
