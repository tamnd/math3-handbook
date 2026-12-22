---
title: Where does a property appear
---

Chapter 4 found the thresholds of several graph properties: a triangle appears near $p = 1/n$, connectivity near $p = \ln n / n$. Each proof used the structure of its property. This chapter asks a general question. Given an increasing property, how far can its threshold be from the simplest bound that the means of counts give? The answer, found in 2022, is a logarithmic factor at most, for every increasing property at once.

## Up-sets of a finite set

Let $X$ be a finite set with $N \ge 1$ points, and let $0 \le p \le 1$. Let $X_p$ be the random subset of $X$ that holds each point with probability $p$, independently. Its law is the product measure $\mu_p$ of Chapter 8 (@eq:corr-product), with all $p_i = p$: a set $S \subseteq X$ has $\mu_p(S) = p^{|S|} (1 - p)^{N - |S|}$. For a family $\mathcal{F}$ of subsets of $X$ we write $\mu_p(\mathcal{F}) = \mathbb{P}(X_p \in \mathcal{F})$.

In this chapter the family is an up-set (@def:corr-up-set): a set that contains a member of $\mathcal{F}$ is a member. The up-set is *nontrivial* when it is not empty and does not hold the empty set. Since an up-set that holds $\emptyset$ holds every set, a nontrivial up-set is neither empty nor all of $\mathcal{P}(X)$. Its *minimal elements* are the members that contain no other member. Each member contains a minimal element, so the up-set is the family of the sets that contain a minimal element. We write $\mathcal{H}$ for the family of the minimal elements, and
$$ \ell(\mathcal{F}) = \max \{ |S| : S \in \mathcal{H} \} $$ {#eq:kkc-ell}
for the largest size of a minimal element. A nontrivial up-set has $\ell(\mathcal{F}) \ge 1$.

A graph property is an up-set of this kind. Take for $X$ the set of the $\binom{n}{2}$ pairs of $[n]$, so that $X_p$ is the edge set of $G(n, p)$ (@def:gnp-model). For even $n$ the graphs with a perfect matching form an up-set. Its minimal elements are the $(n - 1)(n - 3) \cdots 1$ perfect matchings of $K_n$, each with $n/2$ edges, so $\ell = n/2$. For the Hamilton cycles, the minimal elements are the $(n-1)!/2$ cycles and $\ell = n$. The question of the opening lives on the set $X$ of the $\binom{n}{3}$ triples of $[n]$, with $\ell = n/3$.

## The critical probability

The probability $\mu_p(\mathcal{F})$ is a polynomial in $p$. If $a_k$ is the number of members of size $k$, then
$$ \mu_p(\mathcal{F}) = \sum_{k=0}^{N} a_k \, p^k (1 - p)^{N - k} . $$ {#eq:kkc-mu-poly}
For a nontrivial up-set it is $0$ at $p = 0$ and $1$ at $p = 1$. It is also strictly increasing. The proof is the coupling of @prop:gnp-monotone-coupling. Give each point $x$ a uniform number $U_x$ in $[0, 1]$, independently, and let $X_p = \{ x : U_x \le p \}$. For $p < p'$ we have $X_p \subseteq X_{p'}$, so $X_p \in \mathcal{F}$ implies $X_{p'} \in \mathcal{F}$. Moreover, fix a minimal element $S$. With positive probability every $U_x$ exceeds $p$ and the $U_x$ with $x \in S$ are at most $p'$. Then $X_p = \emptyset$ is not in $\mathcal{F}$ but $X_{p'} \supseteq S$ is, and so $\mu_p(\mathcal{F}) < \mu_{p'}(\mathcal{F})$. A continuous, strictly increasing function from $0$ to $1$ takes the value $1/2$ once.

::: definition def:kkc-critical (Critical probability)
Let $\mathcal{F}$ be a nontrivial up-set of subsets of a finite set $X$. The **critical probability** $p_c(\mathcal{F})$ is the unique $p \in (0, 1)$ with $\mu_p(\mathcal{F}) = 1/2$.
:::

::: lean def:kkc-critical
:::

The value $1/2$ is a convention. The theorem of Bollobás and Thomason (@thm:gnp-bollobas-thomason) holds for any up-set, with the same proof: $\mu_p(\mathcal{F}) \le (\ln 2)/k$ for $p \le p_c/\omega$, and $\mu_p(\mathcal{F}) \ge 1 - 2^{-k}$ for $\omega p_c \le p \le 1$, where $k = \lfloor \omega \rfloor$. So for a sequence of nontrivial up-sets, such as an increasing graph property for each $n$, the critical probability is a threshold function in the sense of @def:gnp-threshold. To find where a property appears up to a constant factor is to estimate $p_c$ up to a constant factor.

::: example ex:kkc-three-families (Three small up-sets)
Let $\mathcal{F}_1$ be the family of the subsets of $\{1, 2, 3, 4\}$ that contain $\{1, 2\}$, and $\mathcal{F}_2$ the family of the subsets that meet $\{1, 2, 3\}$. Let $\mathcal{F}_3$ be the family of the sets of edges of $K_4$ that hold a perfect matching. The three perfect matchings of $K_4$ are disjoint as sets of edges, so the events "the matching is present" are independent. Then
$$ \mu_p(\mathcal{F}_1) = p^2 , \qquad \mu_p(\mathcal{F}_2) = 1 - (1 - p)^3 , \qquad \mu_p(\mathcal{F}_3) = 1 - (1 - p^2)^3 . $$
Solving $\mu_p = 1/2$ gives $p_c(\mathcal{F}_1) = 1/\sqrt{2} \approx 0.7071$, $p_c(\mathcal{F}_2) = 1 - 2^{-1/3} \approx 0.2063$ and $p_c(\mathcal{F}_3) = \sqrt{1 - 2^{-1/3}} \approx 0.4542$. Here $\ell(\mathcal{F}_1) = 2$, $\ell(\mathcal{F}_2) = 1$ and $\ell(\mathcal{F}_3) = 2$. @fig:kkc-mu-p shows the three curves.
:::

::: figure fig:kkc-mu-p {fig=d4-kkc-mu-p width=1}
The probability $\mu_p(\mathcal{F})$ against $p$ for the three up-sets of @ex:kkc-three-families. Each dot marks the critical probability, where the curve crosses $1/2$: $0.2063$ for $\mathcal{F}_2$, $0.4542$ for $\mathcal{F}_3$ and $0.7071$ for $\mathcal{F}_1$.
:::

## Computing $\mu_p$ and $p_c$

For a small ground set a program can find the polynomial @eq:kkc-mu-poly exactly. It stores the up-set as an array of $2^N$ bits, indexed by the subsets of $X = \{0, \dots, N - 1\}$ written as numbers in binary.

::: algorithm alg:kkc-mu-p (The polynomial $\mu_p(\mathcal{F})$ from the minimal elements)
1. mark the minimal elements in an array `up` of $2^N$ bits
2. for each point $i = 0, \dots, N - 1$, and each set $S$ that holds $i$: if $S \setminus \{i\}$ is marked, mark $S$
3. count the marked sets of each size $k$; this gives $a_0, \dots, a_N$
4. return the sum $\sum_k a_k \, p^k (1 - p)^{N - k}$
:::

After the pass over the point $i$, a set $S$ is marked when it contains a minimal element $U$ and $S \setminus U$ lies inside $\{0, \dots, i\}$. So after the last pass the marked sets are the members of $\mathcal{F}$. The passes take $N \, 2^N$ steps.

```go file=examples/D4/thresholds/thresholds.go region=up-set
up := make([]bool, 1<<n)
for _, s := range sets {
    up[s] = true
}
for i := 0; i < n; i++ { // now up[s] holds when a member u lies inside s and s - u lies inside {0, ..., i}
    for s := 0; s < 1<<n; s++ {
        if s&(1<<i) != 0 && up[s^(1<<i)] {
            up[s] = true
        }
    }
}
```

The critical probability is then the root of $\mu_p(\mathcal{F}) = 1/2$. Since $\mu_p(\mathcal{F})$ increases, bisection finds it.

::: algorithm alg:kkc-critical (Bisection for $p_c$)
1. set $lo = 0$ and $hi = 1$, so that $\mu_{lo} \le 1/2 < \mu_{hi}$
2. repeat $60$ times: let $mid = (lo + hi)/2$; if $\mu_{mid}(\mathcal{F}) \le 1/2$, set $lo = mid$, else set $hi = mid$
3. return $lo$
:::

Each step keeps $p_c$ in $[lo, hi]$ and halves the interval. After $60$ steps the error is at most $2^{-60}$, below the rounding error of the sum.

```go file=examples/D4/thresholds/thresholds.go region=bisect
lo, hi := 0.0, 1.0 // f(lo) <= 1/2 < f(hi)
for range 60 {
    mid := (lo + hi) / 2
    if f(mid) <= 0.5 {
        lo = mid
    } else {
        hi = mid
    }
}
return lo
```

The tests check the closed forms of @ex:kkc-three-families and compare the array with a direct test of each set. On $50$ random families, they check that $\mu_p(\mathcal{F})$ increases on a grid of step $0.01$.

::: check chk:kkc-opening
1. Let $\mathcal{F}$ be the family of the subsets of $\{1, 2, 3, 4\}$ with at least $3$ points. Find its minimal elements, $\ell(\mathcal{F})$ and $\mu_p(\mathcal{F})$.
2. Why must the definition of $p_c$ exclude the up-sets $\emptyset$ and $\mathcal{P}(X)$?
3. Let $\mathcal{F}$ be the family of the sets that contain all of $X$. Find $p_c(\mathcal{F})$ and $\ell(\mathcal{F})$.
:::
