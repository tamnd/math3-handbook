---
title: Ultrafilters at work
---

An ultrafilter on $\omega$ decides, for each property of the natural numbers, whether "almost all" $n$ have it. This section uses that decision twice: to give each bounded sequence a limit, and to find an infinite set on which a colouring of pairs is constant.

## Limits along an ultrafilter

Let $U$ be an ultrafilter on $\omega$, and let $(x_n)$ be a sequence of real numbers. A real number $L$ is a *limit of* $(x_n)$ *along* $U$ if the set $\{n : |x_n - L| < \varepsilon\}$ is in $U$ for each $\varepsilon > 0$. We then write $L = \lim_U x_n$. If $U$ were the Fréchet filter, this would be the usual limit. An ultrafilter is larger, and so more sequences have a limit along it.

::: example ex:club-ultralimit (Each bounded sequence has a limit along $U$)
Let $(x_n)$ be bounded, with each $x_n$ in an interval $[a_0, b_0]$. Then $(x_n)$ has exactly one limit along $U$.

*Existence.* We halve the interval again and again. Suppose that the set $I_k = \{n : x_n \in [a_k, b_k]\}$ is in $U$; this holds for $k = 0$, since $I_0 = \omega$. Let $m$ be the midpoint of $[a_k, b_k]$. Then $I_k$ is the union of the sets of the $n$ with $x_n \in [a_k, m]$ and with $x_n \in [m, b_k]$. By part 3 of @prop:club-ultrafilter-char, one of them is in $U$, and we take that half as $[a_{k+1}, b_{k+1}]$. The nested intervals shrink to one point $L$. For $\varepsilon > 0$, take $k$ with $b_k - a_k < \varepsilon$. Each $n \in I_k$ has $|x_n - L| < \varepsilon$, so the set of these $n$ is in $U$.

*Uniqueness.* If $L \ne L'$ are both limits, let $\varepsilon = |L - L'| / 2$. The sets $\{n : |x_n - L| < \varepsilon\}$ and $\{n : |x_n - L'| < \varepsilon\}$ are disjoint and both in $U$. Their intersection $\emptyset$ is in $U$, which is impossible.
:::

The limit along $U$ has the properties of the usual limit. The limit of a sum is the sum of the limits, and the limit of a product is the product of the limits: in each case, intersect the two sets in $U$. If $U = \langle \{k\} \rangle$ is principal, then $\lim_U x_n = x_k$, which is not interesting. If $U$ is nonprincipal and $x_n \to L$ in the usual sense, then $\lim_U x_n = L$, since $U$ contains each cofinite set. For a sequence with no usual limit, the ultrafilter chooses. If $x_n = (-1)^n$, then $\lim_U x_n = 1$ if $U$ contains the even numbers, and $-1$ if it does not. @fig:club-ultralimit shows a second example.

::: figure fig:club-ultralimit {fig=f3-club-ultralimit width=0.85}
The sequence $x_n = (-1)^n (1 + 1/(n + 1))$, with $U$ a nonprincipal ultrafilter that contains the even numbers. The band is $|x - 1| < \varepsilon$ with $\varepsilon = 0.15$. The terms in the band, in colour, have indices in $U$, so $\lim_U x_n = 1$.
:::

## Ramsey's theorem for pairs

For a set $X$, let $[X]^2$ be the set of the subsets of $X$ with two elements. A *colouring* of the pairs of $\omega$ is a function $c : [\omega]^2 \to \{0, 1\}$. We write $c(n, m)$ for $c(\{n, m\})$. A set $H \subseteq \omega$ is *homogeneous* for $c$ if $c$ is constant on $[H]^2$.

::: theorem thm:club-ramsey (Ramsey's theorem for pairs)
For each colouring $c : [\omega]^2 \to \{0, 1\}$ there is an infinite set $H \subseteq \omega$ that is homogeneous for $c$.
:::

::: proof
Let $U$ be a nonprincipal ultrafilter on $\omega$, from @thm:club-ultrafilter-exists. For $n \in \omega$ and $i \in \{0, 1\}$, let $R^i_n = \{m > n : c(n, m) = i\}$. The two sets $R^0_n$ and $R^1_n$ are disjoint, and their union $\{m : m > n\}$ is cofinite, so it is in $U$. By @prop:club-ultrafilter-char, exactly one of them is in $U$. Let $f(n)$ be the colour $i$ with $R^i_n \in U$.

The sets $\{n : f(n) = 0\}$ and $\{n : f(n) = 1\}$ cover $\omega$, so one of them is in $U$. Call it $A$, and call its colour $i$. We choose $h_0 < h_1 < \dots$ in $A$ by recursion. Let $h_0$ be the least element of $A$. Given $h_0, \dots, h_k$, the set
$$
A \cap R^i_{h_0} \cap R^i_{h_1} \cap \dots \cap R^i_{h_k}
$$ {#eq:club-ramsey-step}
is an intersection of finitely many members of $U$, so it is in $U$. A nonprincipal ultrafilter contains no finite set, so this set is infinite. Let $h_{k+1}$ be its least element. Then $h_{k+1} > h_k$, $h_{k+1} \in A$, and $c(h_j, h_{k+1}) = i$ for each $j \le k$. So $H = \{h_k : k \in \omega\}$ is infinite, and $c(h_j, h_k) = i$ whenever $j < k$.
:::

::: lean thm:club-ramsey
:::

The proof makes no choices after it fixes $U$: each $h_{k+1}$ is a least element. @fig:club-ramsey shows a colouring and a homogeneous set. Ramsey's theorem itself does not need the axiom of choice. In @exr:club-ramsey you replace $U$ by a sequence of infinite sets. D2 studies the finite form of the theorem, with the Ramsey numbers.

::: figure fig:club-ramsey {fig=f3-club-ramsey width=0.75}
The colouring of the pairs $\{n, m\}$ with $n < m \le 11$ that gives colour $1$ when $n + m$ is prime. A filled square at column $n$ and row $m$ marks colour $1$, and an empty square marks colour $0$. The set $H = \{2, 4, 6, 8, 10\}$ is homogeneous of colour $0$: its pairs, ringed, have even sums larger than $2$.
:::

A consequence: each sequence $(x_n)$ of distinct real numbers has a monotone subsequence. Colour the pair $n < m$ with $0$ if $x_n < x_m$ and with $1$ if $x_n > x_m$. An infinite homogeneous set $H$ gives a subsequence that increases or decreases.

## Ultraproducts {#sec:club-ultraproducts link=F2}

F2, Chapter 8 builds new structures from old ones with ultrafilters (@def:lsk-ultraproduct). We give the construction for sets. Let $(M_i)_{i \in I}$ be a family of nonempty sets, and let $U$ be an ultrafilter on $I$. For two functions $f, g$ in the product $\prod_{i \in I} M_i$, let $f \sim_U g$ if $\{i : f(i) = g(i)\} \in U$. This is an equivalence relation. It is reflexive since $I \in U$, and it is transitive since $\{i : f(i) = h(i)\}$ contains the intersection of two sets in $U$. The *ultraproduct* $\prod_{i \in I} M_i / U$ is the set of the equivalence classes $[f]$. If all the $M_i$ are the same set $M$, it is an *ultrapower* of $M$.

A relation on the factors gives a relation on the ultraproduct in the same way. Take $M_i = \mathbb{R}$ for each $i \in \omega$, and $U$ nonprincipal. Let $[f] < [g]$ if $\{n : f(n) < g(n)\} \in U$. This order is total. For two classes $[f]$ and $[g]$, the three sets where $f < g$, $f = g$ and $f > g$ cover $\omega$, and exactly one of them is in $U$. Here the ultrafilter does the work: with the Fréchet filter, the order would not be total. Each real number $r$ gives the class $[r]$ of the constant sequence. The class $\varepsilon = [n \mapsto 1/(n + 1)]$ is positive and smaller than each $[r]$ with $r > 0$, since the set of the $n$ with $0 < 1/(n + 1) < r$ is cofinite. So the ultrapower has infinitely small positive elements. Łoś's theorem (@thm:lsk-los) says that a first-order sentence holds in an ultraproduct exactly when the set of the $i$ where it holds in $M_i$ is in $U$. So the ultrapower of $\mathbb{R}$ is an ordered field, as $\mathbb{R}$ is.

::: check chk:club-ultrafilter-uses
1. Let $U$ be a nonprincipal ultrafilter on $\omega$ that contains the even numbers. Find $\lim_U x_n$ for $x_n = 1/(n + 1)$ and for $x_n = (-1)^n + 1/(n + 1)$. Can you find $\lim_U (-1)^{n(n+1)/2}$ from these facts?
2. Colour the pair $\{n, m\}$ with the parity of $n + m$. Find an infinite homogeneous set of colour $0$. Is there one of colour $1$?
3. In the ultrapower of $\mathbb{R}$ above, compare the class $[n \mapsto n]$ with the class $[r]$ of each real number $r$.
:::
