---
title: Banach limits
---

Section 4.1 asked for an extension of the limit from $c$ to $\ell^\infty$ with the norm $1$. @thm:hahn-norming gives one at once. Banach asked for more: a functional that assigns a limit to each bounded sequence, and that keeps the properties of the limit that make sense for all bounded sequences [@banach1932].

## The definition

Let $S^*$ be the left shift on $\ell^\infty$, so $S^* (x_1, x_2, \ldots) = (x_2, x_3, \ldots)$, as in Chapter 3. Write $x \ge 0$ when $x_k \ge 0$ for all $k$, and let $\mathbf{1} = (1, 1, \ldots)$.

::: definition def:hahn-banach-limit (Banach limit)
A **Banach limit** is a linear functional $L$ on $\ell^\infty$ with these three properties:

1. $L(S^* x) = L(x)$ for each $x \in \ell^\infty$;
2. $L(x) \ge 0$ for each $x \ge 0$;
3. $L(\mathbf{1}) = 1$.
:::

The ordinary limit has the three properties on $c$. Property 1 says that the first term does not matter. Property 2 gives $L(x) \le L(y)$ when $x_k \le y_k$ for all $k$.

## Existence

::: theorem thm:hahn-banach-limit-exists (Banach limits exist)
There is a Banach limit. Each Banach limit $L$ has
$$ \liminf_k x_k \le L(x) \le \limsup_k x_k \qquad \text{for each } x \in \ell^\infty . $$
So $L(x) = \lim_k x_k$ for each $x \in c$, $L$ is bounded, and $\lVert L \rVert = 1$.
:::

::: proof
For $x \in \ell^\infty$ let $A_n x = (x_1 + \dots + x_n)/n$ be the average of the first $n$ terms, and let
$$ p(x) = \limsup_n A_n x . $$
Each $|A_n x| \le \lVert x \rVert_\infty$, so $p(x)$ is a real number. Each $A_n$ is linear, so $p$ is sublinear, by the remarks after @def:hahn-sublinear. Apply @thm:hahn-dominated with $M = \{0\}$ and $f = 0$. It gives a linear $L$ on $\ell^\infty$ with $L \le p$, and so $-p(-x) \le L(x) \le p(x)$.

We check the three properties. For each $x$,
$$ A_n (S^* x - x) = \frac{(x_2 + \dots + x_{n+1}) - (x_1 + \dots + x_n)}{n} = \frac{x_{n+1} - x_1}{n} , $$
which tends to $0$. So $p(S^* x - x) = 0$ and $p(x - S^* x) = 0$, and both bounds give $L(S^* x - x) = 0$. If $x \ge 0$, then $A_n(-x) \le 0$, so $L(-x) \le p(-x) \le 0$ and $L(x) \ge 0$. Finally $A_n \mathbf{1} = 1$ for each $n$, so $p(\mathbf{1}) = 1 = -p(-\mathbf{1})$ and $L(\mathbf{1}) = 1$.

Now let $L$ be any Banach limit, let $x \in \ell^\infty$ and let $s > \limsup_k x_k$. Then $x_k \le s$ for all $k > N$, for some $N$. The sequence $(S^*)^N x$ has the terms $x_{N+1}, x_{N+2}, \ldots$, so $s \mathbf{1} - (S^*)^N x \ge 0$. By properties 1, 2 and 3, $L(x) = L((S^*)^N x) \le s$. So $L(x) \le \limsup_k x_k$. The same bound for $-x$ gives $L(x) \ge \liminf_k x_k$. For $x \in c$ the two bounds are equal to $\lim_k x_k$. They also give $|L(x)| \le \lVert x \rVert_\infty$, and $L(\mathbf{1}) = 1$, so $\lVert L \rVert = 1$.
:::

The Banach limit of the proof has the stronger bound $\liminf_n A_n x \le L(x) \le \limsup_n A_n x$, since $L \le p$. So it gives the mean value $\lim_n A_n x$ to each sequence whose averages converge. Other Banach limits can differ from this one.

Different Banach limits can give different values to one sequence. They all agree on a sequence whose averages over long windows are uniformly close to one number $\ell$: each Banach limit gives $\ell$. The next example uses this idea.

::: example ex:hahn-squares (The squares)
Let $x_k = 1$ if $k$ is a square and $x_k = 0$ otherwise. Fix $n$, and let $y_k = (x_k + x_{k+1} + \dots + x_{k+n-1})/n$ be the average over the window of $n$ terms that starts at $k$. Then $y = \frac1n \sum_{j < n} (S^*)^j x$, so each Banach limit has $L(y) = L(x)$. The square roots of the squares in the window lie in $[\sqrt{k}, \sqrt{k + n - 1}]$, an interval of length less than $\sqrt{n}$. So the window holds at most $1 + \sqrt{n}$ squares, and $0 \le y_k \le (1 + \sqrt{n})/n$. By @thm:hahn-banach-limit-exists, $0 \le L(x) = L(y) \le (1 + \sqrt{n})/n$. Let $n \to \infty$ to get $L(x) = 0$ for each Banach limit $L$. @fig:hahn-banach-limit shows $x$ and the largest window average.
:::

::: figure fig:hahn-banach-limit {fig=n7-hahn-banach-limit width=0.95}
Left: the sequence $x$ with $x_k = 1$ at the squares, for $k \le 40$. Right: the largest average of $x$ over a window of $n$ consecutive terms, for $n \le 60$, and the bound $(1 + \sqrt{n})/n$. Both tend to $0$, so each Banach limit gives $L(x) = 0$.
:::

## The dual of $\ell^\infty$

Chapter 3 found that the dual of $\ell^\infty$ contains $\ell^1$ through $b \mapsto \varphi_b$, and it promised that the dual is larger.

::: corollary cor:hahn-ellinfty-dual (The dual of $\ell^\infty$ is larger than $\ell^1$)
No Banach limit is of the form $\varphi_b(x) = \sum_k b_k x_k$ with $b \in \ell^1$. So the map $b \mapsto \varphi_b$ from $\ell^1$ into $(\ell^\infty)^*$ is not onto.
:::

::: proof
Let $L$ be a Banach limit. Each $e_k$ lies in $c$ with the limit $0$, so $L(e_k) = 0$ by @thm:hahn-banach-limit-exists. If $L = \varphi_b$, then $b_k = \varphi_b(e_k) = 0$ for each $k$, so $L = 0$. This is false, since $L(\mathbf{1}) = 1$.
:::

The same proof shows more. Each extension of the limit from $c$ to $\ell^\infty$ vanishes at each $e_k$, so it is not of the form $\varphi_b$. The functional that answers the question of Section 4.1 is new, and the Hahn-Banach theorem gives it without a formula. No formula for a Banach limit is known, and our proof needs Zorn's lemma, since $\ell^\infty$ is not separable.

## A finitely additive density

A Banach limit gives a size to each subset of the positive integers. For $A \subseteq \{1, 2, 3, \ldots\}$ let $1_A$ be the sequence with $1$ at the elements of $A$ and $0$ elsewhere, and let $\mu(A) = L(1_A)$. Then:

- $0 \le \mu(A) \le 1$, and $\mu$ of the set of all positive integers is $1$;
- $\mu(A \cup B) = \mu(A) + \mu(B)$ for disjoint $A$ and $B$, since $1_{A \cup B} = 1_A + 1_B$;
- $\mu(A + 1) = \mu(A)$, since $S^* 1_{A + 1} = 1_A$, where $A + 1 = \{ a + 1 : a \in A \}$;
- $\mu(A) = 0$ for each finite $A$, since then $1_A \in c_0$;
- $\mu$ of the set of the squares is $0$, by @ex:hahn-squares.

For the Banach limit of the proof of @thm:hahn-banach-limit-exists, $\mu(A)$ is the natural density $\lim_n |A \cap \{1, \dots, n\}|/n$ when this limit exists. But $\mu$ is not a measure in the sense of N6. The positive integers are the union of the countably many sets $\{ k \}$, each with $\mu(\{ k \}) = 0$, while $\mu$ of the union is $1$. So $\mu$ is additive for finite unions, but not for countable unions.

::: check chk:hahn-banach-limit
1. Let $x_k = 1$ if $k$ is a power of $2$ and $x_k = 0$ otherwise. Show that $L(x) = 0$ for each Banach limit $L$.
2. Is $x \mapsto \limsup_k x_k$ linear on $\ell^\infty$? Use the sequence of @ex:hahn-squares to decide.
3. Let $L$ be a Banach limit and $x \in \ell^\infty$. Show that $L(x) = L(y)$ when $x_k = y_k$ for all $k \ge 100$.
:::
