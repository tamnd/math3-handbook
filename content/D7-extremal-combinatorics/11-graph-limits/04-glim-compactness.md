---
title: A compact space
---

## Averages over a partition

Let $\mathcal{P}$ be a finite partition of $[0, 1]$ into Borel sets $S_1, \dots, S_k$, and let $W$ be a graphon. Let $W_{\mathcal{P}}$ be the function whose value on $S_i \times S_j$ is the mean of $W$ on this set, or 0 if $\lvert S_i \rvert \lvert S_j \rvert = 0$. This is a graphon again. It is the conditional expectation of $W$ for the partition of the square into the sets $S_i \times S_j$ (@prop:cexp-partition). @fig:glim-martingale shows it for partitions into intervals.

::: figure fig:glim-martingale {fig=d7-glim-martingale width=1}
Averages of the graphon $W(x, y) = \min(x, y) / \max(x, y)$ over squares with the sides $\frac{1}{2}$, $\frac{1}{4}$ and $\frac{1}{8}$, and $W$ itself. The gray of a square is the mean of the gray of its four quarters in the next picture. So the pictures form a martingale.
:::

The weak regularity lemma of Chapter 4 has a form for graphons, with the same proof. @exr:glim-weak asks for it.

::: lemma lem:glim-weak (Weak regularity lemma for graphons)
Let $W$ be a graphon, $0 < \varepsilon \le 1$, and let $\mathcal{P}_0$ be a partition of $[0, 1]$ into $m_0$ Borel sets. Then $\mathcal{P}_0$ has a refinement $\mathcal{P}$ with at most $m_0 \, 4^{1/\varepsilon^2}$ parts and with $\lVert W - W_{\mathcal{P}} \rVert_\square \le \varepsilon$.
:::

The number of parts does not depend on $W$. This is why a sequence of graphons has a limit: up to an error $\varepsilon$ each member is described by a bounded number of real numbers, and bounded sequences of real numbers have convergent subsequences.

## The theorem

::: theorem thm:glim-compactness (Lovász and Szegedy)
Every sequence $W_1, W_2, \dots$ of graphons has a subsequence $(W_{n_j})$ and a graphon $U$ with $\delta_\square(W_{n_j}, U) \to 0$.
:::

So the metric space of the classes of equivalent graphons is compact.

::: proof
Plan: approximate each $W_n$ by averages over nested partitions, with the error $\frac{1}{k}$ in step $k$. Rearrange $[0, 1]$ so that the parts become intervals. Choose a subsequence for which the averages converge for every $k$. The limits of the averages form a martingale, and its limit is $U$.

*Step 1: nested partitions.* There are whole numbers $1 = m_0 \le m_1 \le m_2 \le \dots$, which do not depend on $n$, and for each $n$ partitions $\mathcal{P}_{n,0}, \mathcal{P}_{n,1}, \dots$ of $[0, 1]$. The partition $\mathcal{P}_{n,0}$ has one part. For $k \ge 1$ the partition $\mathcal{P}_{n,k}$ refines $\mathcal{P}_{n,k-1}$, has $m_k$ parts and satisfies
$$ \lVert W_n - (W_n)_{\mathcal{P}_{n,k}} \rVert_\square \le \frac{1}{k} \qquad (k \ge 1) . $$ {#eq:glim-nested}
This follows from @lem:glim-weak with $\varepsilon = \frac{1}{k}$. We allow empty parts, and add empty parts so that each part of $\mathcal{P}_{n,k-1}$ is divided into the same number $r_k$ of parts, with $m_k = r_k m_{k-1}$. We number the parts of $\mathcal{P}_{n,k}$ by $1, \dots, m_k$ so that the first $r_k$ parts lie in the part 1 of $\mathcal{P}_{n,k-1}$, the next $r_k$ in the part 2, and so on.

*Step 2: intervals.* Fix $n$, and apply part 3 of @lem:glim-rearrange to $\mathcal{P}_{n,n}$ with this numbering. Each part of $\mathcal{P}_{n,k}$ with $k \le n$ is a union of consecutive parts of $\mathcal{P}_{n,n}$. So one rearrangement of $[0, 1]$ turns the parts of all $\mathcal{P}_{n,k}$ with $k \le n$ into intervals in the order of their numbers, up to null sets. It changes neither the class of $W_n$ nor @eq:glim-nested. So we may suppose from now on that $\mathcal{P}_{n,k}$ consists of intervals in this order for all $k \le n$. We take them half-open, $[a, b)$, and leave out the point 1.

*Step 3: a subsequence.* For $k \le n$ the step function $W_{n,k} = (W_n)_{\mathcal{P}_{n,k}}$ is given by $m_k - 1$ endpoints of intervals and $m_k^2$ values, all in $[0, 1]$. For $k = 1$ there is a subsequence along which these numbers converge. From it we take a subsequence for $k = 2$, and so on. The diagonal sequence converges for every $k$. To save an index, we call it $W_1, W_2, \dots$ again. The limits of the numbers for $k$ define a partition $\mathcal{Q}_k$ of $[0, 1)$ into $m_k$ intervals, some of them perhaps empty, and a step function $U_k$. Since $\mathcal{P}_{n,k}$ refines $\mathcal{P}_{n,k-1}$ with the same numbering for all $n$, also $\mathcal{Q}_k$ refines $\mathcal{Q}_{k-1}$. If $(x, y)$ is not on the boundary of a block of $\mathcal{Q}_k$, then $W_{n,k}(x, y) \to U_k(x, y)$ for $n \to \infty$. By @cor:mct-bounded
$$ \lVert W_{n,k} - U_k \rVert_1 \to 0 \qquad (n \to \infty) \quad \text{for each } k . $$ {#eq:glim-step-limit}

*Step 4: a martingale.* Let $R$ be a block of $\mathcal{Q}_k$ with positive area, and let $R_n$ be the block of $\mathcal{P}_{n,k}$ with the same numbers. For $n > k$ the functions $W_{n,k}$ and $W_{n,k+1}$ are averages of $W_n$ over blocks, and $R_n$ is a union of blocks of both. So $\int_{R_n} W_{n,k+1} = \int_{R_n} W_n = \int_{R_n} W_{n,k}$. The area of $R_n \mathbin{\triangle} R$ tends to 0, and with @eq:glim-step-limit we get $\int_R U_{k+1} = \int_R U_k$. On $R$ the function $U_k$ is constant. By @prop:cexp-partition the sequence $U_0, U_1, U_2, \dots$ is a martingale on the square with the Lebesgue measure, for the finite σ-algebras that the blocks of positive area of $\mathcal{Q}_0, \mathcal{Q}_1, \dots$ generate. (We ignore the finitely many null blocks of each step.) Its values lie in $[0, 1]$. By @prop:mconv-lp with $p = 2$ there is a function $U$ with $U_k \to U$ almost everywhere and in $L^2$, and so in $L^1$. The functions $U_k$ are symmetric with values in $[0, 1]$, so after a change on a null set $U$ is a graphon.

*Step 5: the distance.* For $k \le n$
$$ \delta_\square(W_n, U) \le \lVert W_n - W_{n,k} \rVert_\square + \lVert W_{n,k} - U_k \rVert_1 + \lVert U_k - U \rVert_1 . $$
The first term is at most $\frac{1}{k}$. For $n \to \infty$ the second term tends to 0. So $\limsup_n \delta_\square(W_n, U) \le \frac{1}{k} + \lVert U_k - U \rVert_1$ for every $k$, and the right side tends to 0 for $k \to \infty$.
:::

The proof is a machine with two parts. The weak lemma gives finitely many numbers for each $k$, and the martingale puts the limits for the different $k$ together. The bound on the number of parts was not used in detail. It only had to be the same for all $n$.

The same statement is false for the $L^1$ norm, even after rearrangements (@exr:glim-not-l1-compact). It is also false if the rearrangements are left out: see the second question below.

::: check chk:glim-compactness
1. Let $W(x, y) = xy$, and let $\mathcal{P}$ consist of the two halves of $[0, 1]$. Find $W_{\mathcal{P}}$, and check that $W$ and $W_{\mathcal{P}}$ have the same edge density.
2. Let $W_n(x, y) = 1$ if the $n$-th binary digits of $x$ and $y$ are equal, and 0 otherwise. Find $\delta_\square(W_n, W_1)$, and show that $\lVert W_n - W_m \rVert_\square \ge \frac{1}{16}$ for $n \ne m$.
3. Where does the proof use that the graphons have values in a bounded interval?
:::
