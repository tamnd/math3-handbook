---
title: The martingale limit
---

A supercritical line that survives tends to infinity. Is its size at time $n$ of the order $m^n$? Let $1 < m < \infty$. By @prop:mconv-branching, the ratios $W_n = Z_n / m^n$ are a nonnegative martingale, so they converge almost surely to a limit $W$ with $\mathbb{E}[W] \le 1$. If the limit is positive, the size is $Z_n \approx W m^n$. A random factor from the first generations is left, and all later growth is regular.

@fig:brp-martingale shows this for Lotka's law. If $\sigma^2 < \infty$, then $\mathbb{E}[W] = 1$ and $\operatorname{Var}(W) = \sigma^2/(m(m - 1))$ (@exr:mconv-branching-l2). For Lotka's law the variance is $15.3$. A line survives with probability $0.1203$, so given survival the mean of $W$ is $1/0.1203 = 8.31$. A surviving name is on average eight times larger than $m^n$.

::: figure fig:brp-martingale {fig=p4-brp-martingale width=1.0}
The ratios $W_n = Z_n / m^n$ for 60 simulated lines with Lotka's law. The lines that are alive after 60 generations are in colour, and the others in grey. The coloured paths move strongly at first. After generation 40 each of them is nearly level, at its own height.
:::

For one family of laws the law of $W$ is known exactly.

::: example ex:brp-geometric-limit (The limit for geometric offspring)
Let $p_k = (1 - r) r^k$ for $k \ge 0$, with $\frac12 < r < 1$. The mean is $m = \frac{r}{1 - r} > 1$, and $f(s) = \frac{1}{1 + m (1 - s)}$. As in @ex:brp-geometric we look at one divided by $1 - f$. Here $\frac{1}{1 - f(s)} = 1 + \frac{1}{m (1 - s)}$, and $n$ such steps give
$$ \frac{1}{1 - f_n(s)} = 1 + \frac1m + \cdots + \frac{1}{m^{n-1}} + \frac{1}{m^n (1 - s)} . $$
For $s = 0$ and $n \to \infty$ the right side tends to $\frac{m}{m - 1}$. So the line survives with probability $a = 1 - q = \frac{m - 1}{m}$, and $q = \frac1m$.

Now let $u > 0$ and $s = e^{-u/m^n}$, so that $f_n(s) = \mathbb{E}[e^{-u W_n}]$. Then $m^n (1 - s) \to u$, and $W_n \to W$ gives
$$ \mathbb{E}[e^{-uW}] = 1 - \frac{1}{1/a + 1/u} = q + (1 - q) \, \frac{a}{a + u} . $$
The last fraction belongs to the exponential law with the mean $\frac1a$. These means determine the law, by the argument with polynomials for @prop:brp-yaglom. So $W = 0$ with probability $q$, and given survival $W$ is exponential with the mean $\frac{m}{m - 1}$. For $m = 2$, half of the lines die out, and a surviving line has a size of about $2^n$ times an exponential variable with the mean 2. The Yule process of Chapter 6 has a limit of the same kind in continuous time (@prop:ctq-yule).
:::

But for other laws the limit can be $0$ on survival. Then $m^n$ is the wrong measure of the size. The theorem of this section says exactly when. Its condition is a little stronger than a finite mean.

::: theorem thm:brp-kesten-stigum (Kesten-Stigum theorem) {lean="none: the Kesten-Stigum theorem is not in Mathlib and needs the spine method"}
Let $1 < m < \infty$, and let $\log^+ x = \max(\log x, 0)$ with $\log^+ 0 = 0$.

1. If $\mathbb{E}[\xi \log^+ \xi] < \infty$, then $\mathbb{E}[W] = 1$, and almost surely $W > 0$ if the line survives.
2. If $\mathbb{E}[\xi \log^+ \xi] = \infty$, then $W = 0$ almost surely.
:::

The **Kesten-Stigum theorem** is from 1966 [@kestenstigum1966]. We follow the proof of Lyons, Pemantle and Peres [@lyonspemantleperes1995], which looks at the line in a second way: from the point of view of a random member of a late generation. Such a member is more likely to come from a large family.

::: definition def:brp-size-biased (Size-biased law)
Let $0 < m < \infty$. The **size-biased law** of the offspring distribution $(p_k)$ is
$$ \hat p_k = \frac{k p_k}{m} , \qquad k = 1, 2, \ldots $$
:::

::: lean def:brp-size-biased
:::

For Lotka's law $\hat p_1 = 0.184$ and $\hat p_2 = 0.222$. The mean of the size-biased law is $\mathbb{E}[\xi^2]/m = 3.37$. So if you pick a son at random from all sons, his father has on average $3.37$ sons, and not $1.15$.

## The tree with a spine

Draw a line as a tree, as in @fig:brp-opening, and order the children of each individual. Let $\mathbb{P}$ be the law of this tree, and let $\mathcal{F}_n$ be the σ-algebra of the generations up to $n$. Now build a second random tree with one marked path, the spine (@fig:brp-spine).

1. The founder $v_0$ is on the spine.
2. The number of children of each individual $v_j$ on the spine has the size-biased law. One of them, chosen uniformly, is the next individual $v_{j+1}$ of the spine.
3. For all other individuals this number has the law $(p_k)$. All these choices are independent.

Since $\hat p_0 = 0$, the spine never ends. Let $\mathbb{Q}$ be the law of the second tree when we forget which path was marked.

::: figure fig:brp-spine {fig=p4-brp-spine width=0.85}
A tree with a spine, up to generation 4. The spine $v_0, v_1, \ldots, v_4$ is in colour. The individuals $v_0, \ldots, v_3$ have $\hat p$-many children, and the grey subtrees that hang from the spine are ordinary branching trees.
:::

::: lemma lem:brp-spine (Change of law) {lean="none: the proof needs the Galton-Watson tree and a change of measure on it, which Mathlib does not have"}
For each $n$, $\mathbb{Q}(A) = \mathbb{E}[W_n ; A]$ for $A \in \mathcal{F}_n$. Moreover
$$ \mathbb{E}[W] = \mathbb{Q}\big( \liminf_n W_n < \infty \big) . $$
:::

::: proof
*The density.* Let $t$ be a finite tree with at most $n$ generations after the founder, and let $c(v)$ be the number of children of $v$. The first $n$ generations are $t$ with the probability $\mathbb{P}(t) = \prod_v p_{c(v)}$ over the individuals $v$ in the generations before $n$. For the second tree, fix also the end $v_n$ of the spine, a member of generation $n$ of $t$. This fixes $v_0, \ldots, v_n$. The probability of $t$ with this spine is
$$ \prod_{j=0}^{n-1} \hat p_{c(v_j)} \frac{1}{c(v_j)} \prod_{v \ne v_0, \ldots, v_{n-1}} p_{c(v)} = m^{-n} \, \mathbb{P}(t) , $$
since $\hat p_k / k = p_k / m$. There are $Z_n(t)$ choices of $v_n$, so $\mathbb{Q}(t) = Z_n(t) \, m^{-n} \, \mathbb{P}(t)$. There are countably many such trees, and each event in $\mathcal{F}_n$ is a union of them.

*Convergence under $\mathbb{Q}$.* By the first part, $W_n > 0$ almost surely under $\mathbb{Q}$. For $A \in \mathcal{F}_n$,
$$ \mathbb{E}_{\mathbb{Q}}[1/W_{n+1} ; A] = \mathbb{P}(A \cap \{Z_{n+1} > 0\}) \le \mathbb{P}(A \cap \{Z_n > 0\}) = \mathbb{E}_{\mathbb{Q}}[1/W_n ; A] . $$
So $1/W_n$ is a nonnegative supermartingale under $\mathbb{Q}$, and it converges (@prop:mconv-supermartingale). Hence $W_n$ converges in $(0, \infty]$, and $\liminf_n W_n < \infty$ is the same as $\sup_n W_n < \infty$, up to a null set of $\mathbb{Q}$.

*The mean.* Let $K > 0$ and $B_n = \{W_j \le K \text{ for } j \le n\} \in \mathcal{F}_n$. Then $\mathbb{E}[W_n ; B_n] = \mathbb{Q}(B_n)$. The variables $W_n \mathbf{1}_{B_n}$ are bounded by $K$. Under $\mathbb{P}$ they converge to $W \mathbf{1}_{B}$ with $B = \{\sup_j W_j \le K\}$. So $\mathbb{E}[W ; \sup_j W_j \le K] = \mathbb{Q}(\sup_j W_j \le K)$. Let $K \to \infty$. Under $\mathbb{P}$ the supremum is finite almost surely, and the left side tends to $\mathbb{E}[W]$.
:::

The first part has a use of its own. Take $A = \{Z_n > 0\}$ and the variable $1/W_n$: it gives $\mathbb{P}(Z_n > 0) = \mathbb{E}_{\mathbb{Q}}[1/W_n] = m^n \, \mathbb{E}_{\mathbb{Q}}[1/Z_n]$, for each $m \in (0, \infty)$. For a given mean, lines survive more often if the tree with a spine grows slowly.

So the question "is $W = 0$ under $\mathbb{P}$?" becomes "is $W_n$ unbounded under $\mathbb{Q}$?". Under $\mathbb{Q}$ we can see the answer: the large families along the spine decide.

::: proof (Proof of @thm:brp-kesten-stigum)
Let $X_j$ be the number of children of $v_{j-1}$. Under $\mathbb{Q}$ the $X_1, X_2, \ldots$ are i.i.d. with the law $\hat p$, and
$$ \mathbb{E}_{\mathbb{Q}}[\log X_1] = \sum_{k \ge 1} \frac{k p_k}{m} \log k = \frac1m \, \mathbb{E}[\xi \log^+ \xi] . $$
For $c > 0$ the tail formula (@prop:tail-formula), applied to the integer part of $(\log X_1)/c$, shows that $\sum_n \mathbb{Q}(\log X_n > cn)$ is finite if this mean is finite, and infinite if not. By the two lemmas of Borel and Cantelli, $\log X_n > cn$ then happens for finitely many $n$ only, or for infinitely many, almost surely.

*Part 2.* The mean is infinite. Generation $n$ contains all children of $v_{n-1}$, so $W_n \ge X_n / m^n$. For each $c$ there are infinitely many $n$ with $X_n > e^{cn}$, and with $c > \log m$ this gives $\sup_n W_n = \infty$ almost surely under $\mathbb{Q}$. The lemma gives $\mathbb{E}[W] = 0$.

*Part 1.* The mean is finite. Generation $n$ consists of $v_n$ and of the descendants of the $X_j - 1$ siblings of $v_j$, for $j = 1, \ldots, n$. A sibling of $v_j$ starts an ordinary line, with $m^{n - j}$ descendants on average in generation $n$. So, given all $X_j$,
$$ \mathbb{E}_{\mathbb{Q}}[W_n \mid X_1, X_2, \ldots] = m^{-n} + \sum_{j=1}^{n} (X_j - 1) \, m^{-j} \le B = 1 + \sum_{j=1}^{\infty} X_j \, m^{-j} . $$
Take $0 < c < \log m$. Almost surely $X_j \le e^{cj}$ for all large $j$, so $B < \infty$. For $b > 0$, Fatou's lemma gives $\mathbb{E}_{\mathbb{Q}}[\liminf_n W_n ; B \le b] \le b$. So $\liminf_n W_n < \infty$ almost surely on $\{B \le b\}$ for each $b$, and hence almost surely. The lemma gives $\mathbb{E}[W] = 1$.

*Positive on survival.* Let $r = \mathbb{P}(W = 0)$. By @eq:brp-property with $j = 1$, given $Z_1 = k$ the limit $W$ is $\frac1m$ times a sum of $k$ independent copies of $W$. It is $0$ exactly when all copies are $0$, so $r = \sum_k p_k r^k = f(r)$. As $m > 1$, some $p_k$ with $k \ge 2$ is positive, $f$ is strictly convex, and $f(s) = s$ has at most the two roots $q$ and $1$ in $[0, 1]$. In part 1, $\mathbb{E}[W] = 1$ excludes $r = 1$. So $r = q$. Extinction implies $W = 0$ and has the same probability $q$, so the two events are equal up to a null set.
:::

::: example ex:brp-log-heavy (A finite mean is not enough)
Let $p_k = \frac{C}{k^2 (\log k)^2}$ for $k \ge 3$, and $p_0 = 1 - \sum_{k \ge 3} p_k$, with a constant $C > 0$. The mean is $C \sum_{k \ge 3} \frac{1}{k (\log k)^2} < \infty$, and it is larger than 1 for a suitable $C$, since $k p_k \ge 3 p_k$ allows $p_0 = \frac12$ and $m \ge \frac32$. But $\mathbb{E}[\xi \log^+ \xi] = C \sum_{k \ge 3} \frac{1}{k \log k} = \infty$. So $Z_n / m^n \to 0$ even on survival. The mean $m^n$ comes from huge families that are so rare that a single line does not meet them often enough.
:::

The size is then smaller than $m^n$, but not by an exponential factor: on survival $\frac1n \log Z_n \to \log m$ in each case with $1 < m < \infty$ (@exr:brp-growth-rate).

::: check chk:brp-martingale
1. Let $p_0 = \frac14$ and $p_2 = \frac34$. Find $\hat p$, and describe the tree under $\mathbb{Q}$.
2. In the proof of part 1, where do we use $m > 1$?
3. @lem:brp-spine and its proof hold for each $m \in (0, \infty)$. What does it say for $m = 1$? Compare with @thm:brp-criticality.
:::
