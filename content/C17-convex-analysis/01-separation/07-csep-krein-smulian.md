---
title: The theorem of Krein and Šmulian
---

In this section $X$ is a Banach space, and $X^*$ carries the weak-star topology unless we say otherwise. The weak-star topology is not metrizable when $X$ has infinite dimension, and sequences do not describe its closed sets.

## Bounded parts

Let $X = \ell^2$, so that $X^* = \ell^2$ and the weak-star topology is the weak topology. Let $S = \{ \sqrt{n}\, e_n : n \ge 1 \}$. A weakly convergent sequence in $S$ is bounded (@prop:wtop-bounded), so it takes finitely many values, and its limit lies in $S$. But $0 \notin S$ lies in the weak closure of $S$. Take $y_1, \dots, y_m \in \ell^2$ and $\varepsilon > 0$. The series $\sum_n \sum_i \lvert y_{i,n} \rvert^2$ converges and $\sum_n 1/n$ diverges, so some $n$ has $\sum_i \lvert y_{i,n} \rvert^2 < \varepsilon^2 / n$. Then $\lvert \langle \sqrt{n}\, e_n, y_i \rangle \rvert < \varepsilon$ for each $i$.

For $X = \ell^1$ and the half-space $C = \{ f \in \ell^\infty : f_1 \le 1 \}$, each bounded part $C \cap r \overline{B}_{X^*}$ is weak-star closed: it is a weak-star closed half-space cut with a ball that is weak-star compact (@thm:wtop-alaoglu).

For a convex set, closedness in norm is not enough. In $\ell^\infty = (\ell^1)^*$ the subspace $c_0$ is closed in norm. Its intersection with the unit ball is not weak-star closed: the points $(1, \dots, 1, 0, 0, \dots)$ tend weak-star to $(1, 1, 1, \dots) \notin c_0$, since $\langle x, f \rangle$ converges for each $x \in \ell^1$.

The **Krein-Šmulian theorem** below tests closedness on bounded sets. In its proof the compactness of the balls (@thm:wtop-alaoglu) gives finite sets $F_n \subseteq \frac1n \overline{B}_X$ that keep $C \cap n \overline{B}_{X^*}$ away from a point $f_0 \notin C$. A separation in $c_0$ combines their points into one $x \in X$.

::: theorem thm:csep-krein-smulian (Krein-Šmulian theorem) {lean="none: the proof is left to a later pass"}
Let $X$ be a Banach space, and let $C \subseteq X^*$ be convex. If $C \cap r \overline{B}_{X^*}$ is weak-star closed for each $r > 0$, then $C$ is weak-star closed.
:::

::: proof
For a finite set $F \subseteq X$ write $P(F) = \{ f \in X^* : \lvert f(x) \rvert \le 1 \text{ for } x \in F \}$, the polar of N7 (@def:wtop-polar). It is weak-star closed. If $C$ is empty, it is weak-star closed, so let $C \ne \emptyset$ and $f_0 \notin C$. We find a weak-star neighbourhood of $f_0$ that misses $C$.

Step 1: reductions. The set $C - f_0$ satisfies the hypothesis: $(C - f_0) \cap r \overline{B}_{X^*}$ is the translate by $-f_0$ of the intersection of $C \cap (r + \lVert f_0 \rVert) \overline{B}_{X^*}$ with the weak-star closed ball $f_0 + r \overline{B}_{X^*}$. So we can let $f_0 = 0$. A norm convergent sequence of points of $C$ is bounded, so it lies in some $C \cap r \overline{B}_{X^*}$, and its limit is also a weak-star limit. Hence $C$ is closed in norm, and $d = \operatorname{dist}(0, C) > 0$. Multiplication by $2/d$ is a weak-star homeomorphism, so we can also let $C \cap \overline{B}_{X^*} = \emptyset$.

Step 2: finite sets. Let $F_0 = \{ 0 \}$. We choose finite sets $F_n \subseteq \frac1n \overline{B}_X$ for $n \ge 1$ such that, with $G_n = F_0 \cup \dots \cup F_{n-1}$,
$$ P(G_n) \cap C \cap n \overline{B}_{X^*} = \emptyset \qquad (n \ge 1) . $$ {#eq:csep-ks-step}
For $n = 1$ this says $C \cap \overline{B}_{X^*} = \emptyset$, since $P(\{ 0 \}) = X^*$. Let @eq:csep-ks-step hold for $n$. Suppose that each finite $F \subseteq \frac1n \overline{B}_X$ gives a nonempty set
$$ Q_F = P(G_n) \cap P(F) \cap C \cap (n + 1) \overline{B}_{X^*} . $$
Each $Q_F$ is weak-star compact, as a closed subset of the compact ball $(n + 1) \overline{B}_{X^*}$. And $Q_{F_1} \cap Q_{F_2} \supseteq Q_{F_1 \cup F_2}$, so the family has the finite intersection property. So some $f$ lies in all the $Q_F$. Then $\lvert f(x) \rvert \le 1$ for each $x \in \frac1n \overline{B}_X$, so $\lVert f \rVert \le n$, and $f \in P(G_n) \cap C \cap n \overline{B}_{X^*}$. This contradicts @eq:csep-ks-step. So some finite $F_n$ has $Q_{F_n} = \emptyset$, and this is @eq:csep-ks-step for $n + 1$.

Step 3: one sequence. List the points of $F_1, F_2, \dots$ as one sequence $(x_k)$. Then $\lVert x_k \rVert \to 0$, since each $F_n$ is finite. Let $f \in C$, and choose $n \ge \lVert f \rVert$. By @eq:csep-ks-step, $f \notin P(G_n)$, so $\lvert f(x_k) \rvert > 1$ for some $k$. So $T f = (f(x_k))_k$ defines a bounded linear map $T : X^* \to c_0$ with $\lVert T f \rVert_\infty > 1$ for each $f \in C$.

Step 4: separation in $c_0$. The convex set $T(C)$ misses the open unit ball of $c_0$. Part 1 of @thm:csep-separation and $c_0^* = \ell^1$ (@sec:bop-dual) give a nonzero $a \in \ell^1$ and an $\alpha$ with $\sum_k a_k t_k < \alpha \le \sum_k a_k f(x_k)$ for $\lVert t \rVert_\infty < 1$ and $f \in C$. The supremum of the left side over $t$ is $\lVert a \rVert_1$, so after scaling $\lVert a \rVert_1 = 1 \le \alpha$. The series $x = \sum_k a_k x_k$ converges in $X$, since $\sum_k \lvert a_k \rvert \lVert x_k \rVert < \infty$ and $X$ is complete. Then $f(x) = \sum_k a_k f(x_k) \ge 1$ for each $f \in C$. So the weak-star open set $\{ f : f(x) < 1 \}$ contains $0$ and misses $C$.
:::

The proof uses completeness only in step 4, for the series $\sum_k a_k x_k$. The theorem fails for the incomplete space $c_{00}$ with the norm of $\ell^2$ (@exr:csep-ks-fails).

## Sequences and continuous functionals

::: corollary cor:csep-sequential (Sequences suffice for a separable space) {lean="none: no Lean tie is planned"}
Let $X$ be a separable Banach space, and let $C \subseteq X^*$ be convex. If $C$ contains the weak-star limit of each weak-star convergent sequence of points of $C$, then $C$ is weak-star closed.
:::

::: proof
Let $r > 0$. By @prop:wtop-sequential, scaled by $r$, the weak-star topology on $r \overline{B}_{X^*}$ comes from a metric. In a metric space a set is closed when it contains the limits of its convergent sequences. A weak-star convergent sequence of points of $C \cap r \overline{B}_{X^*}$ has its limit in $C$, by hypothesis, and in the weak-star closed ball. So $C \cap r \overline{B}_{X^*}$ is closed in $r \overline{B}_{X^*}$, and hence weak-star closed in $X^*$. Now apply @thm:csep-krein-smulian.
:::

The theorem also decides which linear functionals on $X^*$ come from $X$. Let $\varphi$ be a linear functional on $X^*$ whose restriction to $\overline{B}_{X^*}$ is weak-star continuous. We show that $\varphi(f) = f(x)$ for some $x \in X$.

1. On each ball $r \overline{B}_{X^*}$ the map $f \mapsto \varphi(f) = r \varphi(f/r)$ is weak-star continuous. So the convex set $\ker \varphi \cap r \overline{B}_{X^*}$ is weak-star closed, and @thm:csep-krein-smulian shows that $\ker \varphi$ is weak-star closed.
2. Let $\varphi \ne 0$, and choose $g$ with $\varphi(g) = 1$. The point $g$ has a basic neighbourhood $g + V$ that misses $\ker \varphi$, where $V = \{ f : \lvert f(x_i) \rvert < \varepsilon \text{ for } i \le n \}$. The set $\varphi(V)$ is a symmetric interval that does not contain $-1$, so $\lvert \varphi \rvert < 1$ on $V$. So $\varphi$ is weak-star continuous.
3. By @thm:csep-dual-pair for the dual pair $(X^*, X)$, the functional $\varphi$ is $f \mapsto f(x)$ for some $x \in X$.

::: check chk:csep-krein-smulian
1. Let $X = \ell^1$. Is the set $\{ f \in \ell^\infty : f_n \ge 0 \text{ for each } n \}$ weak-star closed? Use the bounded parts.
2. Where does the proof of @thm:csep-krein-smulian use that the sets $F_n$ are finite?
3. Let $X$ be reflexive. Show that a convex subset of $X^*$ that is closed in norm is weak-star closed.
:::
