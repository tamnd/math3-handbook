---
title: The theorem of Park and Pham
---

This section proves the conjecture of Kahn and Kalai, with explicit constants. The proof follows Park and Pham [@parkpham2024], with independent rounds and halving in place of their sets of fixed size. It builds a random set $W$ in a few rounds and shows that $W$ lies in $\mathcal{F}$ with probability at least $1/2$. If it does not, the proof builds from $W$ a cover of $\mathcal{F}$, and a counting lemma shows that this cover is cheap on average. Since $\mathcal{F}$ has no cheap cover above $q(\mathcal{F})$, the failure must be rare.

::: theorem thm:kkc-park-pham (Park-Pham theorem) {lean="none: the Park-Pham theorem is a long proof"}
Let $\mathcal{F}$ be a nontrivial up-set of subsets of a finite set, with $q = q(\mathcal{F})$ and $\ell = \ell(\mathcal{F})$. Then
$$ p_c(\mathcal{F}) \le 16 \, q \, \big( \lfloor \log_2 \ell \rfloor + 1 \big) . $$ {#eq:kkc-park-pham}
If $\ell \ge 2$, then $p_c(\mathcal{F}) \le 32 \, q \log_2 \ell < 46.2 \, q \ln \ell$.
:::

We call this result the **Park-Pham theorem**. The second form follows from the first: for $\ell \ge 2$ we have $\lfloor \log_2 \ell \rfloor \ge 1$, so $\lfloor \log_2 \ell \rfloor + 1 \le 2 \log_2 \ell$, and $32 / \ln 2 < 46.2$. The constant $K = 46.2$ is not the best one. The point is that a constant exists and does not depend on $\mathcal{F}$. With @thm:kkc-q-le-pc, the theorem pins $p_c$ between $q$ and $q \log \ell$, up to constant factors.

## Fragments

Throughout the proof, fix an order of the subsets of $X$, so that "the first member" of a family has a meaning.

Let $\mathcal{H}'$ be a family of subsets of $X$, let $S \in \mathcal{H}'$, and let $W \subseteq X$. Among the members $S''$ of $\mathcal{H}'$ with $S'' \subseteq W \cup S$, take the first one with the least $|S'' \setminus W|$. The *minimal fragment* of $S$ is
$$ T(S, W) = S'' \setminus W . $$ {#eq:kkc-fragment}
Such an $S''$ exists, since $S$ itself lies inside $W \cup S$. So $|T(S, W)| \le |S \setminus W|$. @fig:kkc-fragment shows an example. The fragment has three properties that follow at once from its definition:

1. $T(S, W) \subseteq S$, since $S'' \subseteq W \cup S$;
2. $T(S, W) \cap W = \emptyset$;
3. $T(S, W) \cup W$ contains the member $S''$ of $\mathcal{H}'$.

::: figure fig:kkc-fragment {fig=d4-kkc-fragment width=1}
A minimal fragment. The family has four members. Among them, $S$ and $S''$ lie inside $W \cup S$, and so does a third member with $3$ points outside $W$, which is not drawn. The member $S$ has $4$ points outside $W$ and $S''$ has $2$, so $S''$ wins, and the fragment $T(S, W) = S'' \setminus W$ is the pair of larger dots. It lies inside $S$ and misses $W$.
:::

The fragment is the part of $S$ that is still needed after $W$ is given, in the cheapest way that the family allows. If $W$ is a random set with many points, most fragments are small. The next lemma makes this precise.

::: lemma lem:kkc-fragment (Large fragments are rare) {lean="none: rests on the fragment construction of the Park-Pham proof"}
Let $\mathcal{H}'$ be a family of subsets of $X$, each with at most $m$ points. Let $0 < \rho \le 1$, and let $W = X_\rho$. For an integer $t \ge 0$, let $M_t$ be the number of distinct sets $T(S, W)$ of size $t$, over $S \in \mathcal{H}'$. Then
$$ \mathbb{E}[M_t] \le \binom{m}{t} \Big( \frac{1 - \rho}{\rho} \Big)^t . $$
:::

::: proof
Let $A$ be the set of the pairs $(W, T)$ such that $T = T(S, W)$ for some $S \in \mathcal{H}'$ and $|T| = t$. Then
$$ \mathbb{E}[M_t] = \sum_{(W, T) \in A} \mathbb{P}(X_\rho = W) . $$
Map each pair $(W, T) \in A$ to the pair $(Z, T)$ with $Z = W \cup T$.

We claim that every member $U$ of $\mathcal{H}'$ with $U \subseteq Z$ satisfies $U \setminus W = T$. Let $T = T(S, W)$, with the member $S''$ of the definition. Since $T \subseteq S$, we get $U \subseteq W \cup T \subseteq W \cup S$, so $U$ is one of the members that the definition compares. Hence $|U \setminus W| \ge |S'' \setminus W| = |T|$. But $U \subseteq W \cup T$ also gives $U \setminus W \subseteq T$. The two sets have the same size, so $U \setminus W = T$.

By property 3, some member of $\mathcal{H}'$ lies inside $Z$. Let $S^*(Z)$ be the first such member. By the claim, $T = S^*(Z) \setminus W$, so $T \subseteq S^*(Z)$. Since $T \cap W = \emptyset$, we get back $W = Z \setminus T$, and so the map is injective. Its image lies in the set of the pairs $(Z, T)$ such that $S^*(Z)$ exists, $T \subseteq S^*(Z)$ and $|T| = t$. For each $Z$ there are at most $\binom{m}{t}$ such sets $T$, since $|S^*(Z)| \le m$.

Finally, $|W| = |Z| - t$, so
$$ \mathbb{P}(X_\rho = W) = \rho^{|Z| - t} (1 - \rho)^{N - |Z| + t} = \mathbb{P}(X_\rho = Z) \Big( \frac{1 - \rho}{\rho} \Big)^t . $$
Summing over the image of the map,
$$ \mathbb{E}[M_t] \le \sum_{Z \subseteq X} \binom{m}{t} \Big( \frac{1 - \rho}{\rho} \Big)^t \mathbb{P}(X_\rho = Z) = \binom{m}{t} \Big( \frac{1 - \rho}{\rho} \Big)^t . $$
:::

The lemma counts fragments, not sets of the family. The bound does not depend on $|\mathcal{H}'|$, and this is why the size of $\mathcal{F}$ does not enter the theorem.

A program finds the fragment by a pass over the family. It stores each set as a word of bits, so that $U \subseteq W \cup S$ is the test `u &^ (w | s) == 0`.

::: algorithm alg:kkc-fragment (The minimal fragment)
1. set $best$ to none
2. for each member $u$ of $\mathcal{H}'$, in the fixed order: if $u \subseteq W \cup S$ and either $best$ is none or $|u \setminus W| < |best|$, set $best = u \setminus W$
3. return $best$
:::

```go file=examples/D4/thresholds/thresholds.go region=fragment
best, found := uint32(0), false
for _, u := range h {
    if u&^(w|s) == 0 { // u lies inside W and S together
        if t := u &^ w; !found || size(t) < size(best) {
            best, found = t, true
        }
    }
}
```

The tests check the three properties on $200$ random families, each with a random set $W$. They also check @lem:kkc-fragment exactly. For $40$ random families on at most $8$ points and for $\rho \in \{0.1, 0.3, 0.5, 0.8, 1\}$, they compute $\mathbb{E}[M_t]$ as a sum over all $2^N$ sets $W$ and compare it with the bound.

## The rounds

Now fix $p > q(\mathcal{F})$, so that $\mathcal{F}$ is not $p$-small: each cover has cost more than $1/2$ at $p$. Let
$$ r = \lfloor \log_2 \ell \rfloor + 1 , \qquad \rho = 16 p . $$
We may assume $16 r p < 1$, since otherwise $p_c(\mathcal{F}) < 1 \le 16 r p$. Then $\rho < 1$. Let $W_1, \dots, W_r$ be independent random sets, each with the law of $X_\rho$, and let $W = W_1 \cup \dots \cup W_r$.

The bounds of the rounds are $\ell_0 = \ell$ and $\ell_i = \lfloor \ell_{i-1}/2 \rfloor$, so $\ell_i = \lfloor \ell / 2^i \rfloor$. Since $2^{r-1} \le \ell < 2^r$, we get $\ell_{r-1} \ge 1$ and $\ell_r = 0$. Start with $\mathcal{H}_0 = \mathcal{H}$, the minimal elements of $\mathcal{F}$. In round $i = 1, \dots, r$, for each $S \in \mathcal{H}_{i-1}$, let $T_i(S)$ be the minimal fragment $T(S, W_i)$ with respect to the family $\mathcal{H}' = \mathcal{H}_{i-1}$. Split the fragments by size:
$$ \mathcal{H}_i = \{ T_i(S) : S \in \mathcal{H}_{i-1}, \ |T_i(S)| \le \ell_i \} , \qquad \mathcal{G}_i = \{ T_i(S) : S \in \mathcal{H}_{i-1}, \ |T_i(S)| > \ell_i \} . $$
The small fragments go on to the next round, and the large fragments are kept aside. By induction each member of $\mathcal{H}_i$ has at most $\ell_i$ points. @fig:kkc-rounds shows the random sets of the rounds.

::: figure fig:kkc-rounds {fig=d4-kkc-rounds width=1}
The rounds of the proof for $\ell = 8$, so $r = 4$, on a set of $24$ points. Each round $W_i$ holds each point with probability $\rho = 0.2$, independently (seed 2026), and has the bound $\ell_i$ on the right: $4$, $2$, $1$ and $0$. The rounds hold $3$, $3$, $4$ and $1$ points, and their union $W$ in the bottom row holds $10$. The union has the law of $X_{p'}$ with $p' = 1 - 0.8^4 = 0.5904$.
:::

By property 3 and induction on $i$, each member of $\mathcal{H}_i$, together with $W_1 \cup \dots \cup W_i$, contains a member of $\mathcal{H}$. For $i = 0$ this is clear. If $T = T_i(S) \in \mathcal{H}_i$, then $T \cup W_i$ contains a member $S''$ of $\mathcal{H}_{i-1}$, and $S'' \cup W_1 \cup \dots \cup W_{i-1}$ contains a member of $\mathcal{H}$.

::: lemma lem:kkc-cover (The large fragments form a cover) {lean="none: rests on the fragment construction of the Park-Pham proof"}
If $W \notin \mathcal{F}$, then $\mathcal{G} = \mathcal{G}_1 \cup \dots \cup \mathcal{G}_r$ is a cover of $\mathcal{F}$.
:::

::: proof
Since $\ell_r = 0$, the family $\mathcal{H}_r$ is empty or equal to $\{ \emptyset \}$. If $\emptyset \in \mathcal{H}_r$, then by the remark before the lemma $W = \emptyset \cup W_1 \cup \dots \cup W_r$ contains a member of $\mathcal{H}$, so $W \in \mathcal{F}$. Hence $W \notin \mathcal{F}$ gives $\mathcal{H}_r = \emptyset$.

Let $S_0 \in \mathcal{H}$. Follow its fragments: as long as $T_i(S_{i-1})$ is small, put $S_i = T_i(S_{i-1}) \in \mathcal{H}_i$. Since $\mathcal{H}_r$ is empty, the chain stops at some round $i \le r$ with $T_i(S_{i-1}) \in \mathcal{G}_i$. By property 1, $T_i(S_{i-1}) \subseteq S_{i-1} \subseteq \dots \subseteq S_0$. So $S_0$ contains a member of $\mathcal{G}$.
:::

The tests run the rounds on $500$ random families, with random sets $W_i$ that hold each point with probability $0.3$. In each run they check that $\mathcal{H}_r$ holds no nonempty set. In each run with $W \notin \mathcal{F}$ they check that $\mathcal{H}_r$ is empty and that $\mathcal{G}$ is a cover.

## The proof of the theorem

::: proof
Proof of @thm:kkc-park-pham. Keep $p$, $r$, $\rho$ and the rounds as above. Let $C$ be the cost of $\mathcal{G}$ at $p$. Since $\mathcal{F}$ is not $p$-small, @lem:kkc-cover gives
$$ \mathbb{P}(W \notin \mathcal{F}) \le \mathbb{P}(C > 1/2) \le 2 \, \mathbb{E}[C] , $$
by Markov's inequality. We bound $\mathbb{E}[C]$.

The cost of $\mathcal{G}$ is at most the sum of the costs of $\mathcal{G}_1, \dots, \mathcal{G}_r$. Fix a round $i$ and let $m = \ell_{i-1}$. The family $\mathcal{H}_{i-1}$ depends only on $W_1, \dots, W_{i-1}$, and $W_i$ is independent of them. So we may apply @lem:kkc-fragment to $\mathcal{H}' = \mathcal{H}_{i-1}$, given $W_1, \dots, W_{i-1}$. A large fragment has size $t > \ell_i = \lfloor m/2 \rfloor$, that is $t \ge (m + 1)/2$. Since $(1 - \rho) p / \rho \le p / \rho = 1/16$,
$$ \mathbb{E}[\text{cost of } \mathcal{G}_i] \le \sum_{t \ge (m + 1)/2} \binom{m}{t} \Big( \frac{1 - \rho}{\rho} \Big)^t p^t \le \sum_{t \ge (m + 1)/2} \binom{m}{t} 16^{-t} \le 4^{-(m + 1)} \sum_{t = 0}^{m} \binom{m}{t} = \frac{2^{-m}}{4} . $$
The bounds $\ell_0 > \ell_1 > \dots > \ell_{r-1} \ge 1$ are distinct positive integers. So
$$ \mathbb{E}[C] \le \frac{1}{4} \sum_{i=1}^{r} 2^{-\ell_{i-1}} < \frac{1}{4} \sum_{m=1}^{\infty} 2^{-m} = \frac{1}{4} , $$
and $\mathbb{P}(W \notin \mathcal{F}) < 1/2$.

Each point lies outside $W$ with probability $(1 - \rho)^r$, independently, so $W$ has the law of $X_{p'}$ with $p' = 1 - (1 - \rho)^r$. By the union bound over the rounds, $p' \le r \rho = 16 r p$. Hence $\mu_{p'}(\mathcal{F}) > 1/2$, and $p_c(\mathcal{F}) < p' \le 16 r p$, since $\mu_p(\mathcal{F})$ increases. This holds for each $p > q(\mathcal{F})$. Letting $p$ decrease to $q(\mathcal{F})$ gives @eq:kkc-park-pham.
:::

The factor $\lfloor \log_2 \ell \rfloor + 1$ counts the rounds that halve $\ell$ down to $0$, and the factor $16$ makes each large fragment cheap compared with the random set of its round.

The tests compute $q$ and $p_c$, as in @sec:kkc-expectation, for $50$ random families on at most $8$ points, and check @eq:kkc-park-pham. The largest ratio $p_c / \big( q (\lfloor \log_2 \ell \rfloor + 1) \big)$ that they meet is $1.27$, far below $16$.

## The fractional form

The theorem of Frankston, Kahn, Narayanan and Park follows at once.

::: corollary cor:kkc-fknp (Fractional expectation thresholds) {lean="none: rests on thm:kkc-park-pham"}
For each nontrivial up-set $\mathcal{F}$, $p_c(\mathcal{F}) \le 16 \, q_f(\mathcal{F}) \big( \lfloor \log_2 \ell \rfloor + 1 \big)$. If the minimal elements of $\mathcal{F}$ carry a $\tau$-spread measure, then $p_c(\mathcal{F}) \le 16 \, \tau \big( \lfloor \log_2 \ell \rfloor + 1 \big)$.
:::

::: proof
By @prop:kkc-fractional, $q(\mathcal{F}) \le q_f(\mathcal{F})$, and by @prop:kkc-spread-bound, $q(\mathcal{F}) < \tau$. Put either bound into @eq:kkc-park-pham.
:::

In practice the second form is the one used. @sec:kkc-consequences finds a spread measure for three properties of random graphs and hypergraphs.

::: check chk:kkc-park-pham
1. For $\ell = 1$, how many rounds does the proof use, and what are $\ell_0$ and $\ell_1$?
2. In the proof of @lem:kkc-fragment, why is the map $(W, T) \mapsto (W \cup T, T)$ injective?
3. Where does the proof use that $p > q(\mathcal{F})$?
:::
