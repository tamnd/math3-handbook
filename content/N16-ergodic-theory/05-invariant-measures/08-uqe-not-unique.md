---
title: Minimal and not uniquely ergodic
---

If a uniquely ergodic map has an invariant measure that is positive on each nonempty open set, then the map is minimal. For then the averages of a continuous function $f \ge 0$ with $f \ne 0$ tend to $\int f \, d\mu > 0$ at each point, so each orbit visits each nonempty open set. Conversely, does a minimal map have only one invariant measure? For rotations of compact groups and for primitive substitutions it does, but not in general.

| | uniquely ergodic | not uniquely ergodic |
| --- | --- | --- |
| minimal | irrational rotations, primitive substitutions | @thm:uqe-minimal-torus, @thm:uqe-minimal-subshift |
| not minimal | $x \mapsto \frac x2$ on $[0, 1]$ | $x \mapsto x^2$ on $[0, 1]$, the doubling map |

The two theorems of the table are not proved in the text. The solutions of @exr:uqe-minimal-torus and @exr:uqe-minimal-subshift prove them.

::: theorem thm:uqe-minimal-torus (A minimal skew product, stated)
There are an irrational $\alpha$ and a continuous $c : \mathbb{T} \to \mathbb{T}$ such that the homeomorphism $F(x, y) = (x + \alpha, y + c(x))$ of $\mathbb{T}^2$ is minimal and not uniquely ergodic.
:::

The source is [@furstenberg1961]. The reason is a measurable function $g : \mathbb{T} \to \mathbb{T}$ with $g(x + \alpha) - g(x) = c(x)$ for almost every $x$. No multiple $l g$ with $l \ne 0$ is equal almost everywhere to a continuous function. Then $y - g(x)$ is invariant under $F$, and the graph of $g$, moved up by a constant, carries an ergodic measure. For each constant this is another measure. But the graph is so ragged that it comes close to each point of the torus.

::: theorem thm:uqe-minimal-subshift (A minimal subshift, stated)
There is a closed set $X \subseteq \Sigma_2^{\pm}$ with $\sigma(X) = X$ such that $\sigma$ is minimal on $X$ and has at least two ergodic measures.
:::

Oxtoby constructed such a subshift [@oxtoby1952]. The construction in @exr:uqe-minimal-subshift is a different one. It starts with the words $A_0 = 0$ and $B_0 = 1$ and repeats
$$ A_{i+1} = A_i A_i \dots A_i B_i , \qquad B_{i+1} = A_i B_i \dots B_i B_i $$ {#eq:uqe-oxtoby}
with $n_i$ equal words in each row and one other. Both words occur in both rows, so the system is minimal. But if $n_i$ grows fast, then the $A_i$ keep a small share of ones and the $B_i$ a large share.

::: pitfall pit:uqe-dense-orbits (Dense is not equidistributed)
For the map of @thm:uqe-minimal-torus all orbits are dense, but there are two orbits and a continuous function whose averages on them have different limits.
:::

::: check chk:uqe-not-unique
1. Let $T$ be uniquely ergodic with the measure $\mu$, and let $K$ be the smallest closed set with $\mu(K) = 1$. Show that each minimal set of $T$ is equal to $K$.
2. Let $n_i = 3$ in @eq:uqe-oxtoby. Find the share of ones in $A_1$, $B_1$, $A_2$ and $B_2$.
3. Let $c(x) = g(x + \alpha) - g(x)$ with a continuous $g$. Why is $F$ not minimal?
:::
