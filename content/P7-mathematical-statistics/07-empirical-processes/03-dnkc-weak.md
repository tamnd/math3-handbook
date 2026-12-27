---
title: Convergence in a space of functions
---

To give the largest value of $G_n f = \sqrt n \, (P_n f - P f)$ over a class a limit law, we let the whole function $f \mapsto G_n f$ converge in law.

## A map that is not measurable

For a nonempty set $T$ let $\ell^\infty(T)$ be the space of the bounded functions $z : T \to \mathbb{R}$, with the norm $\lVert z \rVert_T = \sup_t \lvert z(t) \rvert$. If $P F < \infty$, then each path of $G_n$ lies in $\ell^\infty(\mathcal{F})$.

::: example ex:dnkc-not-measurable (One observation)
Let $\Omega = [0, 1]$ with its Borel sets and the uniform law, and let $X(\omega) = \omega$. For $n = 1$ and the half-lines the path of $G_1$ is $z_s(t) = \mathbf{1}\{s \le t\} - t$ with $s = X$. Two paths with $s \ne s'$ have the distance $1$. Let $A \subset [0, 1]$ be a set that is not Borel, and let $U$ be the union of the open balls of radius $\frac12$ around all $z_s$ with $s \in A$. Then $U$ is open in $\ell^\infty([0, 1])$, but the event $\{z_X \in U\}$ is $A$. So the map $\omega \mapsto z_{X(\omega)}$ is not measurable for the Borel sets of $\ell^\infty([0, 1])$.
:::

The way out is an *outer expectation*. For a real map $Y$ on a probability space let $E^* Y$ be the infimum of $E Z$ over the measurable $Z \ge Y$ whose mean exists. Let $P^*(A) = E^* \mathbf{1}_A$. We use four rules, for maps that are bounded or not negative: $E^* Y = E Y$ if $Y$ is measurable; $Y \le Y'$ gives $E^* Y \le E^* Y'$; $E^*(Y + Y') \le E^* Y + E^* Y'$; and $P^*(Y \ge a) \le E^* Y / a$ for $Y \ge 0$ and $a > 0$. We say that $Y_n \to 0$ *in outer probability* if $P^*(\lvert Y_n \rvert > \varepsilon) \to 0$ for every $\varepsilon > 0$.

::: definition def:dnkc-weak (Weak convergence with outer expectations) {lean="none: Mathlib has weak convergence of Borel laws only"}
Let $\mathbb{D}$ be a metric space with the distance $d$. A *random element* $X$ of $\mathbb{D}$ is a Borel measurable map whose values all lie in one separable subset. For arbitrary maps $X_n$ from probability spaces to $\mathbb{D}$ we write $X_n \Rightarrow X$, **weak convergence with outer expectations**, if
$$ E^* h(X_n) \to E h(X) \qquad \text{for every bounded continuous } h : \mathbb{D} \to \mathbb{R} . $$
:::

The limit is measurable, only the $X_n$ need not be. For random vectors this is the usual [[weak-convergence-of-measures|weak convergence]] (@def:wconv-weak).

The limits in this chapter have continuous paths. Let $\rho$ be a distance on $T$, where $\rho(s, t) = 0$ is allowed for $s \ne t$. Let $T$ be *totally bounded*: for each $\delta > 0$ finitely many balls of radius $\delta$ cover it. Let $UC_\rho(T)$ be the set of the uniformly continuous functions on $T$, which are all bounded.

This set is separable. To see it, cut $T$ into finitely many small cells: step functions with rational values come close to each member. Let $X$ have all its paths in $UC_\rho(T)$, and let each $X(t)$ be a random variable. Then the norm $\lVert X - z \rVert_T$ is a supremum over a countable dense set for each $z \in UC_\rho(T)$, so it is measurable. Since each open subset of $UC_\rho(T)$ is a union of countably many balls, $X$ is a random element.

::: lemma lem:dnkc-portmanteau (Lipschitz functions and closed sets) {lean="none: Mathlib has the portmanteau theorem for Borel laws only"}
Let $X$ be a random element of $\mathbb{D}$. These are equivalent:

1. $X_n \Rightarrow X$;
2. $E^* h(X_n) \to E h(X)$ for every bounded Lipschitz function $h$;
3. $\limsup_n P^*(X_n \in C) \le P(X \in C)$ for every closed $C \subseteq \mathbb{D}$.
:::

::: proof
Part 1 contains part 2. Let part 2 hold, and let $C \ne \emptyset$ be closed. The Lipschitz functions $h_k(z) = \max(0, 1 - k \, d(z, C))$ decrease to $\mathbf{1}_C$. So $\limsup_n P^*(X_n \in C) \le E h_k(X)$ for each $k$, and this goes to $P(X \in C)$.

Let part 3 hold, and let $h$ be continuous. After a shift and a scaling $0 \le h \le 1$. For whole $m \ge 1$ let $C_i = \{h \ge \frac im\}$, a closed set. Then
$$ \frac1m \sum_{i=1}^m \mathbf{1}_{C_i} \le h \le \frac1m + \frac1m \sum_{i=1}^m \mathbf{1}_{C_i} . $$
So $\limsup_n E^* h(X_n) \le \frac1m + E h(X)$ for each $m$. The same for $1 - h$, with $1 \le E^* h(X_n) + E^* (1 - h(X_n))$, gives $\liminf_n E^* h(X_n) \ge E h(X)$.
:::

## The criterion

For $z \in \ell^\infty(T)$ and $\delta > 0$ let $w_\delta(z) = \sup \{ \lvert z(s) - z(t) \rvert : \rho(s, t) < \delta \}$. A sequence of maps $X_n$ into $\ell^\infty(T)$ is **asymptotically equicontinuous** for $\rho$ if for every $\varepsilon > 0$
$$ \lim_{\delta \to 0} \, \limsup_{n \to \infty} \, P^* \big( w_\delta(X_n) > \varepsilon \big) = 0 . $$ {#eq:dnkc-equicontinuity}
The jumps of $X_n$ may be there for each $n$, but they must become small (@fig:dnkc-equicontinuity).

::: figure fig:dnkc-equicontinuity {fig=p7-dnkc-equicontinuity width=1.0 panels=2}
Paths of $\sqrt n \, (F_n - F)$ for uniform data. The shaded strip has the width $\delta = 0.05$ and stands where the change of the path over a distance below $\delta$ is largest. (a) For $n = 10$ this change is large. (b) For $n = 1000$ it is smaller, and the jumps are almost invisible.
:::

::: theorem thm:dnkc-criterion (Criterion for weak convergence) {lean="none: Mathlib has no weak convergence in spaces of bounded functions"}
Let $X_n$ be maps into $\ell^\infty(T)$ such that each $X_n(t)$ is a random variable. Suppose that

1. for all $t_1, \ldots, t_k \in T$ the vectors $(X_n(t_1), \ldots, X_n(t_k))$ converge in law;
2. there is a distance $\rho$ on $T$ for which $T$ is totally bounded and $(X_n)$ is asymptotically equicontinuous.

Then there is a random element $X$ with all its paths in $UC_\rho(T)$ such that $X_n \Rightarrow X$, and the vectors of $X$ have the limit laws of part 1.
:::

::: proof
*The limit.* Let $T_0 \subseteq T$ be countable and dense. The limit laws in part 1 are consistent, so by Kolmogorov's theorem (@thm:indep-kolmogorov-extension) there are variables $X(t)$, $t \in T_0$, whose vectors have these laws. Let $S \subseteq T_0$ be finite. The event that $\lvert X(s) - X(t) \rvert > \varepsilon$ for some $s, t \in S$ with $\rho(s, t) < \delta$ is given by an open set of $\mathbb{R}^S$. So by @thm:wconv-portmanteau its chance is at most $p(\delta, \varepsilon) = \limsup_n P^*(w_\delta(X_n) > \varepsilon)$. Let $S$ grow to $T_0$. We get the same bound for the supremum over all such $s, t \in T_0$. By part 2 there are $\delta_m \to 0$ with $p(\delta_m, 2^{-m}) \le 2^{-m}$. By the first lemma of Borel and Cantelli, almost surely for all large $m$ the values of $X$ at points of $T_0$ with a distance below $\delta_m$ differ by at most $2^{-m}$. So $X$ is uniformly continuous on $T_0$, and it has one extension in $UC_\rho(T)$. On the exceptional null set let $X = 0$. Each $X(t)$ is a limit of variables $X(t_k)$, so $X$ is a random element.

*The comparison.* By @lem:dnkc-portmanteau we need only $h$ with $\lvert h \rvert \le 1$ and $\lvert h(y) - h(z) \rvert \le \lVert y - z \rVert_T$. Given $\delta > 0$, choose $t_1, \ldots, t_k \in T_0$ whose balls of radius $\delta$ cover $T$, and for each $t$ an index $j(t)$ with $\rho(t, t_{j(t)}) < \delta$. Let $(\pi z)(t) = z(t_{j(t)})$. Then $\lVert z - \pi z \rVert_T \le w_\delta(z)$, and $h(\pi z)$ is a bounded continuous function of the vector $(z(t_1), \ldots, z(t_k))$. So for every $\varepsilon > 0$
$$ \begin{aligned} \lvert E^* h(X_n) - E h(X) \rvert \le {} & \lvert E h(\pi X_n) - E h(\pi X) \rvert + 2 \varepsilon \\ & + 2 P^*( w_\delta(X_n) > \varepsilon ) + 2 P( w_\delta(X) > \varepsilon ) . \end{aligned} $$
By part 1 the first term goes to $0$ for $n \to \infty$. Then let $\delta \to 0$: the third term goes to $0$ by part 2, and the last one because all paths of $X$ are uniformly continuous. Then let $\varepsilon \to 0$. So $X_n \Rightarrow X$. The map from $z$ to $(z(t_1), \ldots, z(t_k))$ is continuous for all $t_j \in T$, so the vectors of $X$ have the limit laws.
:::

The converse holds too. Let $X_n \Rightarrow X$ with paths of $X$ in $UC_\rho(T)$. The set $\{w_\delta \ge \varepsilon\}$ is closed, since $\lvert w_\delta(y) - w_\delta(z) \rvert \le 2 \lVert y - z \rVert_T$. So by @lem:dnkc-portmanteau $\limsup_n P^*(w_\delta(X_n) \ge \varepsilon) \le P(w_\delta(X) \ge \varepsilon)$, which goes to $0$ with $\delta$.

## Maps of processes

::: proposition prop:dnkc-mapping (Mapping theorem) {lean="none: Mathlib has the mapping theorem for Borel laws only"}
Let $X_n \Rightarrow X$ in $\mathbb{D}$, let all values of $X$ lie in $\mathbb{D}_0 \subseteq \mathbb{D}$, and let $g : \mathbb{D} \to \mathbb{E}$ be a map into a metric space that is continuous at each point of $\mathbb{D}_0$. Then $g(X_n) \Rightarrow g(X)$.
:::

::: proof
On $\mathbb{D}_0$ the map $g$ is continuous, so $g(X)$ is a random element. Let $C \subseteq \mathbb{E}$ be closed, and let $B$ be the closure of $g^{-1}(C)$. If $z \in B \cap \mathbb{D}_0$, there are $z_k \to z$ with $g(z_k) \in C$, so $g(z) = \lim_k g(z_k) \in C$. By @lem:dnkc-portmanteau
$$ \limsup_n P^*(g(X_n) \in C) \le \limsup_n P^*(X_n \in B) \le P(X \in B) \le P(g(X) \in C) , $$
and the lemma gives $g(X_n) \Rightarrow g(X)$.
:::

The norm is continuous, so $X_n \Rightarrow X$ in $\ell^\infty(T)$ gives $\lVert X_n \rVert_T \Rightarrow \lVert X \rVert_T$.

::: corollary cor:dnkc-slutsky (Small errors and independent pairs) {lean="none: Mathlib has no weak convergence in spaces of bounded functions"}
1. Let $X_n \Rightarrow X$ and $d(X_n, Y_n) \to 0$ in outer probability. Then $Y_n \Rightarrow X$.
2. Let $X_n \Rightarrow X$ in $\ell^\infty(T)$ and $Y_n \Rightarrow Y$ in $\ell^\infty(S)$ as in @thm:dnkc-criterion, and let the vectors of $X_n$ and $Y_n$ be independent for each $n$. Then $(X_n, Y_n) \Rightarrow (X, Y)$ with independent $X$ and $Y$.
:::

::: proof
1. For $\lvert h \rvert \le 1$ with the Lipschitz constant $1$ we have $\lvert E^* h(Y_n) - E^* h(X_n) \rvert \le \varepsilon + 2 P^*(d(X_n, Y_n) > \varepsilon)$.
2. The pair is a function on the disjoint union of $T$ and $S$. Let two points of different parts have the distance $1$, and replace both given distances by their minimum with $1$. The union is totally bounded. By independence the joint vectors converge to vectors with independent parts, and @eq:dnkc-equicontinuity holds on the union, since it holds on each part. So @thm:dnkc-criterion applies.
:::

::: pitfall pit:dnkc-pointwise (Limits at each point are not enough)
Let $U$ be uniform on $[0, 1]$ and $X_n(t) = \max(0, 1 - n \lvert t - U \rvert)$ on $T = [0, 1]$. At finitely many points the vector goes to $0$ in probability. But $\sup_t X_n(t) = 1$ for every $n$, and the limit $0$ has the largest value $0$. The peak becomes narrower and does not become lower, so @eq:dnkc-equicontinuity fails.
:::

::: check chk:dnkc-weak
1. For which maps $X_n$ is $E^* h(X_n) = E h(X_n)$ for each bounded continuous $h$?
2. Where does the proof of @thm:dnkc-criterion use that $T$ is totally bounded?
3. Does $X_n(t) = \sin(nt + U)$ on $[0, 1]$, with $U$ uniform on $[0, 2\pi]$, satisfy @eq:dnkc-equicontinuity for the usual distance?
:::
