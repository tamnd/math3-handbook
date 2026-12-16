---
title: Consequences of the criterion
---

Lebesgue's criterion turns questions about upper and lower sums into questions about sets of discontinuities. Many facts of N1 then follow in a few lines. The criterion also gives a closed set that is not small, and with it a bounded function that is the limit of integrable functions but is not integrable.

## Algebra of integrable functions

::: proposition prop:leb-compositions (Operations that keep integrability)
Let $f$ and $g$ be integrable on $[a, b]$.

1. The functions $f + g$, $f g$ and $|f|$ are integrable.
2. If $\varphi$ is continuous on a closed bounded interval that contains $f([a, b])$, then $\varphi \circ f$ is integrable.
3. If $|g(x)| \ge c$ for all $x$ and some $c > 0$, then $1/g$ is integrable.
:::

::: proof
Let $D_f$ and $D_g$ be the sets of discontinuities of $f$ and $g$. They have measure zero by @thm:leb-criterion, and so has $D_f \cup D_g$ by @prop:leb-countable-union. Each function in the list is bounded, and it is continuous at each point outside $D_f \cup D_g$. For example, $\varphi \circ f$ is bounded because $\varphi$ is continuous on a compact interval, and it is continuous wherever $f$ is. So the set of discontinuities of each function is a subset of a set of measure zero. A subset of a set of measure zero has measure zero, and @thm:leb-criterion gives the result.
:::

N1 proved the cases of $f + g$ and $|f|$ with sums, and the case of $f g$ with a separate estimate (@exr:ri-product). With the criterion, all the cases have the same proof. A composition $f \circ g$ of two integrable functions need not be integrable, even when $f$ has only one discontinuity (@exr:leb-composition-fails). The continuity of $\varphi$ in part 2 cannot be weakened to integrability.

## Monotone functions and Thomae's function

A monotone function has at most countably many discontinuities (@prop:monotone-discontinuities-countable). A countable set has measure zero. So @thm:leb-criterion gives @thm:monotone-integrable again.

Thomae's function $T$ has $T(p/q) = 1/q$ for a fraction $p/q$ in lowest terms with $q \ge 1$, and $T(x) = 0$ for irrational $x$. It is continuous at each irrational point and discontinuous at each rational point (@prop:cont-thomae). The rationals have measure zero, so $T$ is integrable on $[0, 1]$. Each piece of a partition contains an irrational point, so $L(T, P) = 0$ for each $P$, and the integral is $0$.

@fig:leb-thomae shows the upper sum for ten equal pieces. The upper sums $U(T, P_n)$ for $n$ equal pieces are $0.4567$, $0.1308$, $0.0374$ and $0.0111$ for $n = 10$, $100$, $1000$ and $10\,000$. They tend to $0$, but slowly. When $n$ grows by a factor of $10$, the upper sum falls by a factor of about $3.4$, close to $\sqrt{10} \approx 3.16$.

::: figure fig:leb-thomae {fig=n3-leb-thomae width=0.85}
Thomae's function on $[0, 1]$, drawn at the fractions with denominator at most $20$, and the upper sum for ten equal pieces. On each piece the supremum is $1/q$ for the smallest denominator $q$ of a fraction in the piece. The upper sum is $0.4567$, and the lower sum is $0$.
:::

## A fat Cantor set

The Cantor set has measure zero (@ex:leb-cantor-null), because the removed intervals have the total length $1$. If we remove less, the set that remains is still closed and contains no interval, but it is not small.

Let $S_0 = [0, 1]$. If $S_{k-1}$ is a union of $2^{k-1}$ disjoint closed intervals of equal length, remove from each of them the open middle interval of length $4^{-k}$. The result $S_k$ is a union of $2^k$ disjoint closed intervals of equal length. The total length removed at stage $k$ is $2^{k-1} 4^{-k} = 2^{-k-1}$, so
$$ |S_k| = 1 - \sum_{j=1}^{k} 2^{-j-1} = \frac12 + 2^{-k-1} , $$ {#eq:leb-fat-length}
where $|S_k|$ is the total length of the intervals of $S_k$. Each interval of $S_k$ then has the length $(\frac12 + 2^{-k-1}) 2^{-k}$, which is more than $4^{-k-1}$, so the next stage is possible. The set $S = \bigcap_k S_k$ is a **fat Cantor set**.

::: proposition prop:leb-fat-cantor (The fat Cantor set)
The fat Cantor set $S$ is closed, it contains no interval of positive length, and it does not have measure zero. Its indicator function $\mathbf 1_S$ is discontinuous at each point of $S$ and continuous at each point of $[0, 1] \setminus S$. So $\mathbf 1_S$ is not Riemann integrable.
:::

::: proof
Each $S_k$ is closed, so $S$ is closed. Each interval of $S_k$ has a length of at most $2^{-k}$, and an interval inside $S$ lies inside one interval of $S_k$ for each $k$. So it has length $0$.

Suppose that open intervals $I_1, I_2, \dots$ cover $S$ with total length less than $\frac12$. The removed open intervals have the total length $\frac12$, and together with the $I_j$ they form a countable family of open intervals that covers $[0, 1]$. Its total length is less than $1$, which contradicts @thm:leb-interval-not-null. So $S$ does not have measure zero.

Let $x \in S$. Each interval around $x$ is not inside $S$, so it contains points where $\mathbf 1_S = 0$, and $\omega_{\mathbf 1_S}(x) = 1$. The complement of $S$ in $[0, 1]$ is open in $[0, 1]$, and $\mathbf 1_S = 0$ on it, so $\mathbf 1_S$ is continuous there. The set of discontinuities is $S$, and @thm:leb-criterion shows that $\mathbf 1_S$ is not integrable.
:::

@fig:leb-fat-cantor shows the first stages and the bad cells of $\mathbf 1_S$. The functions $\mathbf 1_{S_k}$ are step functions, so they are integrable, with integrals $\frac12 + 2^{-k-1}$. They decrease to $\mathbf 1_S$ at each point. The limit is not integrable, so a pointwise limit of a decreasing sequence of integrable functions, all bounded by $1$, can fail to be integrable. In the language of @alg:leb-bad-intervals, the program `oscillation` gives $\beta_n = 0.5605$ for $n = 1024$ and $\beta_n = 0.5078$ for $n = 65\,536$ with $\varepsilon = \frac12$. The bad length tends to $|S| = \frac12$ and not to $0$.

::: figure fig:leb-fat-cantor {fig=n3-leb-fat-cantor width=0.85}
(a) The stages $S_0, \dots, S_4$ of the fat Cantor set. At stage $k$ the middle interval of length $4^{-k}$ is removed from each of the $2^{k-1}$ intervals, and the total length tends to $\frac12$. (b) The total length $\beta_n$ of the bad cells of $\mathbf 1_S$ for $n = 2^4, \dots, 2^{16}$ cells, with $\varepsilon = \frac12$. It tends to $\frac12$, so $\mathbf 1_S$ is not integrable.
:::

The upper integral of $\mathbf 1_S$ is $\frac12$, since $\mathbf 1_{S_k} \ge \mathbf 1_S$ and since $U(\mathbf 1_S, P) \ge \frac12$ for each partition $P$. For the second inequality, the pieces of $P$ that meet $S$ cover $S$, and the argument of the proof above applies to them. The lower integral is $0$, since each piece of a partition meets a removed interval. A theory of the integral that should give $\mathbf 1_S$ the integral $\frac12$, the limit of the integrals of $\mathbf 1_{S_k}$, needs more than Riemann sums.

::: remark rem:leb-volterra (Volterra's function)
A fat Cantor set also gives a derivative that is not integrable. Volterra built a function $V$ on $[0, 1]$ that is differentiable at each point, with a bounded derivative $V'$, such that $V'$ is discontinuous at each point of a fat Cantor set. By @thm:leb-criterion, $V'$ is not Riemann integrable. So the fundamental theorem of calculus in the form $\int_a^b V' = V(b) - V(a)$ cannot even be stated for $V$ with the Riemann integral. @exr:leb-volterra outlines the construction.
:::

::: check chk:leb-consequences
1. Is the function $\sqrt{T}$, where $T$ is Thomae's function, integrable on $[0, 1]$? What is its integral?
2. Why is a subset of a set of measure zero a set of measure zero?
3. Is the indicator function of the complement of the fat Cantor set integrable on $[0, 1]$?
:::
