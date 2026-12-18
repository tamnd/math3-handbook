---
title: The Hahn decomposition
---

For $\nu = f \cdot \mu$ the space splits into the positive set $\{f \ge 0\}$ and the negative set $\{f < 0\}$. @fig:radn-hahn shows such a split in the plane. Hahn's theorem says that every signed measure splits in this way, with no density at hand.

::: figure fig:radn-hahn {fig=n6-radn-hahn width=0.95}
The signed measure $\nu = f \cdot m_2$ on $[-1, 1]^2$, with $f = R(\theta) - r$ in polar coordinates and $R(\theta) = 0.55 + 0.15 \cos 3\theta$. Left: the positive set $P = \{r \le R(\theta)\}$, with $\nu(P) \approx 0.194$, and the negative set $N$, with $\nu(N) \approx -1.054$. Right: a disc $A$ with $\nu(A) \approx -0.020$. Its part in $P$ has the larger value $\nu(A \cap P) \approx 0.023$.
:::

::: theorem thm:radn-hahn (Hahn decomposition)
Let $\nu$ be a signed measure on $(X, \mathcal{A})$. There is a positive set $P$ such that $N = X \setminus P$ is a negative set. If $P'$ and $N' = X \setminus P'$ are another such pair, then $P \setminus P'$ and $P' \setminus P$ are null sets for $\nu$.
:::

The pair $(P, N)$ is a **Hahn decomposition** of $\nu$. The proof finds $P$ as a set with the largest value of $\nu$.

::: proof
Let $s = \sup \{\nu(A) : A \in \mathcal{A}\}$. Then $s \ge \nu(\emptyset) = 0$. That $s < \infty$ needs an argument of its own, which @exr:radn-hahn-proof gives. Here we use it. For any $A, B \in \mathcal{A}$, $\nu(A \cup B) \le s$, so
$$ \nu(A \cap B) = \nu(A) + \nu(B) - \nu(A \cup B) \ge \nu(A) + \nu(B) - s . $$ {#eq:radn-meet}
Take $A_k \in \mathcal{A}$ with $\nu(A_k) > s - 2^{-k}$. Fix $n$. By @eq:radn-meet and induction on $j \ge n$, $\nu(A_n \cap \dots \cap A_j) \ge s - 2^{-n} - \dots - 2^{-j} > s - 2^{1 - n}$. These sets decrease to $B_n = \bigcap_{k \ge n} A_k$, so continuity from above gives $\nu(B_n) \ge s - 2^{1 - n}$. The sets $B_n$ increase to a set $P$, and continuity from below gives $\nu(P) \ge s$. So $\nu(P) = s$.

If $E \subseteq P$ had $\nu(E) < 0$, then $\nu(P \setminus E) = s - \nu(E) > s$. If $E \subseteq N$ had $\nu(E) > 0$, then $\nu(P \cup E) = s + \nu(E) > s$. Both are impossible, so $P$ is positive and $N$ is negative.

For the uniqueness, $P \setminus P' = P \cap N'$ is a subset of the positive set $P$ and of the negative set $N'$. So every measurable $E \subseteq P \setminus P'$ has $\nu(E) \ge 0$ and $\nu(E) \le 0$. The same holds for $P' \setminus P$.
:::

So the positive set $P$ gives the largest value of $\nu$, and $N$ gives the smallest. On a finite set this needs no limits.

::: algorithm alg:radn-hahn (Hahn decomposition on a finite set)
1. given the masses $w_1, \dots, w_n$ of a signed measure on $\{1, \dots, n\}$
2. set $P = \{i : w_i > 0\}$ and $s = \sum_{i \in P} w_i$
3. return $P$, its complement $N$ and the largest value $s$
:::

```go file=examples/N6/radon/radon.go region=hahn
pos = make([]bool, len(w))
for i, x := range w {
    if x > 0 { // the point i is in P
        pos[i] = true
        top += x
    }
}
return pos, top
```

Each subset $A$ has $\nu(A) = \sum_{i \in A} w_i \le \sum_{i \in P} w_i$. The tests compare $s$ with the largest of all $2^n$ sums for random masses with $n \le 16$. A point with $w_i = 0$ may go to $P$ or to $N$, so the decomposition is not unique, as the theorem allows.

For $\nu = f \cdot \mu$ the pair $\{f \ge 0\}$, $\{f < 0\}$ is a Hahn decomposition. Another one is $\{f > 0\}$, $\{f \le 0\}$. They differ by the set $\{f = 0\}$, which is null for $\nu$.

::: check chk:radn-hahn
1. Find a Hahn decomposition of $\nu = \delta_0 - 2 \delta_1 + \frac12 \delta_2$ on $\mathcal{B}(\mathbb{R})$, and the largest value of $\nu$.
2. For $\nu = f \cdot m$ with $f(x) = \pi \cos \pi x + \frac12$ on $[0, 3]$, which set gives the largest value of $\nu$, and what is that value?
3. Where does the proof use that $\nu$ is countably additive and not only finitely additive?
:::
