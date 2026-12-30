---
title: Solutions
---

## Check yourself

::: answer chk:zsl-opening

1. $\chi(\mathcal{A}, t) = t^2 - 2t + 1$, with $\chi(-1) = 4$ and $\chi(1) = 0$. The two lines make $4$ pieces, and none is bounded.
2. The prediction is $\chi(-1) = 11$ pieces and $\chi(1) = 3$ bounded pieces. A drawing shows $11$ pieces, and $3$ of them are bounded.
:::

::: answer chk:zsl-regions

1. Use the functions $x$, $y$ and $x + y - 1$. The sign vectors $(+, +, -)$ (the triangle), $(+, +, +)$, $(-, +, -)$, $(-, +, +)$, $(+, -, -)$, $(+, -, +)$ and $(-, -, -)$ occur. The vector $(-, -, +)$ does not occur, since $x < 0$ and $y < 0$ give $x + y < 1$.
2. The rank is $1$. The essential form is the two points $0$ and $1$ of $\mathbb{R}$. The relatively bounded region is the strip $0 < x < 1$.
:::

::: answer chk:zsl-theorem

1. $\mathcal{A}' = \{x = 0, y = 0\}$ has rank $2 = \operatorname{rank} \mathcal{A}$, so part 3 applies. $\mathcal{A}''$ is the one point $y = 0$ on the line $x = 1$. Then $R$: $6 = 4 + 2$, and $B$: $0 = 0 + 0$.
2. $\chi = t^n - t^{n-1}$ and the rank is $1$. So $R = 1 + 1 = 2$ and $B = -(1 - 1) = 0$.
:::

::: answer chk:zsl-counting

1. $R = \binom{m}{0} + \binom{m}{1} = m + 1$ and $B = \binom{m-1}{1} = m - 1$, as in @ex:zsl-line.
2. $\chi(\mathcal{S}_3, t) = t (t - 3)^2$ gives $\chi(-1) = -16$ and $\chi(1) = 4$. So $R = (-1)^3 (-16) = 16$, and $B = (-1)^2 \cdot 4 = 4$, since the rank is $2$.
:::

::: answer chk:zsl-orientations

1. The orientations $1 \to 2 \to 3$, $1 \to 2 \leftarrow 3$, $1 \leftarrow 2 \to 3$ and $1 \leftarrow 2 \leftarrow 3$ are all acyclic. They match the regions $x_1 < x_2 < x_3$, $\{x_1 < x_2, x_3 < x_2\}$, $\{x_2 < x_1, x_2 < x_3\}$ and $x_3 < x_2 < x_1$.
2. All three edges must point the same way, or two of them make a cycle. So there are $2$. Also $P(G, t) = t (t - 1)$ and $P(G, -1) = 2$.
:::

::: answer chk:zsl-faces

1. One point, $6$ rays and $6$ regions: $1 - 6 + 6 = 1 = (-1)^2$.
2. The $m$ points and the $m + 1$ open intervals: $m - (m + 1) = -1$.
:::

::: answer chk:zsl-beta

1. Here $r = 1$ and $r(A) = 1$ for $A \neq \emptyset$. So $\beta = -\bigl( 3 \cdot (-1) + 3 \cdot 1 + (-1) \bigr) = 1$.
2. $\beta = 0 - 1 - 1 + 2 = 0$. Send one line to infinity. The other line gives one point on a line, with $2$ regions and none bounded. So $R(\mathcal{A}) = 4 = 2 \cdot 2$ and $B = 0$.
:::

::: answer chk:zsl-shi

1. The region $0 < x_1 - x_2 < 1$ is $R_0$, with the label $11$. The region $x_1 - x_2 > 1$ is behind $x_1 - x_2 = 1$, with the label $21$. The region $x_1 < x_2$ is behind $x_1 = x_2$, with the label $12$.
2. Car $1$ parks at $3$. Car $2$ finds $3$ full and parks at $1$. Place $2$ stays empty. So $k = 1$, and $w + 1 = (1, 1)$.
:::

## Exercises

::: solution exr:zsl-parking-two
The sequences $11$, $12$, $21$ give $e = 3$; $22$, $23$, $32$ give $e = 1$; $13$, $31$, $33$ give $e = 2$. The classes are $\{11, 22, 33\}$, $\{12, 23, 31\}$ and $\{21, 32, 13\}$, with $e = 3, 1, 2$ in each.
:::

::: solution exr:zsl-four-lines
Yes. Four lines through one point make $8$ regions. The point has $\mu = 3$, so $\chi = t^2 - 4t + 3$, with $\chi(-1) = 8$. Three parallel lines and one more line give the same $\chi$.
:::

::: solution exr:zsl-planes
Put $\Phi(n, m) = \sum_{i=0}^{n} \binom{m}{i}$. It grows with $m$, and $\Phi(n, m - 1) + \Phi(n - 1, m - 1) = \Phi(n, m)$ by Pascal's rule. We show $R(\mathcal{A}) \le \Phi(n, m)$ by induction on $n + m$. If $m = 0$, then $R = 1$; this covers $n = 0$. Let $n, m \ge 1$ and $H \in \mathcal{A}$. Then $\mathcal{A}'$ has $m - 1$ hyperplanes in $\mathbb{R}^n$, and $\mathcal{A}''$ has at most $m - 1$ hyperplanes in $H$, of dimension $n - 1$. By part 1 of @lem:zsl-recursion, $R(\mathcal{A}) \le \Phi(n, m - 1) + \Phi(n - 1, m - 1) = \Phi(n, m)$. By @cor:zsl-general-position, equality holds in general position. The hyperplanes $\sum_{i=1}^{n} k^{n-i} x_i = k^n$ for $k = 1, \dots, m$ are in general position, by the argument of @ex:zsl-five-planes. For planes the bound is $1 + m + \binom{m}{2} + \binom{m}{3} = (m^3 + 5m + 6)/6$.
:::

::: solution exr:zsl-type-b
A point is off $\mathcal{A}$ exactly when the $x_i$ are not $0$ and the $\lvert x_i \rvert$ are different. Its sign vector gives the signs $\varepsilon_i$ of the $x_i$. For $i < j$, $\lvert x_i \rvert > \lvert x_j \rvert$ exactly when $(x_i - x_j)(x_i + x_j) > 0$, so the sign vector also gives the order of the $\lvert x_i \rvert$. Conversely, the signs and this order give the sign of each $x_i \pm x_j$. Each choice occurs: take $x_i = \varepsilon_i w(i)$ for a permutation $w$. So $R = 2^n n!$. Also $(-1)^n \chi(-1) = \prod_{k=1}^{n} (2k - 1 + 1) = 2^n n!$.
:::

::: solution exr:zsl-catalan
As for the Shi arrangement (@exr:zsl-shi-bounded), the rank is $n - 1$. By @eq:har-catalan, $\chi(1) = \prod_{k=n+1}^{2n-1} (1 - k) = (-1)^{n-1} (2n - 2)! / (n - 1)!$. So $B = (2n - 2)! / (n - 1)! = n! \, C_{n-1}$ by @eq:gf-catalan-formula. For $n = 3$: $6 \cdot 2 = 12$.
:::

::: solution exr:zsl-shi-bounded
The normals $e_i - e_j$ lie in the space $\{y : y_1 + \dots + y_n = 0\}$ of dimension $n - 1$, and $e_1 - e_j$ for $2 \le j \le n$ are independent. So the rank is $n - 1$. By @eq:har-shi, $\chi(1) = (1 - n)^{n-1}$, and $B = (-1)^{n-1} (1 - n)^{n-1} = (n - 1)^{n-1}$. For $n = 3$ this is $4$.
:::

::: solution exr:zsl-braid-faces

1. By @sec:zsl-faces the faces are the nonempty sets of points with one sign vector in $\{+, 0, -\}$. For $z \in \mathbb{R}^n$, let $B_1, \dots, B_k$ be the sets on which $z$ is constant, ordered by increasing value. The sign vector of $z$ gives this ordered partition, and the partition gives the sign vector. Each partition occurs: put $z_i = l$ for $i \in B_l$. The flat $x(z)$ is the set of the points $y$ with $y_i = y_j$ whenever $i$ and $j$ lie in one block. It has dimension $k$, so the face of $z$ has dimension $k$.
2. $f_1 = 1$, $f_2 = 3 \cdot 2 = 6$ and $f_3 = 3! = 6$. Then $-1 + 6 - 6 = -1 = (-1)^3$.
:::

::: solution exr:zsl-beta-uniform
For $1 \le r \le n - 1$ no element $e$ is a loop or a coloop, $U_{r,n} \setminus e = U_{r,n-1}$ and $U_{r,n} / e = U_{r-1,n-1}$. By part 3 of @thm:zsl-beta, $\beta(U_{0,m}) = 0$ for $m \ge 1$, since $U_{0,m}$ has a loop. By part 2, $\beta(U_{m,m}) = 0$ for $m \ge 2$. The definition gives $\beta(U_{1,1}) = 1$, since $\chi(U_{1,1}, t) = t - 1$. Now use induction on $n$. For $n = 2$, $\beta(U_{1,2}) = -(-1 - 1 + 1) = 1 = \binom{0}{0}$. For $n \ge 3$, part 1 gives $\beta(U_{r,n}) = \beta(U_{r,n-1}) + \beta(U_{r-1,n-1})$. For $2 \le r \le n - 2$ this is $\binom{n-3}{r-1} + \binom{n-3}{r-2} = \binom{n-2}{r-1}$. For $r = 1$ it is $1 + 0$, and for $r = n - 1$ it is $0 + 1$.
:::

::: solution exr:zsl-beta-dual
Let $\lvert E \rvert = n$ and $r = r(E)$, so $M^{*}$ has rank $n - r$. Put $r^{*}(A) = \lvert A \rvert - r + r(E \setminus A)$ into @eq:zsl-beta-sum. For $n \ge 2$, $\sum_A (-1)^{\lvert A \rvert} \lvert A \rvert = \sum_k (-1)^k k \binom{n}{k} = 0$, and $\sum_A (-1)^{\lvert A \rvert} = 0$. With $B = E \setminus A$,
$$ \sum_A (-1)^{\lvert A \rvert} r(E \setminus A) = (-1)^n \sum_B (-1)^{\lvert B \rvert} r(B) = (-1)^{n+r} \beta(M) . $$
So $\beta(M^{*}) = (-1)^{n-r} (-1)^{n+r} \beta(M) = \beta(M)$. One loop has $\beta = 0$, and its dual $U_{1,1}$ has $\beta = 1$.
:::

::: solution exr:zsl-compute
The function `Regions` in `examples/D13/regions` fixes the signs one hyperplane at a time. It keeps a partial sign vector only if its strict system has a rational solution, and Fourier and Motzkin elimination decides this. The test `TestCounts` gives $6$, $16$, $30$, $7$ and $19$, as in the table of @sec:zsl-counting.
:::

::: solution exr:zsl-pak-stanley

1. On $R_0$, $x_i > x_j$ and $x_i - x_j < 1$ for $i < j$. So $x_i = x_j$ separates $R$ from $R_0$ exactly when $x_i < x_j$ on $R$, and it adds $1$ to $\lambda_j$. Also $x_i - x_j = 1$ separates them exactly when $x_i - x_j > 1$ on $R$, and it adds $1$ to $\lambda_i$. With $a = j$, $b = i$ in the first case and $a = i$, $b = j$ in the second case, the hyperplanes that add $1$ to $\lambda_a$ correspond to the elements of $C_a$.
2. Each $b \in C_a$ has $x_b < x_a$. The $x_b$ are different, since $x$ is off the hyperplanes $x_b = x_a$. So if $a$ has the $k$-th smallest value $x_a$, then $\lambda_a + 1 \le k$. Hence the $i$ indices with the smallest values have entries at most $i$, and $b_i \le i$.
3. Put $t_a(b) = x_a$ for $b < a$ and $t_a(b) = x_a - 1$ for $b > a$, so that $b \in C_a$ exactly when $x_b < t_a(b)$. Let $s \in C_a$, so $x_s < t_a(s) \le x_a$. Then $a \notin C_s$, since $a \in C_s$ would give $x_a < x_s$. Let $b \in C_s$, so $x_b < x_s$. If $b < a$, then $x_b < x_s < x_a$. If $b > a$ and $s > a$, then $x_b < x_s < x_a - 1$. If $b > a > s$, then $b > s$, and $x_b < x_s - 1 < x_a - 1$. In each case $b \in C_a$. So $\lambda_a \ge \lambda_s + 1$, and an index with the largest entry lies in no $C_a$.
4. For $b < s$, $b \in C_s$ exactly when $x_b < x_s$, that is, $z_b < x_s$. For $b > s$, $b \in C_s$ exactly when $x_b + 1 < x_s$, that is, $z_b < x_s$. So $C_s$ is the set of the $\lambda_s$ indices with the smallest $z_b$. Now use induction on $n$; for $n = 1$ there is one region. Delete the coordinate $x_s$ and keep the order of the other indices. This gives a point $x'$ off $\mathcal{S}_{n-1}$. Since $s$ lies in no $C_a$, its label is $\lambda$ without the entry $\lambda_s$. By induction this label determines the region of $x'$, that is, all signs of $x_a - x_b$ and $x_a - x_b - 1$ for $a < b$ with $a, b \neq s$. These signs give the order of the $z_b$. For $a < s < b$, for example, $z_a < z_b$ exactly when $x_a - x_b < 1$. So $\lambda$ determines $C_s$, which gives the sign of $x_b - x_s$ for $b < s$ and of $x_s - x_b - 1$ for $b > s$. The remaining signs come from part 3: $s \notin C_b$ gives $x_b - x_s < 1$ for $b < s$ and $x_s > x_b$ for $b > s$. So $\lambda$ determines the sign vector of $R$.
5. By parts 2 and 4, the map is an injection into $\mathrm{PF}_n$. Both sets have $(n + 1)^{n-1}$ elements, by @eq:zsl-shi-regions and @thm:zsl-parking. So it is a bijection.
:::

::: solution exr:zsl-lean
For $x$ off the points, the count is at most $n$, since the filter is a subset of `Finset.range n`. Conversely, for $k \le n$ the point $x = k + 1/2$ is off the points, and the points strictly below it are $1, \dots, k$.

```lean
import Mathlib

theorem regions_of_points (n : ℕ) :
    Set.range (fun x : {x : ℝ // ∀ j < n, x ≠ (j : ℝ) + 1} =>
      ((Finset.range n).filter (fun j : ℕ => (j : ℝ) + 1 < x)).card) = Set.Iic n := by
  ext k
  constructor
  · rintro ⟨x, rfl⟩
    exact (Finset.card_filter_le _ _).trans (Finset.card_range n).le
  · intro hk
    have hk' : k ≤ n := hk
    have hx : ∀ j < n, ((k : ℝ) + 1 / 2) ≠ (j : ℝ) + 1 := by
      intro j _ h
      have h2 : (2 : ℝ) * k + 1 = 2 * j + 2 := by linarith
      have h3 : 2 * k + 1 = 2 * j + 2 := by exact_mod_cast h2
      omega
    refine ⟨⟨(k : ℝ) + 1 / 2, hx⟩, ?_⟩
    show ((Finset.range n).filter (fun j : ℕ => (j : ℝ) + 1 < (k : ℝ) + 1 / 2)).card = k
    have hs : (Finset.range n).filter (fun j : ℕ => (j : ℝ) + 1 < (k : ℝ) + 1 / 2)
        = Finset.range k := by
      ext j
      simp only [Finset.mem_filter, Finset.mem_range]
      constructor
      · rintro ⟨_, h⟩
        have h1 : (j : ℝ) < k := by linarith
        exact_mod_cast h1
      · intro h
        have h1 : j + 1 ≤ k := by omega
        have h2 : (j : ℝ) + 1 ≤ k := by exact_mod_cast h1
        exact ⟨by omega, by linarith⟩
    rw [hs, Finset.card_range]
```
:::
