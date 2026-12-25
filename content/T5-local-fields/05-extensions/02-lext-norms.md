---
title: Norms on a vector space
---

Let $K$ be a valued field, archimedean or not, and $V$ a vector space over $K$. As in N3, a [[norm]] on $V$ is a function $x \mapsto \lVert x \rVert$ from $V$ to the real numbers with $\lVert x \rVert > 0$ for $x \neq 0$, and for all $x, y \in V$ and $c \in K$
$$ \lVert cx \rVert = \lvert c \rvert \lVert x \rVert , \qquad \lVert x + y \rVert \leq \lVert x \rVert + \lVert y \rVert . $$
Two norms are [[equivalent-norms|equivalent]] if $a\lVert x \rVert \leq \lVert x \rVert' \leq b\lVert x \rVert$ for all $x \in V$, with constants $a, b > 0$. Then they have the same convergent sequences and the same Cauchy sequences.

For a basis $e_1, \dots, e_n$ of $V$ the *maximum norm* is
$$ \Bigl\lVert \sum x_ie_i \Bigr\rVert_{\max} = \max_i \lvert x_i \rvert . $$ {#eq:lext-max-norm}
If $K$ is complete, then $V$ is complete for the maximum norm, since a sequence is a Cauchy sequence exactly when all its coordinates are. If an extension $L$ of $K$ has an absolute value that extends the one of $K$, this absolute value is a norm on the $K$-vector space $L$.

::: theorem thm:lext-norms (Norms in finite dimension)
Let $K$ be a complete valued field and $V$ a vector space over $K$ of finite dimension. Then every two norms on $V$ are equivalent, and $V$ is complete for each norm.
:::

::: proof
We compare a norm $\lVert x \rVert$ with the maximum norm for a basis $e_1, \dots, e_n$. One direction needs no hypothesis: with $b = \sum_i \lVert e_i \rVert$ we have $\lVert x \rVert \leq b\lVert x \rVert_{\max}$. For the other direction we use induction on $n$. For $n = 0$ there is nothing to prove.

Let $n \geq 1$, and let $W_i$ be the subspace with the basis $\{e_j : j \neq i\}$. By induction $W_i$ is complete for the norm $\lVert x \rVert$. So $W_i$ is a closed set in $V$ (@thm:cmpl-closed-subspace), and so is $e_i + W_i$, because a translation keeps distances. The set $e_i + W_i$ does not contain $0$. Hence there is $\rho > 0$ with
$$ \lVert e_i + w \rVert \geq \rho \quad \text{for all } w \in W_i \text{ and all } i . $$ {#eq:lext-distance}

Now let $x = \sum x_ie_i \neq 0$, and let $x_j$ be a coordinate with the largest absolute value. Then $x_j^{-1}x \in e_j + W_j$. So $\lVert x \rVert \geq \rho\lvert x_j \rvert = \rho\lVert x \rVert_{\max}$.

So each norm is equivalent to the maximum norm, and $V$ is complete for it.
:::

::: lean thm:lext-norms
:::

If $K = \mathbb{R}$, there is a shorter proof with the compact unit sphere (@prop:nsp-norms-equivalent). Our $K$ need not be locally compact, and the proof uses only that $K$ is complete.

@fig:lext-norms shows two norms on $K^2$ for $K = \mathbb{Q}_3$. They are the maximum norm and
$$ \lVert (x, y) \rVert' = \max(\lvert x \rvert, 3\lvert x - y \rvert) , \qquad \lVert (x, y) \rVert_{\max} \leq \lVert (x, y) \rVert' \leq 3\lVert (x, y) \rVert_{\max} . $$

::: figure fig:lext-norms {fig=t5-lext-norms width=0.8}
The square $\frac13\mathbb{Z}_3 \times \frac13\mathbb{Z}_3$, cut in $81$ squares by the classes modulo $3$. The unit ball of the maximum norm is $\mathbb{Z}_3 \times \mathbb{Z}_3$ and has $9$ squares. The unit ball of $\lVert (x, y) \rVert'$ has the $3$ squares with $x \in \mathbb{Z}_3$ and $x \equiv y \pmod 3$. It contains the ball $3\mathbb{Z}_3 \times 3\mathbb{Z}_3$ (the lower left square) of the maximum norm.
:::

::: corollary cor:lext-unique (At most one extension) {lean="none: Mathlib has the uniqueness of the spectral norm among power-multiplicative norms, but not the form of the corollary for absolute values on any extension"}
Let $K$ be a complete valued field, and let $L$ be a finite extension of $K$.

1. There is at most one absolute value on $L$ that extends the one of $K$, and $L$ is complete for it.
2. Let $M$ be any extension of $K$ with an absolute value that extends the one of $K$, and let $L \subseteq M$. Then $L$ is a closed set in $M$.
:::

::: proof
1. Each such absolute value is a norm on the $K$-vector space $L$, so $L$ is complete. Let $\lvert x \rvert_1$ and $\lvert x \rvert_2$ be two of them. They are equivalent as norms, so there is $b > 0$ with $\lvert x \rvert_1 \leq b\lvert x \rvert_2$ for all $x \in L$. Put $x^m$ for $x$ and take the $m$-th root. This gives $\lvert x \rvert_1 \leq b^{1/m}\lvert x \rvert_2$ for all $m \geq 1$, so $\lvert x \rvert_1 \leq \lvert x \rvert_2$. By symmetry the two are equal.
2. By part 1 the field $L$ is complete, so it is closed in $M$ (@thm:cmpl-closed-subspace).
:::

::: example ex:lext-norms-q (A field that is not complete)
Let $K = \mathbb{Q}$ with the usual absolute value and $V = \mathbb{Q}(\sqrt2) \subset \mathbb{R}$. We compare the usual absolute value of $\mathbb{R}$ with the maximum norm for the basis $1, \sqrt2$. The powers of $\sqrt2 - 1$ are
$$ 3 - 2\sqrt2 , \quad -7 + 5\sqrt2 , \quad 17 - 12\sqrt2 , \quad \dots $$
They go to $0$ in $\mathbb{R}$, but their maximum norms $3, 7, 17, \dots$ go to infinity. So the two norms are not equivalent. The proof fails where it needs a closed subspace: $\mathbb{Q}$ is dense in $V$ for the usual absolute value.
:::

::: check chk:lext-norms
1. Verify the inequalities for $\lVert (x, y) \rVert'$, and find points where each of them is an equality.
2. Let $K$ be complete. Why is every linear map between normed $K$-vector spaces of finite dimension continuous?
3. Let $L$ be a finite extension of a complete field $K$. The sequence $a_m + b_m\alpha$ converges in $L$, with $a_m, b_m \in K$ and $\alpha \in L$, $\alpha \notin K$. Do $a_m$ and $b_m$ converge?
:::
