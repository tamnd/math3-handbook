---
title: The local lemma
---

The lemma gives each event $A_i$ a weight $x_i$ in $[0, 1)$, a bound for its probability once its neighbors are taken into account. Erdős and Lovász proved a symmetric form [@erdoslovasz1975]. The general form below and the constant $e$ of @cor:lll-symmetric appear in [@spencer1977].

## The general lemma

The following theorem is the **Lovász local lemma**.

::: theorem thm:lll-general (The Lovász local lemma) {lean="none: the local lemma is not in Mathlib; the induction on conditional probabilities is long"}
Let $A_1, \dots, A_n$ be events with a dependency graph of events $D$, and let $\Gamma(i)$ be the set of the neighbors of $i$ in $D$. Suppose that there are real numbers $x_1, \dots, x_n$ in $[0, 1)$ with
$$ \mathbb{P}(A_i) \le x_i \prod_{j \in \Gamma(i)} (1 - x_j) \qquad \text{for each } i \in [n] . $$ {#eq:lll-general}
Then
$$ \mathbb{P}\Big( \bigcap_{i=1}^{n} A_i^c \Big) \ge \prod_{i=1}^{n} (1 - x_i) > 0 . $$ {#eq:lll-product}
:::

::: proof
For $S \subseteq [n]$ write $C_S = \bigcap_{j \in S} A_j^c$, with $C_\emptyset$ the whole space. We prove two statements by induction on $s \ge 0$.

(a) $\mathbb{P}(C_S) \ge \prod_{j \in S} (1 - x_j)$ for every $S$ with $|S| = s$.

(b) $\mathbb{P}(A_i \mid C_S) \le x_i$ for every $S$ with $|S| = s$ and every $i \notin S$.

For $s = 0$, (a) says $1 \ge 1$, and (b) says $\mathbb{P}(A_i) \le x_i$, which follows from @eq:lll-general since each factor $1 - x_j$ is at most 1. Let $s \ge 1$, and suppose that (a) and (b) hold for all smaller sizes.

Proof of (a). Write $S = \{j_1, \dots, j_s\}$ and $S_t = \{j_1, \dots, j_{t-1}\}$. By (a) for the sets $S_t$, each $C_{S_t}$ has positive probability. By the multiplication rule (@prop:cp-multiplication-rule) and by (b) for the sets $S_t$,
$$ \mathbb{P}(C_S) = \prod_{t=1}^{s} \mathbb{P}\big( A_{j_t}^c \mid C_{S_t} \big) \ge \prod_{t=1}^{s} (1 - x_{j_t}) . $$

Proof of (b). Let $|S| = s$ and $i \notin S$. Split $S$ into $S_1 = S \cap \Gamma(i)$ and $S_2 = S \setminus S_1$. The events $A_j$ with $j \in S_2$ are not neighbors of $i$, so by @def:lll-dependency-graph $\mathbb{P}(A_i \cap C_{S_2}) = \mathbb{P}(A_i) \, \mathbb{P}(C_{S_2})$. If $S_1 = \emptyset$, this gives $\mathbb{P}(A_i \mid C_S) = \mathbb{P}(A_i) \le x_i$. Let $S_1 = \{j_1, \dots, j_r\}$ with $r \ge 1$. By (a) for $S$ and $S_2$ both $C_S$ and $C_{S_2}$ have positive probability, and $C_S \subseteq C_{S_2}$, so
$$ \mathbb{P}(A_i \mid C_S) = \frac{\mathbb{P}(A_i \cap C_S)}{\mathbb{P}(C_S)} \le \frac{\mathbb{P}(A_i \cap C_{S_2})}{\mathbb{P}(C_S)} = \frac{\mathbb{P}(A_i)}{\mathbb{P}(C_S \mid C_{S_2})} . $$
By the multiplication rule,
$$ \mathbb{P}(C_S \mid C_{S_2}) = \prod_{t=1}^{r} \mathbb{P}\big( A_{j_t}^c \mid C_{S_2 \cup \{j_1, \dots, j_{t-1}\}} \big) \ge \prod_{t=1}^{r} (1 - x_{j_t}) , $$
by (b) for the sets $S_2 \cup \{j_1, \dots, j_{t-1}\}$, which have fewer than $s$ elements and do not contain $j_t$. With @eq:lll-general,
$$ \mathbb{P}(A_i \mid C_S) \le \frac{x_i \prod_{j \in \Gamma(i)} (1 - x_j)}{\prod_{j \in S_1} (1 - x_j)} \le x_i , $$
since $S_1 \subseteq \Gamma(i)$ and the other factors are at most 1.

Statement (a) for $S = [n]$ is @eq:lll-product, and the product is positive since each $x_i < 1$.
:::

The bound @eq:lll-product is often exponentially small in $n$. So the lemma proves that a good point exists, but random trials may need many attempts to find one. @sec:lll-moser-tardos gives a fast search.

::: example ex:lll-ring-weights (Weights for the ring)
In @ex:lll-ring each event has probability $1/8$ and two neighbors. Take $x_i = 1/3$ for all $i$. Then
$$ x_i \prod_{j \in \Gamma(i)} (1 - x_j) = \frac{1}{3} \Big( \frac{2}{3} \Big)^2 = \frac{4}{27} \approx 0.148 \ge \frac{1}{8} , $$
and @thm:lll-general gives $\mathbb{P}(\text{no edge is monochromatic}) \ge (2/3)^8 \approx 0.039$. An exact count of the $2^{24}$ colorings gives $(7^8 + 1)/2^{24} \approx 0.344$.
:::

## The symmetric lemma

When all events have the same bound $p$ and the degrees are at most $d$, equal weights give a short condition.

::: corollary cor:lll-symmetric (The symmetric local lemma) {lean="none: rests on thm:lll-general"}
Let $A_1, \dots, A_n$ be events with a dependency graph of events in which each vertex has degree at most $d$, and let $\mathbb{P}(A_i) \le p$ for each $i$. If
$$ e \, p \, (d + 1) \le 1 , $$ {#eq:lll-symmetric}
then $\mathbb{P}\big( \bigcap_{i} A_i^c \big) > 0$.
:::

::: proof
If $d = 0$, take $x_i = p$, which is at most $1/e < 1$. The products in @eq:lll-general are empty, and the condition holds. Let $d \ge 1$ and take $x_i = 1/(d + 1)$ for all $i$. Since $1 + t \le e^t$ for real $t$, we have $(1 + 1/d)^d \le e$. So
$$ x_i \prod_{j \in \Gamma(i)} (1 - x_j) \ge \frac{1}{d + 1} \Big( \frac{d}{d + 1} \Big)^d = \frac{1}{(d + 1) (1 + 1/d)^d} \ge \frac{1}{e (d + 1)} \ge p . $$
In both cases @thm:lll-general applies.
:::

The function $x (1 - x)^d$ has its maximum on $[0, 1]$ at $x = 1/(d + 1)$, with the value $d^d / (d + 1)^{d + 1}$. So with equal weights the general lemma gives a little more than @eq:lll-symmetric: it needs $p \le d^d / (d + 1)^{d + 1}$. For the ring of @ex:lll-ring, $d = 2$ and $p = 1/8$, so @eq:lll-symmetric fails, since $3e/8 \approx 1.02$. The condition with $d^d/(d+1)^{d+1} = 4/27$ holds, and it is the computation of @ex:lll-ring-weights.

::: remark rem:lll-shearer (Shearer's bound)
J. B. Shearer found the best possible symmetric condition [@shearer1985]. Let $d \ge 2$. If each vertex of a dependency graph of events has degree at most $d$ and each event has probability at most $p$ with
$$ p < \frac{(d - 1)^{d - 1}}{d^d} , $$
then with positive probability no event happens. For larger $p$ there are events with such a dependency graph of which at least one always happens. For $d = 1$ the threshold is $1/2$: an event $A$ and its complement have probability $1/2$ each, and one of them happens.
:::

Since $(1 + 1/(d - 1))^{d - 1} < e$, Shearer's bound is larger than $1/(ed)$, so for $d \ge 2$ the condition $e p d \le 1$ is enough. As $d \to \infty$ his bound is $(1 + o(1))/(ed)$. So the constant $e$ in @eq:lll-symmetric cannot be replaced by a smaller one. @fig:lll-region compares the conditions with the union bound.

::: figure fig:lll-region {fig=d4-lll-region width=1}
The symmetric local lemma on logarithmic scales, for $1 \le d \le 1000$. The shaded region is $p \le 1/(e(d + 1))$ (@cor:lll-symmetric). The solid curve is $d^d/(d + 1)^{d + 1}$, the best bound of @thm:lll-general with equal weights. The dashed curve is Shearer's bound $(d - 1)^{d - 1}/d^d$ for $d \ge 2$ (@rem:lll-shearer). The dotted line $p = 1/1000$ is the union bound for 1000 events; the shaded region reaches above it for $d \le 366$.
:::

## Negative dependence

In some uses the events are not independent of their non-neighbors, but they become less likely when the non-neighbors are avoided. The proof of @thm:lll-general used the independence in one place only, the equation $\mathbb{P}(A_i \cap C_{S_2}) = \mathbb{P}(A_i) \, \mathbb{P}(C_{S_2})$. There the inequality $\le$ is enough, and this gives the following form [@erdosspencer1991].

::: proposition prop:lll-lopsided (The lopsided local lemma) {lean="none: rests on the proof of thm:lll-general"}
Let $A_1, \dots, A_n$ be events and $D$ a graph on $[n]$ with neighbor sets $\Gamma(i)$. Suppose that
$$ \mathbb{P}\Big( A_i \;\Big|\; \bigcap_{j \in S} A_j^c \Big) \le \mathbb{P}(A_i) $$
for each $i$ and each $S \subseteq [n] \setminus (\Gamma(i) \cup \{i\})$ with $\mathbb{P}\big( \bigcap_{j \in S} A_j^c \big) > 0$. If $x_1, \dots, x_n$ in $[0, 1)$ satisfy @eq:lll-general, then @eq:lll-product holds.
:::

::: proof
Repeat the proof of @thm:lll-general. In the proof of (b) the hypothesis with $S = S_2$ gives $\mathbb{P}(A_i \cap C_{S_2}) \le \mathbb{P}(A_i) \, \mathbb{P}(C_{S_2})$, and the rest is the same.
:::

@sec:lll-beyond uses this form for random permutations.

::: check chk:lll-statement
1. One hundred events have probability $1/40$ each, and each depends on at most 8 others. Does the union bound show that with positive probability none of them happens? Does @cor:lll-symmetric?
2. Where does the proof of @thm:lll-general use that each $x_i$ is less than 1?
3. Find two events $A$ and $B$ with a dependency graph with one edge, $\mathbb{P}(A) = \mathbb{P}(B) = 0.3$ and $\mathbb{P}(A^c \cap B^c) = 0.4$. Compare with the bound of @thm:lll-general for the best equal weights.
:::
