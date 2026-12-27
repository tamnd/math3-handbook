---
title: Rank is dimension
---

On a strongly minimal set we now have two measures of size: the Morley rank and the dimension. This section proves that they agree, and that the rank can be computed in families. We first show that algebraic entries add no rank.

::: lemma lem:morr-algebraic-rank (Algebraic entries)
Let $b$ and $c$ be tuples in $\mathfrak{M}$ with $c \in \operatorname{acl}(A \cup b)$. Then $\operatorname{MR}(b, c / A) = \operatorname{MR}(b / A)$.
:::

::: proof
Let $\theta(x, y)$ over $A$ hold at $(b, c)$ and say that at most $m$ tuples $y'$ satisfy $\theta(x, y')$. For each formula $\varphi(x) \in \operatorname{tp}(b/A)$ the set of $\varphi(x) \wedge \theta(x, y)$ has finite fibers over a subset of the set of $\varphi$. So its rank is at most $\operatorname{MR}(\varphi)$ by part 6 of @prop:morr-rank-rules, and "$\leq$" follows. For each $\psi(x, y) \in \operatorname{tp}(b, c / A)$ the formula $\exists y \, \psi(x, y)$ is in $\operatorname{tp}(b/A)$, and its rank is at most $\operatorname{MR}(\psi)$ by part 5. So "$\geq$" follows.
:::

::: theorem thm:morr-rank-dimension (Rank is dimension)
Let $D$ be a strongly minimal set in $\mathfrak{M}$ that is defined over $A \subseteq M$, and let $a \in D^n$. Then
$$ \operatorname{MR}(a / A) = \dim(a / A) . $$
In particular $\operatorname{MR}(D^n) = n$ and $\operatorname{MD}(D^n) = 1$. If a definable set $X \subseteq D^n$ is not empty and is defined over $A$, then $\operatorname{MR}(X)$ is the largest $\dim(a/A)$ of a tuple $a$ in $X$, taken in an elementary extension.
:::

::: proof
Neither side changes in an elementary extension. So we assume that $\mathfrak{M}$ is $\kappa$-saturated for some infinite $\kappa > \lvert A \rvert$ (@cor:mtyp-saturated-size). Then independent $k$-tuples over $A \cup F$ exist in $D$ for each $k$ and each finite $F \subseteq M$.

*Step 1: $\operatorname{MR}(a/A) \geq \dim(a/A)$.* Let $k = \dim(a/A)$. We use induction on $k$, for all $A$ and $n$. The case $k = 0$ holds. Let $k \geq 1$. After a change of the order, $a_1 \notin \operatorname{acl}(A)$, and then $\dim(a / A \cup a_1) = k - 1$. Let $X$ be a set over $A$ that contains $a$. For $c \in D$ let $X_c = \{x \in X : x_1 = c\}$. By induction $\operatorname{MR}(X_{a_1}) \geq k - 1$. By @lem:morr-independent-type each $c \in D \setminus \operatorname{acl}(A)$ has the same type over $A$ as $a_1$. So $\operatorname{MR}(X_c) \geq k - 1$ by @prop:morr-rank-invariant. There are infinitely many such $c$, and the sets $X_c$ are disjoint. So $\operatorname{MR}(X) \geq k$.

*Step 2: $\operatorname{MR}(a/A) \leq \dim(a/A)$, and $D^k$ has rank $k$ and degree $1$.* We use induction on $k$. For $k = 0$ the set $D^0$ is one point. Suppose that $\operatorname{MR}(D^j) \leq j$ for all $j < k$. Let $\dim(c/B) = j$ for a tuple $c$ in $D$ and a set $B \supseteq A$, with a basis $c'$ among the entries of $c$. By @lem:morr-algebraic-rank we get $\operatorname{MR}(c / B) = \operatorname{MR}(c' / B) \leq \operatorname{MR}(D^j) \leq j$ if $j < k$. Let $X_0, X_1 \subseteq D^k$ be disjoint definable sets, defined over $B = A \cup F$ with $F$ finite. All independent $k$-tuples over $B$ have the same type over $B$, so one of the two sets, say $X_0$, contains no such tuple. So each tuple in $X_0$ has a type over $B$ of rank at most $k - 1$, and it lies in a set over $B$ of rank at most $k - 1$. Finitely many of these sets cover $X_0$: otherwise the formula of $X_0$ and the negations of all these formulas form a partial type over $B$, and a tuple of $\mathfrak{M}$ would realize it. So $\operatorname{MR}(X_0) \leq k - 1$. So $D^k$ does not contain two disjoint definable sets of rank at least $k$. This gives $\operatorname{MR}(D^k) \leq k$, and with step 1 rank $k$ and degree $1$. The inequality $\operatorname{MR}(c/B) \leq j$ now holds for $j = k$ as well.

*The last statement.* By part 2 of @prop:morr-type-formula, $X$ contains in an extension a tuple $a$ with $\operatorname{MR}(a/A) = \operatorname{MR}(X)$, and no tuple in $X$ has a larger rank over $A$.
:::

::: proposition prop:morr-rank-definable (The rank in families)
Let $D$ be strongly minimal over $A \subseteq M$, and let $\psi(x, y)$ be a formula over $A$ with $x = (x_1, \dots, x_n)$ in $D^n$. For each $k \in \mathbb{N}$ there is a formula $\delta_k(y)$ over $A$ such that in each elementary extension $\mathfrak{N}$ of $\mathfrak{M}$ and for each $b$ in $N$
$$ \mathfrak{N} \models \delta_k(b) \iff \operatorname{MR}(\psi(x, b)) \geq k . $$
:::

::: proof
We use induction on $n$. For $k = 0$ take $\exists x \, \psi$. Let $n = 1$. For $k = 1$ the condition says that $\psi(x, b)$ has infinitely many solutions. By part 3 of @prop:morr-sm-tests this is the same as more than $m$ solutions, for a number $m$ that depends only on $\psi$. For $k \geq 2$ take a false formula.

Let the claim hold for $n$, and let $\psi$ have the variables $x_1, x'$ with $x' = (x_2, \dots, x_{n+1})$. Let $X$ be the set of $\psi(x_1, x', b)$ and $X_c$ its part with $x_1 = c$. For $k \geq 1$ we claim that $\operatorname{MR}(X) \geq k$ if and only if

1. there is a $c$ with $\operatorname{MR}(X_c) \geq k$, or
2. there are infinitely many $c$ with $\operatorname{MR}(X_c) \geq k - 1$.

Each of the two conditions gives $\operatorname{MR}(X) \geq k$, the second one because the sets $X_c$ are disjoint. Conversely let $\operatorname{MR}(X) \geq k$. By @thm:morr-rank-dimension some $a \in X$ in an extension has $\dim(a / A \cup b) \geq k$. If $a_1 \in \operatorname{acl}(A \cup b)$, then $\dim(a / A \cup b \cup a_1) \geq k$, and $c = a_1$ satisfies condition 1. If not, then this dimension is at least $k - 1$. The set $\{c : \operatorname{MR}(X_c) \geq k - 1\}$ is definable over $A \cup b$ by induction, and it contains $a_1$. So it is infinite, which is condition 2.

By induction formulas $\delta'_k(x_1, y)$ and $\delta'_{k-1}(x_1, y)$ express $\operatorname{MR}(X_c) \geq k$ and $\operatorname{MR}(X_c) \geq k - 1$. The case $n = 1$ expresses "infinitely many $c$". So the two conditions are given by a formula in $b$.
:::

The proof is a way to compute: cut the set by its first coordinate, find the ranks of the fibers, and count the fibers of each rank. In other theories the set of the $b$ with $\operatorname{MR}(\psi(x, b)) \geq k$ need not be definable. In @ex:morr-minimal-not-strongly, "the class of $b$ is infinite" is not a first-order condition.

::: corollary cor:morr-transcendence-degree (Rank is transcendence degree)
Let $K$ be an algebraically closed field, $k \subseteq K$ a subfield and $a \in K^n$. Then
$$ \operatorname{MR}(a / k) = \operatorname{trdeg}_k k(a_1, \dots, a_n) . $$
:::

::: proof
The field $K$ is strongly minimal (@ex:morr-sm-examples). By @thm:acfm-closure the set $\operatorname{acl}(k \cup B)$ consists of the elements that are algebraic over the field $k(B)$. So independent over $k$ means algebraically independent over $k$, and a basis of $\{a_1, \dots, a_n\}$ is a transcendence basis of $k(a_1, \dots, a_n)$ over $k$. Now use @thm:morr-rank-dimension.
:::

::: example ex:morr-cubic (A curve over a line)
Let $X = \{(x, y) \in \mathbb{C}^2 : y^2 = x^3 - x\}$. The projection to $x$ is onto $\mathbb{C}$. The fiber over $x$ has two points, except over $x = 0, 1, -1$, where it has one (@fig:morr-fibers). So $\operatorname{MR}(X) = \operatorname{MR}(\mathbb{C}) = 1$ by part 6 of @prop:morr-rank-rules. The second way uses fields: if $(x, y) \in X$ and $x$ is transcendental over $\mathbb{Q}$, then $y$ is algebraic over $\mathbb{Q}(x)$, and the transcendence degree of $\mathbb{Q}(x, y)$ is $1$.

For the plane, two algebraically independent numbers $x, y$ give a point of transcendence degree $2$, and no point has more. So $\operatorname{MR}(\mathbb{C}^2) = 2$, as in @ex:morr-plane.
:::

::: figure fig:morr-fibers {fig=f8-morr-fibers width=0.72}
The real points of $y^2 = x^3 - x$ over the real line. In $\mathbb{C}$ each $x$ has one or two points of the curve above it. The real picture has empty fibers, for example over $x = \frac{1}{2}$, where the two values of $y$ are not real.
:::

For an irreducible closed set $V$ over $k$, the largest transcendence degree of a point is the dimension of $V$ in algebraic geometry. So here Morley's definition finds the dimension of geometry by counting disjoint sets.

::: check chk:morr-rank-dimension

1. Let $D$ be strongly minimal. Find the rank of $\{(x, y, z) \in D^3 : x = y \text{ or } y = z\}$ and its degree.
2. Compute $\operatorname{MR}(a/\mathbb{Q})$ for $a = (\pi, \pi^2, \sqrt{2}) \in \mathbb{C}^3$.
3. Let $X_b = \{(x, y) \in \mathbb{C}^2 : b x = b y^2\}$. For which $b$ is $\operatorname{MR}(X_b) \geq 2$? Follow the two conditions in the proof of @prop:morr-rank-definable.
:::
