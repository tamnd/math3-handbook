---
title: Point queries
---

A point query asks for one count $f_i$, for an item $i$ named after the stream ends. An exact answer for every $i$ needs the whole vector $f$. The sketches of this section answer every point query from a small table, with an additive error. The table has $d$ rows of $w$ counters, and each row has its own hash function into $\{0, \dots, w - 1\}$.

::: definition def:skch-count-min (Count-Min sketch) {lean="none: planned for Math3/D15/Ch06Streaming.lean, which is not written yet"}
Let $d, w \ge 1$, and let $h_1, \dots, h_d$ be hash functions $[n] \to \{0, \dots, w - 1\}$. The **Count-Min sketch** is a table $C$ of $d \times w$ counters, all $0$ at the start. An update $(a, c)$ adds $c$ to $C[r, h_r(a)]$ for $r = 1, \dots, d$. The estimate of $f_i$ is
$$
\hat f_i = \min_{1 \le r \le d} C[r, h_r(i)] .
$$
:::

At the end, $C[r, v]$ is the sum of $f_j$ over the items $j$ with $h_r(j) = v$. So in the cash register model, where all counts are at least $0$, each row gives $C[r, h_r(i)] = f_i + E_r$, with the excess $E_r = \sum f_j$ over the items $j \ne i$ in the same cell. Since $E_r \ge 0$, the estimate never falls below $f_i$. The hash functions only decide how large the excess is.

::: example ex:skch-count-min (A table of width three)
Use $d = 2$, $w = 3$ and the prime $p = 7$. Number the letters $\mathtt{a}, \dots, \mathtt{e}$ as $1, \dots, 5$, and take $h_1(x) = ((2x + 1) \bmod 7) \bmod 3$ and $h_2(x) = ((3x + 2) \bmod 7) \bmod 3$. The letters go to the cells $(h_1, h_2)$ as follows: $\mathtt{a}$ to $(0, 2)$, $\mathtt{b}$ to $(2, 1)$, $\mathtt{c}$ to $(0, 1)$, $\mathtt{d}$ to $(2, 0)$ and $\mathtt{e}$ to $(1, 0)$. The stream of @sec:skch-opening fills the table
$$
C = \begin{pmatrix} 12 & 2 & 6 \\ 4 & 7 & 9 \end{pmatrix} .
$$
The estimates are $\hat f_{\mathtt{a}} = \min(12, 9) = 9$, $\hat f_{\mathtt{b}} = 6$, $\hat f_{\mathtt{c}} = 7$, $\hat f_{\mathtt{d}} = 4$ and $\hat f_{\mathtt{e}} = 2$. The true counts are $9, 4, 3, 2, 2$, so $\mathtt{a}$ and $\mathtt{e}$ are exact, and the others are too large by $2$, $4$ and $2$. @fig:skch-count-min shows the table.
:::

::: figure fig:skch-count-min {fig=d15-skch-count-min width=0.8}
The Count-Min table of @ex:skch-count-min, with $2$ rows and $3$ columns. Each cell shows its counter and the letters that hash to it. The two cells of the letter $\mathtt{c}$ are marked; they hold $12$ and $7$, so the estimate of $f_{\mathtt{c}} = 3$ is $7$.
:::

For the hash functions we take the family of @thm:dst-universal. Fix a prime $p > \max(n, w)$, and view the items as the numbers $1, \dots, n$. For $w \ge 2$ the functions $h_{a,b}(x) = ((ax + b) \bmod p) \bmod w$, with $a \in \{1, \dots, p - 1\}$ and $b \in \{0, \dots, p - 1\}$, form a universal family (@def:dst-universal-family): two fixed items collide with probability at most $1/w$. A function of the family is stored as the pair $(a, b)$, in $2\lceil \log_2 p \rceil$ bits. By Bertrand's postulate, proved in T1 Elementary Number Theory, some prime with $\max(n, w) < p \le 2\max(n, w)$ exists.

::: theorem thm:skch-count-min (The Count-Min bound) {lean="none: planned for Math3/D15/Ch06Streaming.lean, which is not written yet"}
Let $0 < \varepsilon < 1$ and $0 < \delta < 1$, and let $w = \lceil e/\varepsilon \rceil$ and $d = \lceil \ln(1/\delta) \rceil$. Draw $h_1, \dots, h_d$ independently from the universal family above. Then for every stream with counts $f_j \ge 0$ and every item $i$,
$$
f_i \le \hat f_i, \qquad
    \mathbb{P}\bigl(\hat f_i > f_i + \varepsilon F_1\bigr) \le \delta .
$$
The memory is $dw$ counters and $d$ hash functions.
:::

::: proof
The first inequality was shown above. If $F_1 = 0$ there is nothing more to prove, so let $F_1 > 0$. Fix a row $r$. Since $\varepsilon < 1$ we have $w \ge 3$, so the family is universal. By linearity of expectation (@thm:linearity-expectation),
$$
\mathbb{E}E_r = \sum_{j \ne i} f_j \,\mathbb{P}\bigl(h_r(j) = h_r(i)\bigr)
    \le \frac{F_1}{w} \le \frac{\varepsilon F_1}{e} .
$$
Markov's inequality (@thm:markov-inequality) gives $\mathbb{P}(E_r \ge \varepsilon F_1) \le \mathbb{E}E_r/(\varepsilon F_1) \le 1/e$.

The estimate exceeds $f_i + \varepsilon F_1$ only if every row has $E_r > \varepsilon F_1$. The excess $E_r$ depends only on $h_r$, so the $d$ excesses are independent (@def:independent-random-variables). Hence the probability is at most $e^{-d} \le \delta$, since $d \ge \ln(1/\delta)$.
:::

For $\varepsilon = 0.1$ and $\delta = 0.01$ the table has $d = 5$ rows of $w = 28$ counters. The proof uses only that two items collide with probability at most $1/w$. Cormode and Muthukrishnan state the bound with pairwise independent hash functions [@cormodemuthukrishnan2005]. The minimum needs $E_r \ge 0$, so it is correct only when the counts stay at least $0$. With negative counts the minimum can fall far below $f_i$; @exr:skch-turnstile-cm gives an example and a repair.

## Signs and the median

Count Sketch, due to Charikar, Chen and Farach-Colton [@charikarchenfarachcolton2004], adds a random sign to each item in each row. Signed collisions cancel on average, so the excess has mean $0$. Its size depends on the norm $\|f\|_2 = \sqrt{F_2}$ in place of $F_1$.

::: definition def:skch-count-sketch (Count Sketch) {lean="none: planned for Math3/D15/Ch06Streaming.lean, which is not written yet"}
Let $h_1, \dots, h_d$ be hash functions $[n] \to \{0, \dots, w - 1\}$, and let $s_1, \dots, s_d$ be sign functions $[n] \to \{-1, +1\}$. The **Count Sketch** is a table $C$ of $d \times w$ counters, all $0$ at the start. An update $(a, c)$ adds $c\,s_r(a)$ to $C[r, h_r(a)]$ for $r = 1, \dots, d$. The estimate of $f_i$ is the median over $r$ of $X_r = s_r(i)\,C[r, h_r(i)]$.
:::

For the signs we use the bits of @prop:drnd-pairwise-bits. Let $b$ be the least integer with $2^b - 1 \ge n$, and draw $b$ fair bits. Send the item $i$ to the set $S_i \subseteq [b]$ of the positions of the ones in the binary form of $i$, and let $s(i) = (-1)^{Y_{S_i}}$. These signs are uniform and pairwise independent, and they need $b$ random bits.

::: proposition prop:skch-count-sketch (The Count Sketch bound) {lean="none: planned for Math3/D15/Ch06Streaming.lean, which is not written yet"}
Let $0 < \varepsilon < 1$ and $0 < \delta < 1$. Let $w = \lceil 4/\varepsilon^2 \rceil$, and let $d$ be the least odd integer with $d \ge 8\ln(1/\delta)$. Draw $h_1, \dots, h_d$ from the universal family and $s_1, \dots, s_d$ from the sign family above, all $2d$ draws independent. Then for every vector $f \in \mathbb{Z}^n$ and every item $i$, the estimate $\hat f_i$ of Count Sketch satisfies
$$
\mathbb{P}\bigl(|\hat f_i - f_i| > \varepsilon \|f\|_2\bigr) \le \delta .
$$
:::

::: proof
Fix a row, and drop the index $r$. Since $s(i)^2 = 1$,
$$
X = f_i + Y, \qquad
    Y = \sum_{j \ne i} [h(j) = h(i)]\, s(i)s(j)\, f_j ,
$$
where $[\,\cdot\,]$ is $1$ if the condition holds and $0$ otherwise. First fix $h$ and average over the signs. For $j \ne l$, pairwise independence gives $\mathbb{E}[s(j)s(l)] = 0$. In $Y^2$ the terms with $j \ne l$ contain $s(i)^2 s(j)s(l) = s(j)s(l)$, so they vanish, and
$$
\mathbb{E}[Y^2 \mid h] = \sum_{j \ne i} [h(j) = h(i)]\, f_j^2 .
$$
Now average over $h$. Each collision has probability at most $1/w$, so $\mathbb{E}Y^2 \le \|f\|_2^2/w \le \varepsilon^2\|f\|_2^2/4$. If $f = 0$ then $Y = 0$. Otherwise Markov's inequality for $Y^2$ gives
$$
\mathbb{P}\bigl(|Y| > \varepsilon\|f\|_2\bigr)
    \le \frac{\mathbb{E}Y^2}{\varepsilon^2\|f\|_2^2} \le \frac14 .
$$
The rows use independent draws, so $X_1, \dots, X_d$ are independent. By @prop:bins-median-trick with $\theta = f_i$, accuracy $\varepsilon\|f\|_2$ and $2k + 1 = d$, the median is off by more than $\varepsilon\|f\|_2$ with probability at most $e^{-d/8} \le \delta$.
:::

The proof never uses $f_j \ge 0$, so Count Sketch works in the turnstile model. Since $\|f\|_2 \le \|f\|_1$, and $\|f\|_1 = F_1$ when all counts are at least $0$, its error bound is never worse than that of Count-Min. It is much better when a few items hold most of the stream. The price is the width, $O(1/\varepsilon^2)$ in place of $O(1/\varepsilon)$. The bound holds for one fixed item. For all $n$ items at once, replace $\delta$ by $\delta/n$ and use the union bound (@thm:union-bound). Charikar, Chen and Farach-Colton prove a sharper form, in which the largest counts are left out of the norm [@charikarchenfarachcolton2004].

::: check chk:skch-count-min

1. In @ex:skch-count-min, which letters share a cell with $\mathtt{c}$ in each row?
2. Find $w$ and $d$ of @thm:skch-count-min for $\varepsilon = 0.01$ and $\delta = 0.001$.
3. Why can the estimate of Count Sketch be smaller than $f_i$?
:::
