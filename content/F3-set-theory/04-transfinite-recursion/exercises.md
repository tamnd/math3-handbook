---
title: Exercises
---

::: exercise exr:tfr-induction-facts {level=1}
Prove each statement by transfinite induction, with the three cases of @prop:tfr-induction-three where they help.

1. Let $F(0) = \emptyset$, $F(\alpha + 1) = F(\alpha) \cup \{F(\alpha)\}$ and $F(\lambda) = \bigcup_{\beta < \lambda} F(\beta)$ for limits $\lambda$. Then $F(\alpha) = \alpha$ for each $\alpha$.
2. Let $g(0) = 1$, $g(\alpha + 1) = g(\alpha) + 1$ and $g(\lambda) = \lambda$ for limits $\lambda$. Compute $g(3)$, $g(\omega)$ and $g(\omega + 2)$. Then show that $g(\alpha) = \alpha + 1$ for each $\alpha < \omega$ and $g(\alpha) = \alpha$ for each $\alpha \ge \omega$.
:::

::: exercise exr:tfr-ranks-small {level=1}
On the set $A = \{1, 2, \dots, 12\}$, let $y \mathrel{R} x$ when $y$ divides $x$ and $y \ne x$.

1. Compute the rank of each element of $A$ with the rule of @sec:tfr-well-founded.
2. Give a longest descending chain from $12$.
3. Show that the rank of $n$ is the number of prime factors of $n$, counted with multiplicity.
:::

::: exercise exr:tfr-which-well-founded {level=1}
Which of these relations are well-founded? For each one that is not, give a nonempty set with no minimal element.

1. $y \mathrel{R} x \iff y > x$, on $\omega$.
2. $y \mathrel{R} x \iff y \subsetneq x$, on the set of the finite subsets of $\omega$.
3. $y \mathrel{R} x \iff y = x + 1$, on $\omega$.
4. $y \mathrel{R} x \iff |y| < |x|$, on the set of the integers, with $|y|$ the absolute value.
5. $\in$ on any set.
6. A finite relation with no cycle $x_0 \mathrel{R} x_1 \mathrel{R} \dots \mathrel{R} x_k \mathrel{R} x_0$, with $k \ge 0$. Prove your answer.
:::

::: exercise exr:tfr-which-extensional {level=1}
Which of these relations are extensional (@def:tfr-extensional)?

1. $<$ on $\omega$.
2. $\in$ on the set $\{\emptyset, \{\emptyset\}, \{\{\emptyset\}\}\}$.
3. $\in$ on the set $\{\{\emptyset\}, \{\{\emptyset\}\}\}$.
4. Proper divisibility on $\{1, 2, 3, 6\}$.
5. Proper divisibility on $\{1, 2, 4, 8\}$.
:::

::: exercise exr:tfr-wf-induction-proof {level=2}
Prove @prop:tfr-well-founded-induction. Then use it to prove: if $R$ is well-founded on $A$ and $F$ and $F'$ are functions on $A$ with $F(x) = G(x, F \restriction \operatorname{pred}_R(x))$ and $F'(x) = G(x, F' \restriction \operatorname{pred}_R(x))$ for each $x$, then $F = F'$.
:::

::: exercise exr:tfr-descending {level=2}
Let $R$ be a relation on a set $A$.

1. Prove that if $R$ is well-founded, there is no sequence $(x_n)_{n \in \omega}$ in $A$ with $x_{n+1} \mathrel{R} x_n$ for each $n$.
2. Suppose that $R$ is not well-founded, and let $X$ be a nonempty subset of $A$ with no minimal element. Build a sequence as in part 1, choosing $x_0$ and then each $x_{n+1}$ from $x_n$. Say which choices the construction makes. Chapter 7 names the principle that allows them, the axiom of dependent choices.
3. Show that for a finite set $A$ no choice principle is needed: $R$ is well-founded exactly when it has no cycle.
:::

::: exercise exr:tfr-iterates {level=2}
Let $f$ and $g$ be normal functions.

1. Prove that $f \circ g$ is normal.
2. Prove that if $f(\alpha) > \alpha$, then the iterates $f^n(\alpha)$ strictly increase, so their supremum is a limit ordinal.
3. For $f(\alpha) = \omega + \alpha$, compute the iterates $f^n(1)$ for $n \le 3$ and their supremum. Compare with $\sup_n f^n(0)$.
4. For $h(\alpha) = \alpha + 1$, compute $\sup_n h^n(0)$. Is it a fixed point of $h$? Which hypothesis of @thm:tfr-fixed-point fails?
:::

::: exercise exr:tfr-hf-ranks {level=2}
Membership on each set is well-founded, so each element of a transitive finite set $T$ has a rank in $(T, \in)$.

1. Show that the rank of $x$ does not depend on the transitive set $T$ that contains $x$.
2. Compute the ranks of $\emptyset$, $\{\emptyset\}$, $\{\{\emptyset\}\}$, $\{\emptyset, \{\emptyset\}\}$ and $\{\{\{\emptyset\}\}\}$.
3. Prove that the rank of the natural number $n$ is $n$.
4. Prove that a hereditarily finite set has rank $n$ exactly when it is in $H_{n+1}$ and not in $H_n$, with the sets $H_n$ of @sec:zfc-hereditarily-finite.
:::

::: exercise exr:tfr-which-normal {level=2}
Which of these class functions are normal? For each one that is not, say which condition of @def:tfr-normal fails.

1. $f(\alpha) = \alpha + 2$.
2. $f(0) = 5$, $f(\alpha + 1) = f(\alpha) + 1$, $f(\lambda) = \sup_{\beta < \lambda} f(\beta)$.
3. $f(0) = 0$, $f(\alpha + 1) = f(\alpha) + 2$, $f(\lambda) = \sup_{\beta < \lambda} f(\beta) + 1$.
4. $f(\alpha) = \sup \{\beta + 1 : \beta < \alpha\}$.
:::

::: exercise exr:tfr-recursion-proof {level=3}
Prove @thm:tfr-recursion-wf. Call a set $D \subseteq A$ closed downward if $y \mathrel{R} x$ and $x \in D$ imply $y \in D$. Call a function $g$ an approximation if its domain is a set $D$ closed downward and $g(x) = G(x, g \restriction \operatorname{pred}_R(x))$ for each $x \in D$.

1. Prove that two approximations agree on the intersection of their domains.
2. For $x \in A$, let $\downarrow x$ be the least set closed downward that contains $x$. Show that it exists, and prove by @prop:tfr-well-founded-induction that each $x$ has an approximation with domain $\downarrow x$.
3. Show that the union of these approximations is the function $F$ of the theorem, and that it is unique.
4. Say where your proof uses replacement.
:::

::: exercise exr:tfr-fixed-point-proof {level=3}
Prove @thm:tfr-fixed-point. Let $f$ be normal and $\beta = \sup_n f^n(\alpha)$.

1. Prove that $f(\beta) = \beta$, in the two cases of the text: the iterates stop at a fixed point, or they strictly increase.
2. Prove that $\alpha \le \beta$, and that each fixed point $\delta \ge \alpha$ has $f^n(\alpha) \le \delta$ for each $n$. Conclude that $\beta$ is the least fixed point $\ge \alpha$.
3. Let $S$ be a nonempty set of fixed points. Prove that $\sup S$ is a fixed point. Treat the case where $S$ has a greatest element separately.
4. Prove that there is a normal function $g$ whose values are the fixed points of $f$, in increasing order.
:::

::: exercise exr:tfr-mostowski-proof {level=3}
Complete the proof of @thm:tfr-mostowski. Let $R$ be well-founded and extensional on $A$, and let $\pi$ and $T$ be as in the proof.

1. Prove that $\pi$ is injective. Use @prop:tfr-well-founded-induction on the set of the $x$ such that $\pi(x) = \pi(y)$ implies $x = y$ for each $y \in A$.
2. Prove that $\pi(y) \in \pi(x)$ implies $y \mathrel{R} x$.
3. Let $T'$ be a transitive set and $\sigma : A \to T'$ a bijection with $y \mathrel{R} x \iff \sigma(y) \in \sigma(x)$. Prove that $\sigma(x) = \{\sigma(y) : y \mathrel{R} x\}$ for each $x$. Conclude that $\sigma = \pi$ and $T' = T$.
:::

::: exercise exr:tfr-collapse-omega {level=3}
1. Compute the Mostowski collapse of $(\omega, <)$. Prove your answer by induction.
2. On $\omega$, let $\prec$ be the order $1 \prec 2 \prec 3 \prec \dots \prec 0$: the usual order on the positive integers, with $0$ after all of them. Compute the collapse of $(\omega, \prec)$, and its image.
3. Let $\omega \times \omega$ carry the lexicographic order. Compute the collapse of the point $(1, 0)$, the point $(1, 3)$ and the point $(2, 0)$.
:::

::: exercise exr:tfr-hartogs {level=4 source=hartogs1915}
This exercise proves Hartogs' theorem with no use of the axiom of choice. Let $X$ be a set.

1. Show that the pairs $(Y, <)$ with $Y \subseteq X$ and $<$ a well-order on $Y$ form a set $W(X)$, by separation from $\mathcal{P}(X) \times \mathcal{P}(X \times X)$.
2. Send each pair in $W(X)$ to its order type, the image of its Mostowski collapse (@ex:tfr-collapse-well-order). Show by replacement that the order types form a set $h(X)$.
3. Show that $h(X)$ is the set of the ordinals $\alpha$ for which there is an injection $\alpha \to X$, that $h(X)$ is an ordinal, and that there is no injection $h(X) \to X$.
4. Suppose that for any two sets $A$ and $B$ there is an injection $A \to B$ or an injection $B \to A$. Prove that each set can be well-ordered.
5. Read the summary of Hartogs' paper of 1915 in the notes. In which system of axioms did he work, and what did his result show about the comparability of sets and the axiom of choice?
:::

::: exercise exr:tfr-cantor-derived {level=4 source=cantor1883}
For a closed set $P$ of real numbers, its derived set $P'$ is the set of its limit points. These are the $x$ such that each open interval around $x$ contains a point of $P$ other than $x$. Define $P^{(0)} = P$, $P^{(\alpha + 1)} = (P^{(\alpha)})'$, and $P^{(\lambda)} = \bigcap_{\beta < \lambda} P^{(\beta)}$ for limits $\lambda$.

1. Compute $P'$ and $P''$ for $P = \{0\} \cup \{1/n : n \ge 1\}$. Show that $P = \{0\} \cup \{1/m + 1/n : m, n \ge 1\}$ is closed, and compute $P'$, $P''$ and $P'''$.
2. Prove that each $P^{(\alpha)}$ is closed, and that $P^{(\beta)} \subseteq P^{(\alpha)}$ for $\alpha \le \beta$.
3. Prove that if $P^{(\alpha + 1)} = P^{(\alpha)}$, then $P^{(\beta)} = P^{(\alpha)}$ for each $\beta \ge \alpha$.
4. Prove that there is a countable ordinal $\alpha$ with $P^{(\alpha + 1)} = P^{(\alpha)}$. Send each $\alpha$ with $P^{(\alpha + 1)} \ne P^{(\alpha)}$ to an interval with rational ends that meets $P^{(\alpha)}$ in exactly one point, and show that the map is injective.
5. Read the notes on Cantor's papers on point sets. Which numbers did Cantor use to index the derived sets, and which theorem about closed sets did the iteration lead to?
:::

::: exercise exr:tfr-collapse-compute {level=2 compute=true}
On $A = \{a, b, c, d, e, f\}$, let $R$ have the pairs
$$ a \mathrel{R} b , \quad b \mathrel{R} c , \quad a \mathrel{R} d , \quad b \mathrel{R} d , \quad a \mathrel{R} e , \quad c \mathrel{R} e , \quad d \mathrel{R} f , \quad e \mathrel{R} f . $$

1. Compute the ranks with @alg:tfr-rank, and check that $R$ is extensional.
2. Compute the collapse $\pi(x)$ of each point as a set, and its Ackermann code with @alg:tfr-collapse.
3. Add a point $g$ with $a \mathrel{R} g$. Is the relation still extensional? Which code does $g$ get?
:::
