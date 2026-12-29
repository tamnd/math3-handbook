---
title: Three theorems of analysis
---

Soundness turns each intuitionistic proof about $R_D$ into a theorem about toposes. A proof that uses excluded middle can fail. This section tests three theorems in sheaves, where $R_D$ is a sheaf of continuous functions and we can see the failure. The intuitionistic proofs are for Grothendieck toposes, since they use the laws of $Q$ in @lem:intl-rationals.

## Order and arithmetic

For $x = (\ell, u)$ and $y = (\ell', u')$ in $R_D$, let $x < y$ be the formula $\exists q \, (q \in u \wedge q \in \ell')$, that is, a rational lies between them. Let $x \leq y$ be $\neg (y < x)$. For $q \colon Q$ let $\iota q$ be the pair $(\{ p \mid p < q \}, \{ r \mid q < r \})$.

::: lemma lem:intl-real-order (Rationals among the reals) {lean="none: this chapter has no Lean ties"}
In a Grothendieck topos, let $x = (\ell, u)$ be a variable of the type $R_D$. The following sequents hold.

1. $\iota q$ is a real: $\top \vdash_q \iota q \in R_D$.
2. $q \in \ell \dashv \vdash_{x, q} \iota q < x$ and $q \in u \dashv \vdash_{x, q} x < \iota q$.
3. $p \in \ell \wedge q \in u \vdash_{x, p, q} p < q$.
4. $x < y \wedge y < z \vdash_{x, y, z} x < z$ and $x < x \vdash_x \bot$.
:::

::: proof
1. The four formulas for $\iota q$ are laws of the rational numbers. For $\exists p \, (p < q)$ and $\exists r \, (q < r)$, for $p < q \dashv \vdash \exists r \, (p < r \wedge r < q)$ and its mirror image, for $p < q \wedge q < p \vdash \bot$, and for $p < r \vdash p < q \vee q < r$, use @lem:intl-rationals.
2. $\iota q < x$ is the formula $\exists p \, (q < p \wedge p \in \ell)$. By roundedness it is equivalent to $q \in \ell$. The second claim is the same for $u$.
3. By @lem:intl-rationals, $p < q$ or $p = q$ or $q < p$. If $p = q$, then $p \in \ell \wedge p \in u$, which disjointness excludes. If $q < p$, then roundedness gives $q \in \ell$, and disjointness excludes $q \in \ell \wedge q \in u$. So $p < q$.
4. Let $q$ lie between $x$ and $y$, and let $r$ lie between $y = (\ell', u')$ and $z$. Then $q \in \ell'$ and $r \in u'$, so $q < r$ by part 3. As $r$ is in the lower part of $z$, so is $q$. So $q$ lies between $x$ and $z$. The formula $x < x$ is $\exists q \, (q \in u \wedge q \in \ell)$, which disjointness excludes.

Each step is a rule of @def:intl-deduction, so @thm:intl-soundness applies.
:::

From now on we write $q$ for $\iota q$ when the type is clear. The next law of order needs locatedness.

::: lemma lem:intl-cotransitive (Comparison with a third number) {lean="none: this chapter has no Lean ties"}
In each Grothendieck topos, the sequent $x < y \vdash_{x, y, z \colon R_D} x < z \vee z < y$ holds.
:::

::: proof
Let $x = (\ell, u)$, $y = (\ell', u')$ and $z = (\ell'', u'')$. From $x < y$ we get $q$ with $q \in u$ and $q \in \ell'$. By roundedness there are $q_1 < q < q_2$ with $q_1 \in u$ and $q_2 \in \ell'$. Then $q_1 < q_2$ by @lem:intl-rationals, and locatedness of $z$ gives $q_1 \in \ell''$ or $q_2 \in u''$. In the first case $q_1$ lies between $x$ and $z$, so $x < z$. In the second case $q_2$ lies between $z$ and $y$, so $z < y$. Each step is a rule of @def:intl-deduction, so @thm:intl-soundness applies.
:::

We use sums and products only in $\mathsf{Sh}(X)$, where we can compute them. Let $f$ and $g$ be the functions of $x$ and $y$ at a stage $V$. The rules of the proof of @thm:intl-dedekind-reals give
$$ [x < y] = \bigcup_q \{ f < q \} \cap \{ q < g \} = \{ f < g \} . $$
So $x \leq y$ holds at $V$ exactly when $f \leq g$ on $V$. Sums are pointwise by @ex:intl-sum-of-cuts. For the product $x y$, let the lower part be the set of the $q$ for which there are $p \in \ell$, $r \in u$, $p' \in \ell'$ and $r' \in u'$ with
$$ q < p p' , \qquad q < p r' , \qquad q < r p' , \qquad q < r r' . $$
The upper part has $>$ in place of $<$. At $V$, the lower part at $q$ is the union of the open sets $\{ p < f < r \} \cap \{ p' < g < r' \}$ over the constants with these four inequalities. On such a set, $f g$ is at least the least of the four products, since the function $(s, t) \mapsto s t$ on a rectangle has its least value at a corner. So $f g > q$ there. Conversely, let $f(t) g(t) > q$. As multiplication is continuous and $\mathbb{Q}$ is dense, a small rational rectangle around $(f(t), g(t))$ has all four products above $q$. So the lower part at $q$ is $\{ f g > q \}$, and the product of cuts is the pointwise product of functions.

## The intermediate value theorem fails

The usual proof of the intermediate value theorem takes the supremum of the points where $f$ is negative, and it uses excluded middle to compare the value there with $0$. In sheaves on the plane, even a cubic polynomial with varying coefficients has no root that varies continuously.

::: proposition prop:intl-ivt (A cubic without a root in sheaves on the plane) {lean="none: this chapter has no Lean ties"}
In $\mathsf{Sh}(\mathbb{R}^2)$, let $\theta$ be the sentence
$$ \forall a \, \forall b \, \big( {-1} < a < 1 \wedge {-1} < b < 1 \Rightarrow \exists y \, ( -2 \leq y \leq 2 \wedge y^3 + a y + b = 0 ) \big) , $$
with all variables of the type $R_D$. Its hypothesis gives $p(-2) < 0 < p(2)$ for $p(y) = y^3 + a y + b$. But $\theta$ holds at no nonempty open set, and so $\neg \theta$ is valid.
:::

::: proof
*Plan.* With $a$ and $b$ the two coordinates, we show that no continuous root exists near the origin. On a curve of parameters, a continuous root would have to jump.

*The hypothesis.* The bounds on $a$ and $b$ give $p(-2) = -8 - 2a + b < -5$ and $p(2) = 8 + 2a + b > 5$.

*No root near the origin.* Let $a$ and $b$ be the coordinate functions on the open square $W = (-1, 1)^2$. By @thm:intl-dedekind-reals they are elements of $R_D(W)$. Suppose that the conclusion holds at an open $G \subseteq W$ with $(0, 0) \in G$. By part 4 of @cor:intl-site-forcing, some open $G' \ni (0, 0)$ carries a continuous function $y$ with $y^3 + a y + b = 0$ on $G'$. Choose $\delta > 0$ such that the disk of radius $\delta$ about the origin lies in $G'$, and choose $t \in (0, 1)$ with $9 t^4 + 9 t^6 < \delta^2$. For $\beta \in [-3, 3]$ the point $(-3 t^2, \beta t^3)$ lies in the disk. Put $v(\beta) = y(-3 t^2, \beta t^3) / t$. Then $v$ is continuous, and dividing the equation by $t^3$ gives
$$ g(v(\beta)) = \beta , \qquad g(v) = 3 v - v^3 . $$
The function $g$ decreases on $(-\infty, -1]$, increases on $[-1, 1]$ and decreases on $[1, \infty)$. Also $g(-2) = g(1) = 2$ and $g(-1) = g(2) = -2$. So for $\beta < -2$ the only solution of $g(v) = \beta$ is larger than $2$, and for $\beta > 2$ the only solution is smaller than $-2$.

Let $\beta^*$ be the largest $\beta \in [-3, 3]$ with $v(\beta) \geq 1$. It exists, as the set is closed and contains $-3$. As $v(3) < -2$, we have $\beta^* < 3$, and $v(\beta) < 1$ for $\beta > \beta^*$. By continuity $v(\beta^*) = 1$, so $\beta^* = g(1) = 2$. But $v(\beta) < -2$ for $\beta > 2$, and continuity at $\beta^* = 2$ fails. So the conclusion holds at no open set that contains the origin.

*Each nonempty open set.* Let $V \neq \varnothing$ be open, and let $(a_0, b_0) \in V$. The functions $a - a_0$ and $b - b_0$ satisfy the hypothesis on an open neighborhood $V' \subseteq V$ of $(a_0, b_0)$. The argument above, moved to $(a_0, b_0)$, shows that the conclusion holds at no open subset of $V'$ that contains $(a_0, b_0)$. So the implication in $\theta$ fails at $V'$ for these elements, and $\theta$ fails at $V$. By parts 1 and 3 of @cor:intl-site-forcing, $\neg \theta$ holds at $\mathbb{R}^2$.
:::

@fig:intl-ivt draws the roots in the slice of the proof. Over the middle of the slice there are three roots, and a continuous choice must leave the upper branch, which it cannot do.

::: figure fig:intl-ivt {fig=f10-intl-ivt width=0.9}
The curve $3 v - v^3 = \beta$ in the plane with coordinates $\beta$ and $v$, for $\beta \in [-3, 3]$. For $\beta < -2$ the only root is on the upper branch, and for $\beta > 2$ the only root is on the lower branch. A continuous root would have to jump at $\beta = 2$. The program samples the curve, finds the three branches, and checks the values $g(1) = 2$ and $g(2) = -2$.
:::

## The approximate theorem holds

A weaker form has an intuitionistic proof. Here $f \colon R_D \to R_D$ is an arrow, and the letters $\delta$, $\varepsilon$, $p$ and $r$ have the type $Q$. For $x = (\ell, u)$ and $x' = (\ell', u')$, let $x \approx_\delta x'$ be the formula
$$ \exists p \, \exists r \, ( r - p < \delta \wedge p \in \ell \wedge p \in \ell' \wedge r \in u \wedge r \in u' ) , $$
that is, $x$ and $x'$ lie in one rational interval of a length below $\delta$. In $\mathsf{Set}$ this says $\lvert x - x' \rvert < \delta$, and the formula needs no subtraction in $R_D$.

::: proposition prop:intl-approximate-ivt (Approximate intermediate values) {lean="none: this chapter has no Lean ties"}
In a Grothendieck topos, let $f \colon R_D \to R_D$ satisfy $f(0) < 0 < f(1)$ and the uniform continuity
$$ \forall \varepsilon > 0 \; \exists \delta > 0 \; \forall x \, \forall x' \, ( x \approx_\delta x' \Rightarrow f(x) \approx_\varepsilon f(x') ) . $$
Then $\forall \varepsilon > 0 \; \exists x \, ( 0 \leq x \leq 1 \wedge {-\varepsilon} < f(x) < \varepsilon )$ is valid.
:::

::: proof
*Plan.* We divide the interval from $0$ to $1$ into short steps. By induction, either $f$ stays below $\varepsilon / 2$ at all division points, or some step leads from a value below $\varepsilon / 2$ to a value above $0$.

*The induction.* We argue in the language. For $k, n \colon N$ let $x_k = \iota(k / (n + 1))$. Let $P(m)$ be the formula
$$ \forall k \, ( k \leq m \Rightarrow f(x_k) < \varepsilon / 2 ) \, \vee \, \exists k \, ( k + 1 \leq m \wedge f(x_k) < \varepsilon / 2 \wedge 0 < f(x_{k + 1}) ) $$
in the variables $m$, $n$ and $\varepsilon$. Let $S \rightarrowtail N$ be the meaning of $\forall \varepsilon \, \forall n \, (0 < \varepsilon \Rightarrow P(m))$ in the context $m \colon N$. We show that $S$ contains $0$ and is closed under the successor. The laws of $N$ and $Q$ that we use come from @lem:intl-rationals. Here $k + 1$ and $k \leq m$ are $L$ of the addition and the order of $\mathbb{N}$. By @prop:etop-nno-grothendieck, the first is the addition of Chapter 5. The order $\leq_N$ of Chapter 5 is the image of $(k, m) \mapsto (m, k + m)$, and $L$ preserves images. So $\leq_N$ is $L({\leq})$.

$P(0)$ holds: $k \leq 0$ gives $k = 0$, and $f(x_0) < 0 < \varepsilon / 2$. Assume $P(m)$. By @lem:intl-cotransitive for $0 < \varepsilon / 2$, we have $f(x_{m + 1}) < \varepsilon / 2$ or $0 < f(x_{m + 1})$. If the second part of $P(m)$ holds, then it holds for $m + 1$ with the same $k$. Let the first part of $P(m)$ hold. If $f(x_{m + 1}) < \varepsilon / 2$, then the first part holds for $m + 1$, since $k \leq m + 1$ gives $k \leq m$ or $k = m + 1$. If $0 < f(x_{m + 1})$, then the second part holds for $m + 1$ with $k = m$. So $S = N$ by part 1 of @prop:etop-induction.

*The end.* Let $\varepsilon > 0$. Take $\delta > 0$ for $\varepsilon / 2$, and take $n$ with $1 / (n + 1) < \delta$. Then $P(n + 1)$ holds.

If its first part holds, take $x = x_{n + 1} = 1$. Then $0 < f(1) < \varepsilon / 2$, so $-\varepsilon < f(x) < \varepsilon$ by part 4 of @lem:intl-real-order.

If its second part holds, take $x = x_{k + 1}$. As $1 / (n + 1) < \delta$, there are rationals $a < k / (n + 1)$ and $b > (k + 1) / (n + 1)$ with $b - a < \delta$. So $x_k \approx_\delta x_{k + 1}$, and thus $f(x_k) \approx_{\varepsilon / 2} f(x_{k + 1})$. Let $p$ and $r$ be rationals for the last formula. Then $p < f(x_k) < \varepsilon / 2$, so $p < \varepsilon / 2$ by part 3 of @lem:intl-real-order, and $r < p + \varepsilon / 2 < \varepsilon$. So $f(x_{k + 1}) < r < \varepsilon$ and $-\varepsilon < 0 < f(x_{k + 1})$. As $0 \leq (k + 1) / (n + 1) \leq 1$ in $Q$, also $0 \leq x \leq 1$.

Each step is intuitionistic, so @thm:intl-soundness applies.
:::

For the cubic of @prop:intl-ivt the contrast is plain. On a small disk about the origin, $y = 0$ is an approximate root, as $p(0) = b$ lies between $-\varepsilon$ and $\varepsilon$ there. An exact root must vary continuously, and it cannot.

## Three forms of the field axiom

By @thm:intl-dedekind-reals the ring $C_{\mathbb{R}}$ of Section 6.1 is $R_D$ for $\mathsf{Sh}(\mathbb{R})$. So Section 6.1 has computed the three forms of the field axiom for $R_D$. The forms "$x = 0 \vee \mathrm{inv}(x)$" and "$\neg (x = 0) \Rightarrow \mathrm{inv}(x)$" fail, and "$\neg \mathrm{inv}(x) \Rightarrow x = 0$" holds.

The proof of the third form splits into two steps, and the second step has an intuitionistic proof in each Grothendieck topos:
$$ \neg (x < 0) \wedge \neg (0 < x) \vdash_{x \colon R_D} x = 0 . $$
Let $x = (\ell, u)$ and $q < 0$. Pick a rational $r$ with $q < r < 0$. Then locatedness gives $q \in \ell$ or $r \in u$, and $r \in u$ would give $x < 0$. So $q \in \ell$. If $q \in \ell$ and $q \geq 0$, roundedness gives $r > q$ in $\ell$, and then $0 < x$. As $q < 0$ or $q \geq 0$ for each $q$, $\ell = \{ q \mid q < 0 \}$. In the same way $u = \{ r \mid 0 < r \}$, and @prop:intl-comprehension gives $x = 0$.

The first step is that $x < 0$ or $0 < x$ gives an inverse of $x$. In $\mathsf{Sh}(X)$ the inverse is the function $1 / f$ on $\{ f \neq 0 \}$. For other toposes one writes the cut of $1 / x$ by a formula, and we do not check it here [@johnstone2002].

::: pitfall
A counterexample in a topos is not a counterexample in sets. The sentence $\theta$ of @prop:intl-ivt is true in $\mathsf{Set}$, by the usual proof. Its failure in $\mathsf{Sh}(\mathbb{R}^2)$ shows only that no intuitionistic proof of it exists.
:::

::: check chk:intl-analysis
1. In $\mathsf{Sh}(\mathbb{R})$, find $[x < y]$ for $f(t) = t$ and $g(t) = t^2$.
2. In the proof of @prop:intl-ivt, why does the set of $\beta$ with $v(\beta) \geq 1$ contain $-3$?
3. Which step of the usual proof of the intermediate value theorem uses excluded middle?
:::
