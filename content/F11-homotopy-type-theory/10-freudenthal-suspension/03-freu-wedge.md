---
title: Wedge connectivity
---

The codes of @sec:freu-codes need a map of two variables $x_1, x_2 : X$. This map is known only on two axes: where $x_2$ is the base point, and where $x_1$ is the base point. The two axes meet at $(x_0, x_0)$ and form the wedge of $X$ with itself (@fig:freu-wedge). This section shows that such a map extends to all of $X \times X$ when its values are truncated enough.

::: figure fig:freu-wedge {fig=f11-freu-wedge width=0.55}
The product $A \times B$ as a square. The section $f$ is given on the bottom side $A \times \{b_0\}$ and the section $g$ on the left side $\{a_0\} \times B$. The path $p$ joins them at the corner. The section $h$ fills the square.
:::

The next theorem is the **wedge connectivity lemma**. The book of 2013 calls it a lemma [@hottbook2013, Section 8.6], and we keep the name.

::: theorem thm:freu-wedge-connectivity (Wedge connectivity) {lean="none: Lean's types are sets up to the proof irrelevant equality of Prop, so connected types and truncation levels of types have no counterpart there"}
Let $(A, a_0)$ and $(B, b_0)$ be pointed types in $\mathcal{U}_i$, with $A$ $n$-connected and $B$ $m$-connected, where $n, m \ge 0$. Let $P : A \to B \to \mathcal{U}_j$ be a family of $(n + m)$-types. Let
$$ f : \textstyle\prod_{a : A} P(a, b_0) , \qquad g : \textstyle\prod_{b : B} P(a_0, b) , \qquad p : f(a_0) = g(b_0) . $$
Then there are a section $h : \prod_{a : A} \prod_{b : B} P(a, b)$ and two families of paths
$$ H_1 : \textstyle\prod_{a : A} h(a, b_0) = f(a) , \qquad H_2 : \textstyle\prod_{b : B} h(a_0, b) = g(b) , $$
with a path $H_1(a_0)^{-1} \bullet H_2(b_0) = p$. The proof uses the univalence axioms for $\mathcal{U}_i$ and $\mathcal{U}_{i+1}$, and function extensionality for $\mathcal{U}_{\max(i, j)}$.
:::

::: proof
We write $h(a, b)$ for $h(a)(b)$.

Step 1. For $a : A$ let $\mathrm{ev}_a : \left(\prod_{b : B} P(a, b)\right) \to P(a, b_0)$ send $k$ to $k(b_0)$, and put
$$ Q(a) := \textstyle\sum_{k : \prod_{b : B} P(a, b)} \big( k(b_0) = f(a) \big) \equiv \mathrm{fib}_{\mathrm{ev}_a}(f(a)) . $$

Step 2. This step uses the connectivity $m$ of $B$. Apply part 2 of @lem:trnc-precompose to $B$, which is $m$-connected, and to the family $P(a, -)$ of $(n + m)$-types. Its hypothesis $n + m \ge m - 1$ holds since $n \ge 0$. So $\mathrm{ev}_a$ is $(n + m - m - 1)$-truncated, that is, $(n - 1)$-truncated. Each $Q(a)$ is a fiber of $\mathrm{ev}_a$, so it is an $(n - 1)$-type.

Step 3. This step uses the connectivity $n$ of $A$. By @prop:trnc-point-connected the map $\hat a_0 : \mathbf{1} \to A$ is $(n - 1)$-connected. By part 1 of @thm:trnc-connected-induction at level $n - 1$, precomposition with $\hat a_0$ is an equivalence from $\prod_{a : A} Q(a)$ to $\mathbf{1} \to Q(a_0)$. Now $(g, p^{-1})$ is an element of $Q(a_0)$. So there are $\ell : \prod_{a : A} Q(a)$ and a path $\varepsilon : \ell(a_0) = (g, p^{-1})$.

Step 4. Put $h(a) := \mathrm{pr}_1(\ell(a))$ and $H_1(a) := \mathrm{pr}_2(\ell(a))$. By @thm:pths-sigma-paths, $\varepsilon$ gives a path $\varepsilon_1 : h(a_0) = g$ and a path
$$ \varepsilon_2 : \mathrm{transport}^{k \mapsto k(b_0) = f(a_0)}(\varepsilon_1, H_1(a_0)) = p^{-1} . $$
Put $H_2(b) := \mathrm{happly}(\varepsilon_1, b)$.

Step 5. For each path $e : k = k'$ in $\prod_{b} P(a_0, b)$ and each $w : k(b_0) = f(a_0)$ there is a path
$$ \mathrm{transport}^{k \mapsto k(b_0) = f(a_0)}(e, w) = \mathrm{happly}(e, b_0)^{-1} \bullet w . $$
Prove it by induction on $e$: at $\mathrm{refl}$ the left side is $w$ and the right side is $\mathrm{refl} \bullet w$, and $\mathrm{lu}_w$ joins them. With $e := \varepsilon_1$ and $\varepsilon_2$ we get $H_2(b_0)^{-1} \bullet H_1(a_0) = p^{-1}$. Take the inverse of both sides and use the groupoid laws of @sec:pths-concatenation. This gives $H_1(a_0)^{-1} \bullet H_2(b_0) = p$.
:::

The levels fit together as follows. The map $\mathrm{ev}_a$ loses $m + 1$ levels against the family, which leaves $n - 1$. The point $a_0$ is $(n - 1)$-connected as a map. The same proof works for $n, m \ge -1$, since both cited results allow these values.

The theorem gives an $h$ for each choice of $f$, $g$ and $p$, but it does not say that $h$ is unique. @exr:freu-extension-level computes how far it is from unique when the values are truncated less.

::: example ex:freu-commuting-square (Two loops that commute)
Let $Y$ be a type with a point $y_0$ and two loops $\ell_1, \ell_2 : y_0 = y_0$. Put $f := \mathrm{rec}_{S^1}(y_0, \ell_1)$ and $g := \mathrm{rec}_{S^1}(y_0, \ell_2)$, two maps $S^1 \to Y$ with $f(\mathrm{base}) \equiv g(\mathrm{base}) \equiv y_0$. Can we find $h : S^1 \to S^1 \to Y$ that is $f$ on one axis and $g$ on the other?

The circle is $0$-connected. If $Y$ is a set, the theorem with $n = m = 0$ gives such an $h$. If $Y$ is a $1$-type, the theorem does not apply, and here is what one needs. Assume a path $c : \ell_2 \bullet \ell_1 = \ell_1 \bullet \ell_2$. We build $L : \prod_{x : S^1} f(x) = f(x)$ by circle induction, with $L(\mathrm{base}) := \ell_2$. Over $\mathrm{loop}$ we need a path from $\mathrm{transport}^{x \mapsto f(x) = f(x)}(\mathrm{loop}, \ell_2)$ to $\ell_2$. By part 1 of @thm:pths-transport-paths and the path $\mathrm{ap}_f(\mathrm{loop}) = \ell_1$, the transport is equal to $\ell_1^{-1} \bullet \ell_2 \bullet \ell_1$, and $c$ with the groupoid laws turns this into $\ell_2$. Put $h(x) := \mathrm{rec}_{S^1}(f(x), L(x))$.

Point constructors compute by a judgement, so $h(x, \mathrm{base}) \equiv f(x)$ and $h(\mathrm{base}) \equiv \mathrm{rec}_{S^1}(y_0, \ell_2) \equiv g$. So $H_1$, $H_2$ and the path at the corner are all $\mathrm{refl}$. Conversely, @exr:freu-false-bound shows that such an $h$ forces $\ell_1$ and $\ell_2$ to commute. In the figure eight they do not, so there the bound $n + m$ cannot be raised by one.
:::

::: check chk:freu-wedge

1. In the proof, where is the connectivity of $A$ used, and where is that of $B$ used?
2. What is $Q(a_0)$, and which element of it do we extend?
3. For $A := S^2$ and $B := S^3$, of which level can the values of $P$ be?
:::
