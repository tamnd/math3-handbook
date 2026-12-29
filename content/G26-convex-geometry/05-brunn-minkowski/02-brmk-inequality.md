---
title: The inequality
---

## Two boxes

A *box* in this chapter is a set $P = [\alpha_1, \beta_1] \times \dots \times [\alpha_n, \beta_n]$ with $\alpha_i < \beta_i$ for all $i$. Its sides $\beta_i - \alpha_i$ are positive, and $\operatorname{vol}(P) = \prod_i (\beta_i - \alpha_i) > 0$. The sum of two boxes is a box: the sum of the intervals $[\alpha_i, \beta_i]$ and $[\gamma_i, \delta_i]$ is $[\alpha_i + \gamma_i, \beta_i + \delta_i]$, so the sides add up.

::: lemma lem:brmk-boxes (Two boxes) {lean="none: Mathlib has no Brunn-Minkowski inequality"}
Let $P$ and $Q$ be boxes in $\mathbb{R}^n$ with the sides $a_1, \dots, a_n$ and $b_1, \dots, b_n$. Then
$$ \operatorname{vol}(P + Q)^{1/n} = \Big( \prod_{i=1}^n (a_i + b_i) \Big)^{1/n} \ge \Big( \prod_{i=1}^n a_i \Big)^{1/n} + \Big( \prod_{i=1}^n b_i \Big)^{1/n} . $$
Equality holds if and only if $a = \lambda b$ for some $\lambda > 0$, that is, when $P$ is a translate of a dilate of $Q$.
:::

::: proof
Divide the inequality by the left side. We must show $S_a + S_b \le 1$, where
$$ S_a = \Big( \prod_{i=1}^n \frac{a_i}{a_i + b_i} \Big)^{1/n} , \qquad S_b = \Big( \prod_{i=1}^n \frac{b_i}{a_i + b_i} \Big)^{1/n} . $$
All the quotients are positive. The inequality of the means (@prop:lag-am-gm) gives
$$ S_a + S_b \le \frac1n \sum_{i=1}^n \frac{a_i}{a_i + b_i} + \frac1n \sum_{i=1}^n \frac{b_i}{a_i + b_i} = \frac1n \sum_{i=1}^n 1 = 1 . $$
Equality holds if and only if the numbers $a_i/(a_i + b_i)$ are all equal and the numbers $b_i/(a_i + b_i)$ are all equal. The first condition says that $1/(1 + b_i/a_i)$ does not depend on $i$, so it says that $a_i / b_i = \lambda$ is the same for all $i$. Then the second condition holds as well.
:::

::: example ex:brmk-boxes (Sides 1, 2, 4 and 4, 2, 1)
Let $P$ have the sides $1, 2, 4$ and $Q$ the sides $4, 2, 1$ in $\mathbb{R}^3$. Both have the volume $8$. The sum has the sides $5, 4, 5$ and the volume $100$. The cube roots give $100^{1/3} \approx 4.6416$ against $2 + 2 = 4$. Two cubes of side $2$ would give the volume $64$ and the equality $4 = 2 + 2$.
:::

The program `examples/G26/brunn` computes these volumes. Its test also checks the boxes with the sides $1, 2, 4$ and $2, 4, 8$, a dilate by $2$, where the cube roots give $6 = 2 + 4$.

```go file=examples/G26/brunn/brunn.go region=boxes
// BoxSum returns the volumes of two boxes with sides a[i] and b[i] and of
// their sum, which is the box with sides a[i] + b[i].
func BoxSum(a, b []float64) (va, vb, vsum float64) {
    va, vb, vsum = 1, 1, 1
    for i := range a {
        va *= a[i]
        vb *= b[i]
        vsum *= a[i] + b[i]
    }
    return va, vb, vsum
}
```

## Unions of boxes

A *union of boxes* is a finite union of boxes $P_1 \cup \dots \cup P_p$ whose interiors are pairwise disjoint. The boundary of a box is a null set. The interiors are disjoint, so the volume of the union is $\sum_i \operatorname{vol}(P_i)$. The proof of the inequality for such unions cuts both sets by parallel hyperplanes. This idea is due to Hadwiger and Ohmann [@hadwigerohmann1956], and @fig:brmk-cut shows it in the plane.

::: figure fig:brmk-cut {fig=g26-brmk-cut width=0.95}
(a) A union $A$ of three boxes, cut by the line $x = c$ into $A^-$ (grey) and $A^+$ (tinted). The line leaves a whole box on each side. (b) A union $B$ of two boxes, cut by $x = d$, so that $B^+$ has the same part of the area of $B$ as $A^+$ has of $A$. (c) The sums $A^- + B^-$ and $A^+ + B^+$ lie on the two sides of the line $x = c + d$.
:::

::: theorem thm:brmk-compact (Brunn-Minkowski inequality) {lean="none: Mathlib has no Brunn-Minkowski inequality"}
Let $A$ and $B$ be nonempty compact sets in $\mathbb{R}^n$, $n \ge 1$. Then $A + B$ is compact, and
$$ \operatorname{vol}(A + B)^{1/n} \ge \operatorname{vol}(A)^{1/n} + \operatorname{vol}(B)^{1/n} . $$
:::

The proof has two steps, and the first step has three parts.

1. Step 1 is for unions of boxes, by induction on the total number of boxes. The first case is @lem:brmk-boxes.
2. In Step 1, a cut by a hyperplane $x_j = c$ splits $A$ into two unions with fewer boxes, and a parallel cut splits $B$ in the same ratio.
3. In Step 1, the induction hypothesis, applied to the two halves, gives the inequality for $A$ and $B$.
4. Step 2 is for compact sets, by unions of small cubes that decrease to $A$ and to $B$.

::: proof
The map $(a, b) \mapsto a + b$ is continuous, and $A \times B$ is compact, so $A + B$ is compact.

*Step 1: unions of boxes.* Let $A$ be a union of $p$ boxes and $B$ a union of $q$ boxes. We prove the inequality by induction on $k = p + q \ge 2$. For $k = 2$ the sets $A$ and $B$ are boxes, and @lem:brmk-boxes gives the inequality. Let $k \ge 3$, and assume the inequality for all pairs with fewer than $k$ boxes in total. The inequality does not change when we exchange $A$ and $B$, so we may assume $p \ge 2$.

Let $P_1 = \prod_i [\alpha_i, \beta_i]$ and $P_2 = \prod_i [\alpha'_i, \beta'_i]$ be two boxes of $A$. If the open intervals $(\alpha_i, \beta_i)$ and $(\alpha'_i, \beta'_i)$ met for each $i$, then the interiors of $P_1$ and $P_2$ would have a common point. So for some $j$ these two intervals are disjoint, say $\beta_j \le \alpha'_j$. Put $c = \beta_j$. Then $P_1 \subseteq \{ x_j \le c \}$ and $P_2 \subseteq \{ x_j \ge c \}$.

For a box $P$ of $A$ with $\beta_j(P) > c$ the set $P \cap \{ x_j \ge c \}$ is a box, since its $j$-th interval $[\max(\alpha_j(P), c), \beta_j(P)]$ has positive length. Let $A^+$ be the union of these boxes. In the same way, let $A^-$ be the union of the boxes $P \cap \{ x_j \le c \}$ for the boxes $P$ of $A$ with $\alpha_j(P) < c$. The interior of each new box lies in the interior of its box $P$, so $A^+$ and $A^-$ are unions of boxes. Further:

- $A^+ \subseteq A \cap \{ x_j \ge c \}$ and $A^- \subseteq A \cap \{ x_j \le c \}$;
- $P_2$ is a box of $A^+$, and $P_1$ is a box of $A^-$;
- $P_1$ gives no box of $A^+$, and $P_2$ gives no box of $A^-$, so each of $A^+$ and $A^-$ has at most $p - 1$ boxes;
- each box $P$ of $A$ is the union of its two pieces, which meet in a null set, so $\operatorname{vol}(A^+) + \operatorname{vol}(A^-) = \operatorname{vol}(A)$.

Put $\theta = \operatorname{vol}(A^+) / \operatorname{vol}(A)$. Then $0 < \theta < 1$, since $A^+ \supseteq P_2$ and $A^- \supseteq P_1$.

Now cut $B$. For $d \in \mathbb{R}$ let $\varphi(d) = \operatorname{vol}(B \cap \{ x_j \ge d \})$. For one box $Q$ of $B$ the volume of $Q \cap \{ x_j \ge d \}$ is the product of the sides of $Q$ other than the $j$-th side and of the number $\max(0, \beta_j(Q) - \max(d, \alpha_j(Q)))$. This is a continuous function of $d$, so $\varphi$ is continuous. Also $\varphi(d) = \operatorname{vol}(B)$ for $d$ below all the $\alpha_j(Q)$, and $\varphi(d) = 0$ for $d$ above all the $\beta_j(Q)$. By the intermediate value theorem (@thm:intermediate-value) there is a $d$ with $\varphi(d) = \theta \operatorname{vol}(B)$.

Define $B^+$ and $B^-$ with the hyperplane $x_j = d$ as we defined $A^+$ and $A^-$. Then $B^+$ and $B^-$ are unions of at most $q$ boxes each, with $\operatorname{vol}(B^+) = \theta \operatorname{vol}(B) > 0$ and $\operatorname{vol}(B^-) = (1 - \theta) \operatorname{vol}(B) > 0$. So both are nonempty.

The sums satisfy $A^+ + B^+ \subseteq \{ x_j \ge c + d \}$ and $A^- + B^- \subseteq \{ x_j \le c + d \}$. So they meet only in the hyperplane $\{ x_j = c + d \}$, a null set, and both lie in $A + B$. The pair $A^+, B^+$ has at most $(p - 1) + q = k - 1$ boxes, and so has the pair $A^-, B^-$. Write $\alpha = \operatorname{vol}(A)^{1/n}$ and $\beta = \operatorname{vol}(B)^{1/n}$. The induction hypothesis gives
$$ \begin{aligned} \operatorname{vol}(A + B) &\ge \operatorname{vol}(A^+ + B^+) + \operatorname{vol}(A^- + B^-) \\ &\ge \big( \theta^{1/n} \alpha + \theta^{1/n} \beta \big)^n + \big( (1 - \theta)^{1/n} \alpha + (1 - \theta)^{1/n} \beta \big)^n \\ &= \theta (\alpha + \beta)^n + (1 - \theta)(\alpha + \beta)^n = (\alpha + \beta)^n . \end{aligned} $$
This is the inequality for $A$ and $B$.

*Step 2: compact sets.* For $k \ge 1$ let $A_k$ be the union of the closed cubes $\prod_i [m_i 2^{-k}, (m_i + 1) 2^{-k}]$, $m \in \mathbb{Z}^n$, that meet $A$. The set $A$ is bounded, so there are finitely many such cubes, and $A_k$ is a union of boxes. Define $B_k$ in the same way. These sets have three properties.

- $A \subseteq A_k$, so $\operatorname{vol}(A_k) \ge \operatorname{vol}(A)$.
- $A_{k + 1} \subseteq A_k$. A cube of side $2^{-k-1}$ that meets $A$ lies in a cube of side $2^{-k}$ of the grid, and this cube meets $A$ as well.
- Each point of $A_k$ has a point of $A$ at a distance at most $\sqrt{n} \, 2^{-k}$, the diameter of a cube of $A_k$.

So the compact sets $A_k + B_k$ decrease. We show that their intersection is $A + B$. It contains $A + B$, since $A + B$ lies in each $A_k + B_k$. Conversely, let $x$ lie in all $A_k + B_k$, and write $x = a_k + b_k$ with $a_k \in A_k$ and $b_k \in B_k$. Choose $a'_k \in A$ with $|a_k - a'_k| \le \sqrt{n} \, 2^{-k}$, and $b'_k \in B$ in the same way. The set $A \times B$ is compact, so a subsequence of $(a'_k, b'_k)$ converges to some $(a, b) \in A \times B$. Along it $a_k + b_k \to a + b$, and so $x = a + b \in A + B$.

The set $A_1 + B_1$ is bounded and has finite volume. By the continuity of a measure from above (@thm:salg-continuity), $\operatorname{vol}(A_k + B_k) \to \operatorname{vol}(A + B)$. Step 1 gives
$$ \operatorname{vol}(A_k + B_k)^{1/n} \ge \operatorname{vol}(A_k)^{1/n} + \operatorname{vol}(B_k)^{1/n} \ge \operatorname{vol}(A)^{1/n} + \operatorname{vol}(B)^{1/n} , $$
and $k \to \infty$ gives the theorem.
:::

The proof never needs boxes of volume $0$: each box of the induction has positive sides, and a set of volume $0$ such as a point enters only in Step 2, through the cubes $A_k$.

## Three forms of the inequality

The volume of a dilate is $\operatorname{vol}(\lambda A) = |\lambda|^n \operatorname{vol}(A)$ by @prop:omeas-dilation. With weights $1 - t$ and $t$ the inequality takes forms in which the dimension enters less. One of them needs the inequality of the weighted means.

::: lemma lem:brmk-means (Weighted means of two numbers) {lean="none: Mathlib has it as Real.geom_mean_le_arith_mean_weighted"}
Let $x, y \ge 0$ and $0 \le t \le 1$. Then $x^{1 - t} y^t \le (1 - t) x + t y$, with $0^0 = 1$. If $x, y > 0$ and $0 < t < 1$, equality holds only for $x = y$.
:::

::: proof
For $t = 0$, $t = 1$ or $xy = 0$ the inequality is plain. Let $x, y > 0$ and $0 < t < 1$, and put $m = (1 - t) x + t y > 0$. The function $\psi(z) = z - 1 - \log z$ on $(0, \infty)$ has $\psi'(z) = 1 - 1/z$. So $\psi$ decreases on $(0, 1]$ and increases on $[1, \infty)$, and $\psi(z) > \psi(1) = 0$ for $z \ne 1$. Hence $\log z \le z - 1$, with equality only for $z = 1$. So
$$ (1 - t) \log \frac{x}{m} + t \log \frac{y}{m} \le (1 - t) \Big( \frac{x}{m} - 1 \Big) + t \Big( \frac{y}{m} - 1 \Big) = 0 . $$
The left side is $\log (x^{1 - t} y^t / m)$, and this gives the inequality. Equality forces $x/m = 1 = y/m$, so $x = y$.
:::

::: corollary cor:brmk-measurable (Measurable sets and three forms) {lean="none: Mathlib has no Brunn-Minkowski inequality"}
Let $A, B \subseteq \mathbb{R}^n$ be nonempty and Lebesgue measurable, and let $0 \le t \le 1$.

1. If $A + B$ is measurable, then $\operatorname{vol}(A + B)^{1/n} \ge \operatorname{vol}(A)^{1/n} + \operatorname{vol}(B)^{1/n}$, with $\infty^{1/n} = \infty$.
2. If $(1 - t) A + t B$ is measurable, then $\operatorname{vol}((1 - t) A + t B)^{1/n} \ge (1 - t) \operatorname{vol}(A)^{1/n} + t \operatorname{vol}(B)^{1/n}$.
3. If $(1 - t) A + t B$ is measurable and $A$ and $B$ have finite volume, then $\operatorname{vol}((1 - t) A + t B) \ge \operatorname{vol}(A)^{1 - t} \operatorname{vol}(B)^t$.

The sums are measurable when $A$ and $B$ are compact, closed or open.
:::

::: proof
*Form 1.* If $\operatorname{vol}(A) = \infty$, take $b \in B$. Then $A + b \subseteq A + B$, and $\operatorname{vol}(A + b) = \operatorname{vol}(A) = \infty$ by @prop:omeas-dilation. The same holds when $\operatorname{vol}(B) = \infty$. So let both volumes be finite, and let $\varepsilon > 0$. Lebesgue measure on $\mathbb{R}^n$ is inner regular: by @thm:omeas-regularity, whose proof holds in $\mathbb{R}^n$ (@sec:omeas-rn), there is a compact $A' \subseteq A$ with $\operatorname{vol}(A') > \operatorname{vol}(A) - \varepsilon$. We add one point of $A$ to $A'$, so that $A'$ is not empty; this is needed when $\operatorname{vol}(A) < \varepsilon$. Choose $B' \subseteq B$ in the same way. Then $A' + B' \subseteq A + B$, and @thm:brmk-compact gives
$$ \begin{aligned} \operatorname{vol}(A + B)^{1/n} &\ge \operatorname{vol}(A')^{1/n} + \operatorname{vol}(B')^{1/n} \\ &\ge \max(\operatorname{vol}(A) - \varepsilon, 0)^{1/n} + \max(\operatorname{vol}(B) - \varepsilon, 0)^{1/n} . \end{aligned} $$
Let $\varepsilon \to 0$.

*Form 2 from form 1.* For $0 < t < 1$ apply form 1 to the measurable sets $(1 - t) A$ and $t B$. Their volumes are $(1 - t)^n \operatorname{vol}(A)$ and $t^n \operatorname{vol}(B)$, and the $n$-th roots give form 2. For $t = 0$ the set $(1 - t) A + t B$ is $A$, and form 2 is an equality. The case $t = 1$ is the same.

*Form 3 from form 2.* Raise form 2 to the power $n$, and apply @lem:brmk-means to $x = \operatorname{vol}(A)^{1/n}$ and $y = \operatorname{vol}(B)^{1/n}$:
$$ \operatorname{vol}((1 - t) A + t B) \ge \big( (1 - t) x + t y \big)^n \ge \big( x^{1 - t} y^t \big)^n = \operatorname{vol}(A)^{1 - t} \operatorname{vol}(B)^t . $$

*Measurability.* For compact sets this is @thm:brmk-compact, and dilates of compact sets are compact. If $B$ is open, then $A + B$ is the union of the open sets $a + B$, $a \in A$, so it is open. If $A$ and $B$ are closed, let $A_m = A \cap [-m, m]^n$ and $B_m = B \cap [-m, m]^n$. Each point $a + b$ of $A + B$ lies in some $A_m + B_m$, so $A + B$ is the countable union of the compact sets $A_m + B_m$.
:::

Form 3 does not contain the dimension $n$. @exr:brmk-multiplicative shows that form 3 for all sets gives form 1 back, so the three forms are equivalent. For two convex bodies $K$ and $L$, form 2 says that $g(t) = \operatorname{vol}((1 - t) K + t L)^{1/n}$ lies above its chord on $[0, 1]$. Let $t, t' \in [0, 1]$, $0 \le \theta \le 1$ and $t'' = (1 - \theta) t + \theta t'$. By @exr:cbod-dilates, $(1 - \theta)((1 - t) K + t L) + \theta((1 - t') K + t' L) = (1 - t'') K + t'' L$. So form 2 for these two bodies gives $g(t'') \ge (1 - \theta) g(t) + \theta g(t')$, and $g$ is concave. The set $(1 - t) K + t L$ moves from $K$ to $L$, and this concavity is the source of the next three sections.

::: check chk:brmk-inequality

1. Find the volumes of the boxes with the sides $1, 1, 8$ and $2, 2, 2$ and of their sum, and check the inequality.
2. Let $A = [0, 1]^2$ and let $B$ be the segment $[0, 1] \times \{0\}$. Find $\operatorname{vol}(A + B)$, and check form 1 and form 3 with $t = 1/2$.
3. In Step 1 of the proof of @thm:brmk-compact, why must the hyperplane $x_j = c$ leave a whole box of $A$ on each side?
:::
