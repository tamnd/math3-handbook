---
title: Solutions
---

## Check yourself

::: answer chk:cbd-opening
1. $A_3(2, 2) = 3$, since $d = n$. By the third part of the lemma, $A_2(3, 2) = A_2(2, 1) = 4$.
2. $A_2(10, 4) = A_2(9, 3) = 40$ and $A_2(10, 6) = A_2(9, 5) = 6$.
3. Adding one codeword to all codewords does not change any distance, and it moves this codeword to 0.
:::

::: answer chk:cbd-singleton
1. $k \le 10 - 4 + 1 = 7$. No binary linear code reaches it, since a binary MDS code with $2 \le k \le n - 1$ has $d = 2$.
2. For example the rows $1011$ and $0112$. Any two of the columns $(1, 0)$, $(0, 1)$, $(1, 1)$, $(1, 2)$ are independent.
3. If every set of $k$ positions were an information set, $C$ would be MDS by @prop:cbd-mds-columns. But a binary linear MDS code has $k = 1$, $k = n - 1$ or $k = n$.
:::

::: answer chk:cbd-hamming
1. $V_2(9, 1) = 10$, so the bound is $\lfloor 512/10 \rfloor = 51$. The true value is 40.
2. For $t = 0$, that is, for $d = 1$ and $d = 2$.
3. $V_3(4, 1) = 1 + 4 \cdot 2 = 9$, and $9 \cdot 9 = 81 = 3^4$.
:::

::: answer chk:cbd-plotkin
1. Here $\theta n = 8/3$, so the bound is $3/(1/3) = 9$. The tetracode meets it.
2. No. The bound is $12/(12 - 10) = 6$.
3. In the last step, when we divide by $d - \theta n$. For $d \le \theta n$ the inequality $M (d - \theta n) \le d$ is true for every $M$.
:::

::: answer chk:cbd-gv
1. $V_2(7, 2) = 1 + 7 + 21 = 29$ and $128/29 \approx 4.4$, so the bound is 5. The true value is 16.
2. The condition is $V_2(n - 1, 1) = n < 2^{n - k}$. With $r = n - k$ the largest length is $2^r - 1$, the length of the Hamming code. So for $d = 3$ the theorem gives the Hamming codes.
3. The choice stops when each word has distance at most $d - 1$ from a codeword. So the balls of radius $d - 1$ cover the space. The balls of the smaller radius are disjoint, and they need not cover it.
:::

::: answer chk:cbd-asymptotic
1. Yes, since $1 - h(0.2) \approx 0.278 > 0.25$, and the lower bound holds for every length. No for rate $0.55$, because $\alpha_2(0.2) \le 1 - h(0.1) \approx 0.531$.
2. No. The relative distance is 1, but the rate $1/n$ tends to 0.
3. For $\delta > \theta$ the function $h_q$ decreases, and $1 - h_q(\delta)$ is positive. But the Plotkin bound gives $\alpha_q(\delta) = 0$ there. So the statement would be false.
:::

::: answer chk:cbd-explicit
1. No, since $\delta = 101/n$ tends to 0.
2. For $q = 4$ it is 0, and for $q = 9$ it is $1/2$. Over $\mathbb{F}_4$ the line says nothing, since $R + \delta > 0$ for every code.
3. No. The rate $1 - 1/n$ tends to 1, but $\delta = 2/n$ tends to 0.
:::

## Exercises

::: solution exr:cbd-singleton-743
The bound is $k + d \le 8$, and the code has $k + d = 7$. For $k = 4$ the bound allows $d = 4$. A binary $[7, 4, 4]$ code would be an MDS code with $2 \le k \le n - 1$. By @prop:cbd-binary-mds it would be the even weight code, which has $k = 6$.
:::

::: solution exr:cbd-hamming-ten
All three have $t = 2$. $V_2(10, 2) = 56$ gives $\lfloor 1024/56 \rfloor = 18$. $V_2(11, 2) = 1 + 11 + 55 = 67$ gives $\lfloor 2048/67 \rfloor = 30$. $V_3(10, 2) = 1 + 20 + 180 = 201$ gives $\lfloor 59049/201 \rfloor = 293$. Since $A_2(10, 5) = A_2(11, 6)$, both 18 and 30 are upper bounds for it, and 18 is better.
:::

::: solution exr:cbd-plotkin-eight
Here $\theta n = 4$, so $A_2(8, 5) \le 5/(5 - 4) = 5$. By @lem:cbd-change-length, $A_2(8, 5) = A_2(9, 6) \le 6/(6 - 4.5) = 4$. The words $00000000$, $11111000$, $00011111$ and $11100111$ have the distances 5, 5, 6, 6, 5 and 5. So $A_2(8, 5) = 4$.
:::

::: solution exr:cbd-exact-distance
Let $C$ have $A_q(n, d) \ge q \ge 2$ words and all distances at least $d$, and let $e$ be its minimum distance. If $e = d$, we are done. If $e > d$, take codewords $c$ and $c'$ at distance $e$. Change one letter of $c$, at a position where they differ, to the letter of $c'$. The distance from $c$ to $c'$ is now $e - 1$, and every other distance from $c$ falls by at most 1. So all distances are at least $e - 1 \ge d$. The new code has the same size and minimum distance $e - 1$. After $e - d$ steps it is $d$.
:::

::: solution exr:cbd-singleton
Apply the first part of the lemma $d - 1$ times. This gives $A_q(n, d) \le A_q(n - d + 1, 1) = q^{n - d + 1}$.

Let $C$ be a linear $[n, k, d]_q$ code with $1 \le k \le n - 1$. Its check matrix has $n - k$ rows, so any $n - k + 1$ columns are dependent. By @thm:lcod-columns, $d \le n - k + 1$. For $k = n$ we have $d = 1$.
:::

::: solution exr:cbd-hamming
The balls of radius $t$ around the $M$ codewords are disjoint, so their union has $M \, V_q(n, t)$ words. This is $q^n$ exactly when every word lies in a ball, and then it lies in one ball only.

Let $C$ be such a code with $M \ge 2$, and let $c$ be a codeword. Another codeword has distance at least $2t + 1$ from $c$, so $n \ge 2t + 1$. Choose a word $y$ at distance $t + 1$ from $c$. It lies in the ball of a codeword $c' \ne c$. So $d(c, c') \le (t + 1) + t = 2t + 1$, and the minimum distance is $2t + 1$.
:::

::: solution exr:cbd-mds-dual
Let $C$ be MDS, and let $x \in C^{\perp}$ be nonzero with $\operatorname{wt}(x) \le k$. Choose a set $S$ of $k$ positions that contains the support of $x$. By @prop:cbd-mds-columns, $S$ is an information set. So for a position $i$ with $x_i \ne 0$ there is a codeword $c$ with $c_i = 1$ and $c_j = 0$ for the other $j \in S$. Then $x \cdot c = x_i \ne 0$, a contradiction. So $C^{\perp}$ has minimum distance at least $k + 1$. Its dimension is $n - k$, so the Singleton bound gives at most $k + 1$, and $C^{\perp}$ is MDS. The other direction follows from $(C^{\perp})^{\perp} = C$.
:::

::: solution exr:cbd-binary-mds
Three binary words of length $d + 1$ have distances with sum at most $2(d + 1)$, because a coordinate separates 0 or 2 of the three pairs. If all distances were at least $d$, then $3d \le 2d + 2$, which is false for $d \ge 3$. So $A_2(d + 1, d) = 2$. The second part of @lem:cbd-change-length, applied $n - d - 1$ times, gives $A_2(n, d) \le 2^{n - d - 1} \cdot 2 = 2^{n - d}$.
:::

::: solution exr:cbd-plotkin-even
Let $C$ have $M$ words. For $M \le 2$ the claim holds, since $d \le n$ gives $d/(2d - n) \ge 1$. Let $M \ge 3$. A column with $m$ ones separates $m(M - m)$ pairs. This is at most $M^2/4$, and at most $(M^2 - 1)/4$ for odd $M$. The sum of the distances over the $M(M - 1)/2$ pairs is at least $dM(M - 1)/2$.

If $M$ is even, $dM(M - 1)/2 \le nM^2/4$, so $M(2d - n) \le 2d$ and $M/2 \le d/(2d - n)$. As $M/2$ is an integer, we may round down. If $M$ is odd, $dM(M - 1)/2 \le n(M - 1)(M + 1)/4$. So $2dM \le n(M + 1)$, which is the same as $(M + 1)(2d - n) \le 2d$. The integer $(M + 1)/2$ is at most $d/(2d - n)$, and $M < M + 1 \le 2 \lfloor d/(2d - n) \rfloor$.

For $(7, 5)$ the bound is $2 \lfloor 5/3 \rfloor = 2$, and for $(8, 6)$ it is $2 \lfloor 6/4 \rfloor = 2$. Two words always exist, so both values are 2.
:::

::: solution exr:cbd-clique
The bounds are rounded down. For $n = 6$ and $n = 7$ we have $d \le n/2$, and the Plotkin bound does not apply.

| $n$ | $A_2(n, 3)$ | Singleton | Hamming | Plotkin |
|:--|:--|:--|:--|:--|
| 3 | 2 | 2 | 2 | 2 |
| 4 | 2 | 4 | 3 | 3 |
| 5 | 4 | 8 | 5 | 6 |
| 6 | 8 | 16 | 9 | |
| 7 | 16 | 32 | 16 | |

Now $A_2(n, 3) = A_2(n + 1, 4)$. For $n + 1 = 4, 5, 6, 7$ the exercise gives $2 \lfloor 4/(8 - n - 1) \rfloor = 2, 2, 4, 8$. For $n + 1 = 8 = 2d$ the proposition gives $4d = 16$.
:::

::: solution exr:cbd-lean-singleton
```lean
import Mathlib.InformationTheory.Hamming
import Mathlib.Data.Fintype.CardEmbedding
import Mathlib.Data.Fintype.BigOperators

theorem singleton_bound {q n d : ℕ} (hd : 1 ≤ d) (hdn : d ≤ n)
    (C : Finset (Fin n → Fin q))
    (hC : ∀ x ∈ C, ∀ y ∈ C, x ≠ y → d ≤ hammingDist x y) :
    C.card ≤ q ^ (n - d + 1) := by
  let f : C → (Fin (n - d + 1) → Fin q) :=
    fun x i => x.1 (Fin.castLE (by omega) i)
  have hf : Function.Injective f := by
    intro x y hxy
    by_contra hne
    have hdist := hC x.1 x.2 y.1 y.2 (fun h => hne (Subtype.ext h))
    have hsub : (Finset.univ.filter fun i => x.1 i ≠ y.1 i) ⊆
        Finset.univ.filter fun i : Fin n => n - d + 1 ≤ i.1 := by
      intro i hi
      simp only [Finset.mem_filter, Finset.mem_univ, true_and] at hi ⊢
      by_contra hlt
      exact hi (congrFun hxy ⟨i.1, by omega⟩)
    have hcard : (Finset.univ.filter fun i : Fin n => n - d + 1 ≤ i.1).card ≤ d - 1 := by
      rw [← Finset.card_map Fin.valEmbedding]
      calc _ ≤ (Finset.Ico (n - d + 1) n).card := by
            apply Finset.card_le_card
            intro j hj
            simp only [Finset.mem_map, Finset.mem_filter, Finset.mem_univ, true_and] at hj
            obtain ⟨i, hi, rfl⟩ := hj
            simp [Finset.mem_Ico, hi, i.2]
        _ = d - 1 := by simp; omega
    have := Finset.card_le_card hsub
    unfold hammingDist at hdist
    omega
  simpa using Fintype.card_le_of_injective f hf
```
If two codewords have the same image, they differ only at positions $i \ge n - d + 1$. There are $d - 1$ of these, which contradicts `hdist`. The arithmetic is left to `omega`.
:::

::: solution exr:cbd-plotkin
In the proof of @thm:cbd-plotkin we have $M(M - 1) d \le S \le \theta n M^2$. The hypothesis says that $M(d - \theta n) = d$, so $M(M - 1) d = \theta n M^2$, and both inequalities are equalities. The sum $S$ has $M(M - 1)$ terms, each at least $d$, so every term is $d$. In each coordinate the number of ordered pairs that differ must be $\theta M^2$, so $\sum_a (m_a - M/q)^2 = 0$. This means that $m_a = M/q$ for every letter $a$.
:::

::: solution exr:cbd-varshamov
Apply @thm:cbd-varshamov to the length $n - 1$ and the distance $d - 1$. Here $1 \le k \le (n - 1) - 1$ and $2 \le d - 1 \le n - 1$, and the condition is the given one. We get an $[n - 1, k]$ code with minimum distance at least $d - 1$. Add a bit that makes each weight even. The new code is linear with dimension $k$. Its nonzero weights are even and at least $d - 1$, which is odd, so they are at least $d$.

As in @eq:cbd-ball-split, $V_2(n - 1, d - 2) = V_2(n - 2, d - 2) + V_2(n - 2, d - 3) \ge 2 V_2(n - 2, d - 3)$. So $V_2(n - 1, d - 2) < 2^{n - k}$ implies the new condition. For $n = 8$ and $k = d = 4$ the old condition is $V_2(7, 2) = 29 < 16$, which is false. The new one is $V_2(6, 1) = 7 < 8$, which is true. So an $[8, 4, 4]$ code exists.
:::

::: solution exr:cbd-random-linear
For fixed $m \ne 0$ the word $mG$ is uniform in $\mathbb{F}_q^n$, so $\operatorname{wt}(mG) < d_0$ has probability $V_q(n, d_0 - 1)/q^n$. There are $q^k - 1$ words $m \ne 0$. So the probability in question is at most $(q^k - 1) V_q(n, d_0 - 1)/q^n$. If this is less than 1, some $G$ has $\operatorname{wt}(mG) \ge d_0 \ge 1$ for all $m \ne 0$. Its rows are independent, so it generates an $[n, k]_q$ code with minimum distance at least $d_0$.

Write $V = V_q(n, d_0 - 1)$. If $(q^k - 1) V < q^n$, then $(q^k - 1)(V - 1) < q^n - (q^k - 1) \le q^n - 1$. So the condition here implies the one of the proposition. It is the stronger condition, and the proposition gives a little more.
:::

::: solution exr:cbd-asymptotic
The condition on $q$ says that $\delta < \theta$. By definition $h_q(\delta) = \delta \log_q (q - 1) + h(\delta)/\log_2 q$. Here $\log_q (q - 1) \le 1$ and $h(\delta) \le 1$, so $h_q(\delta) \le \delta + 1/\log_2 q$. Now @thm:cbd-asymptotic gives all parts of @eq:cbd-large-q. Since $1/\log_2 q \to 0$, the limit is $1 - \delta$.

Let $\delta > \theta$ and $d = \lceil \delta n \rceil$. The function $x/(x - \theta n)$ decreases for $x > \theta n$, so the Plotkin bound gives $A_q(n, d) \le \delta/(\delta - \theta)$. This does not depend on $n$, so $\alpha_q(\delta) = 0$. For $\delta = \theta$ and any $\delta' < \theta$ we have $\alpha_q(\theta) \le \alpha_q(\delta') \le 1 - \delta'/\theta$, because $A_q(n, d)$ does not increase with $d$. Let $\delta' \to \theta$.
:::

::: solution exr:cbd-singleton-paper
1. Delete the other $n - k = d - 1$ positions. The $q^k$ codewords stay distinct, as in the proof of @thm:cbd-singleton, and there are only $q^k$ words of length $k$.
2. Let $k = 2$ and fix a codeword $c$. By part 1, each letter occurs at a given position in exactly $q$ codewords. So for each position $i$ there are $q - 1$ other codewords that agree with $c$ at $i$. Since $d = n - 1$, no codeword other than $c$ agrees with $c$ in two positions, so these $n$ sets are disjoint. This gives $n(q - 1) \le q^2 - 1$ and $n \le q + 1$. Let $k \ge 3$. The codewords with a fixed last letter number $q^{k-1}$, by part 1. Without this letter they form a code of length $n - 1$ with distances at least $d = (n - 1) - (k - 1) + 1$, which again meets the Singleton bound. After $k - 2$ steps we have $k = 2$ and the length $n - k + 2 \le q + 1$.
3. Let $T$ be a set of $d$ positions, and let $i \in T$. The complement of $T$ has $k - 1$ positions, and together with $i$ it is an information set. So exactly $q$ codewords are zero outside $T$, one for each letter at $i$. The $q - 1$ nonzero ones have weight at least $d$, so their support is $T$. There are $\binom{n}{d}$ sets $T$, and each word of weight $d$ belongs to one of them. The tetracode has $\binom{4}{3} \cdot 2 = 8$ words of weight 3, and these are all its nonzero words.
:::
