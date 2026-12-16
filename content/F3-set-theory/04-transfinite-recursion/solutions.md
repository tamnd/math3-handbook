---
title: Solutions
---

## Check yourself

::: answer chk:tfr-induction
1. $W_a = \emptyset$ only for $a = 0$, the least element. $W_a = \omega$ only for $a = \omega$, the greatest element.
2. Suppose $F(\beta) = \beta$ for each $\beta < \alpha$. Then $F(\alpha) = \bigcup \{\beta + 1 : \beta < \alpha\}$. Each $\beta + 1$ with $\beta < \alpha$ is a subset of $\alpha$, as $\beta \in \alpha$ and $\beta \subseteq \alpha$. Each $\beta \in \alpha$ is in $\beta + 1$. So the union is $\alpha$, and @thm:tfr-induction gives $F(\alpha) = \alpha$ for each $\alpha$.
3. It forms the set $S = \{\beta \in \gamma + 1 : \neg \varphi(\beta)\}$. The counterexamples need not form a set, and a class has no least element that the proof could take from @prop:wo-sup, which is about sets.
:::

::: answer chk:tfr-well-founded
1. The first is not: each $x$ has the predecessor $x + 1$, so $\omega$ has no minimal element. The second is well-founded: the predecessor of $x$ is $x - 1$, and in a nonempty set the least number is minimal.
2. $\operatorname{rk}(0) = 0$, $\operatorname{rk}(1) = \operatorname{rk}(2) = 1$ and $\operatorname{rk}(3) = 2$.
3. The predecessors of $x$ under $\in$ are the $y \in A$ with $y \in x$. As $A$ is transitive, each $y \in x$ is in $A$. So $\operatorname{pred}_\in(x) = x \cap A = x$.
:::

::: answer chk:tfr-recursion
1. $F(\alpha) = \bigcup \{F(\beta) : \beta < \alpha\}$. By induction $F(\alpha) = \emptyset$ for each $\alpha$: the union of a set of empty sets is empty.
2. $F(0) = \{\operatorname{ran} \emptyset\} = \{\emptyset\}$. $F(1) = \{\{F(0)\}\} = \{\{\{\emptyset\}\}\}$. $F(2) = \{\{F(0), F(1)\}\} = \{\{\{\emptyset\}, \{\{\{\emptyset\}\}\}\}\}$.
3. Replacement, applied to the class function $\beta \mapsto (\beta, G(g_\beta))$ on the set $\alpha$. The approximations form a class with one member for each ordinal, so by @thm:wo-burali-forti they are too many for a set.
:::

::: answer chk:tfr-three-cases
1. By @prop:tfr-induction-three. $F(0) = 0$. If $F(\alpha) = \alpha$, then $F(\alpha + 1) = \alpha + 1$. If $F(\beta) = \beta$ for each $\beta < \lambda$, then $F(\lambda) = \sup_{\beta < \lambda} \beta = \lambda$, by part 2 of @prop:wo-three-kinds.
2. $2 + n = n + 2$ for each natural $n$, so $2 + \omega = \sup_n (n + 2) = \omega$. Also $\omega + 2 = (\omega + 1) + 1$, which is above $\omega$. They are not equal.
3. The domain of $g$ is $1 = 0 + 1$, so $G(g) = G_1(g(0)) = G_1(5)$.
:::

::: answer chk:tfr-normal
1. No: at $\omega$, $\sup_n (n + 2) = \omega \ne \omega + 2$. The second map is not normal either: it is strictly increasing, but $f(\omega) = \omega + 1$ while $\sup_n f(n) = \omega$.
2. $f^0(1) = 1$, $f(1) = \omega + 1$, $f^2(1) = \omega \cdot 2 + 1$ and $f^3(1) = \omega \cdot 3 + 1$. The supremum is $\omega^2$, the same as for the iterates of $0$.
3. The supremum of a set of ordinals with no greatest element is not in the set, and it is not a successor $\delta + 1$. Otherwise $\delta$ would lie below some iterate, and that iterate would be $\ge \delta + 1$, the supremum itself. It is not $0$, since the iterates are not all $0$.
:::

::: answer chk:tfr-mostowski
1. Yes: the predecessor sets $\emptyset$, $\{a\}$ and $\{a, b\}$ are distinct. The collapse is $\pi(a) = 0$, $\pi(b) = 1$ and $\pi(c) = 2$.
2. $\pi(a) = \emptyset$, $\pi(b) = \{\emptyset\}$, $\pi(c) = \{\{\emptyset\}\}$ and $\pi(d) = \{\emptyset\}$. It is not injective, as $b$ and $d$ both have the predecessor set $\{a\}$.
3. An element of $\pi(x)$ is $\pi(y)$ for some $y \mathrel{R} x$, and $\pi(y)$ is in the image. This does not use extensionality.
:::

::: answer chk:tfr-lean
1. It is `∀ y, r y x → β`: a function that takes `y` and a proof that `y` is a predecessor of `x`, and gives a value. It stands for $F \restriction \operatorname{pred}_R(x)$.
2. The third case, for a limit `o`. The supremum is over the set `Set.Iio o` of the ordinals below `o`.
3. It is $f^n(a)$, the result of applying `f` to `a` $n$ times. If `f a = a`, all the iterates are `a`, so `Ordinal.nfp f a = a`.
:::

## Exercises

::: solution exr:tfr-induction-facts
1. We use @prop:tfr-induction-three. $F(0) = \emptyset = 0$. If $F(\alpha) = \alpha$, then $F(\alpha + 1) = \alpha \cup \{\alpha\} = \alpha + 1$. If $F(\beta) = \beta$ for each $\beta < \lambda$, then $F(\lambda) = \bigcup_{\beta < \lambda} \beta = \sup \lambda = \lambda$, by part 2 of @prop:wo-three-kinds.
2. $g(3) = 4$, $g(\omega) = \omega$ and $g(\omega + 2) = g(\omega + 1) + 1 = (\omega + 1) + 1 = \omega + 2$. For $\alpha < \omega$, induction on $\omega$ gives $g(n) = n + 1$. For $\alpha \ge \omega$, let $\varphi(\alpha)$ say: if $\alpha \ge \omega$, then $g(\alpha) = \alpha$. It holds at $0$, as $0 < \omega$. At a limit $\lambda$, $g(\lambda) = \lambda$ by the rule. At $\alpha + 1 \ge \omega$, the ordinal $\alpha$ is also $\ge \omega$, since $\alpha + 1$ is not a natural. So $g(\alpha + 1) = g(\alpha) + 1 = \alpha + 1$.
:::

::: solution exr:tfr-ranks-small
1. Rank $0$: $1$. Rank $1$: $2, 3, 5, 7, 11$. Rank $2$: $4, 6, 9, 10$. Rank $3$: $8, 12$.
2. $12, 6, 3, 1$, or $12, 4, 2, 1$, or $12, 6, 2, 1$. Each has length $3$.
3. Write $\Omega(n)$ for the number of prime factors of $n$ with multiplicity. A proper divisor $d$ of $n$ has $\Omega(d) < \Omega(n)$, and $n / p$ is a proper divisor with $\Omega(n / p) = \Omega(n) - 1$ for each prime $p$ that divides $n$. By induction on $R$, $\operatorname{rk}(n) = \max\{\Omega(d) + 1\} = \Omega(n)$ for $n > 1$, and $\operatorname{rk}(1) = 0 = \Omega(1)$.
:::

::: solution exr:tfr-which-well-founded
1. Not well-founded: $\omega$ has no minimal element, as $m + 1 \mathrel{R} m$.
2. Well-founded: in a nonempty set of finite sets, a set with the fewest elements is minimal.
3. Not well-founded: $\omega$ has no minimal element, as $x + 1 \mathrel{R} x$.
4. Well-founded: in a nonempty set of integers, an element of least absolute value is minimal.
5. Well-founded, by @prop:tfr-epsilon-well-founded.
6. Well-founded. Suppose a nonempty $X \subseteq A$ has no minimal element. Take $x_0 \in X$, then $x_1 \in X$ with $x_1 \mathrel{R} x_0$, and so on. These are finitely many choices at each stage, from a finite set, so no choice principle is needed: take the first suitable point in a fixed list of $A$. After $|A| + 1$ steps two points repeat, $x_i = x_j$ with $i < j$, and $x_j \mathrel{R} \dots \mathrel{R} x_i$ is a cycle.
:::

::: solution exr:tfr-which-extensional
1. Yes, as a well-order (@ex:tfr-extensional-examples).
2. Yes. The predecessor sets are $\emptyset$, $\{\emptyset\}$ and $\{\{\emptyset\}\}$. The set is transitive, so this is also part 1 of @ex:tfr-extensional-examples.
3. Yes. The predecessor set of $\{\emptyset\}$ is empty, since $\emptyset$ is not in the set, and that of $\{\{\emptyset\}\}$ is $\{\{\emptyset\}\}$. The set is not transitive, so extensional relations need not live on transitive sets. Its collapse sends $\{\emptyset\}$ to $\emptyset$ and $\{\{\emptyset\}\}$ to $\{\emptyset\}$.
4. No: $2$ and $3$ both have the predecessor set $\{1\}$.
5. Yes: the predecessor sets $\emptyset$, $\{1\}$, $\{1, 2\}$ and $\{1, 2, 4\}$ are distinct.
:::

::: solution exr:tfr-wf-induction-proof
Suppose $X \ne A$. Then $A \setminus X$ is a nonempty subset of $A$, and it has an $R$-minimal element $m$. Each $y \mathrel{R} m$ is not in $A \setminus X$, by minimality, so it is in $X$. Thus $\operatorname{pred}_R(m) \subseteq X$, and the hypothesis gives $m \in X$, a contradiction.

For the second claim, let $X = \{x \in A : F(x) = F'(x)\}$. If $\operatorname{pred}_R(x) \subseteq X$, then $F \restriction \operatorname{pred}_R(x) = F' \restriction \operatorname{pred}_R(x)$, so $F(x) = F'(x)$ and $x \in X$. By the proposition $X = A$.
:::

::: solution exr:tfr-descending
1. The set $\{x_n : n \in \omega\}$ is nonempty. Each of its elements $x_n$ has the element $x_{n+1}$ below it, so it has no minimal element.
2. Choose $x_0 \in X$. Given $x_n \in X$, it is not minimal, so the set $\{y \in X : y \mathrel{R} x_n\}$ is nonempty, and we choose $x_{n+1}$ in it. The construction makes one choice for each $n$, and each choice depends on the one before. The recursion theorem on $\omega$ needs a function that gives $x_{n+1}$ from $x_n$, and nothing in ZF gives one. A choice function on the nonempty subsets of $A$ gives one, and so does the axiom of dependent choices of Chapter 7.
3. See part 6 of @exr:tfr-which-well-founded: in a finite set, take the first suitable point in a fixed list. If $R$ has a cycle, the set of its points has no minimal element.
:::

::: solution exr:tfr-iterates
1. If $\alpha < \beta$, then $g(\alpha) < g(\beta)$ and $f(g(\alpha)) < f(g(\beta))$. Let $\lambda$ be a limit. The values $g(\beta)$ for $\beta < \lambda$ have no greatest element, as $g$ is strictly increasing, so $g(\lambda) = \sup_{\beta < \lambda} g(\beta)$ is a limit. Then $f(g(\lambda)) = \sup_{\gamma < g(\lambda)} f(\gamma)$. Each $\gamma < g(\lambda)$ lies below some $g(\beta)$, so $f(\gamma) < f(g(\beta))$. Hence $f(g(\lambda)) = \sup_{\beta < \lambda} f(g(\beta))$.
2. Since $f(\alpha) > \alpha$ and $f$ is increasing, $f^{n+1}(\alpha) > f^n(\alpha)$ by induction on $n$. A strictly increasing sequence has no greatest term, so its supremum is not a term. As in part 3 of @chk:tfr-normal, it is a limit.
3. $1$, $\omega + 1$, $\omega \cdot 2 + 1$, $\omega \cdot 3 + 1$. Each $\omega \cdot k + 1$ lies between $\omega \cdot k$ and $\omega \cdot (k + 1)$, so the supremum is $\omega^2 = \sup_n f^n(0)$.
4. $h^n(0) = n$, so the supremum is $\omega$. But $h(\omega) = \omega + 1 \ne \omega$. The map $h$ is not continuous, as in @ex:tfr-normal-examples.
:::

::: solution exr:tfr-hf-ranks
1. In a transitive set $T$, the predecessors of $x$ are the elements of $x$ (@chk:tfr-well-founded). So the recursion $\operatorname{rk}(x) = \max\{\operatorname{rk}(y) + 1 : y \in x\}$ uses only $x$ and the elements of its elements, and so on. By induction on $\in$ the value is the same in each $T$.
2. $0$, $1$, $2$, $2$ and $3$.
3. By induction: $\operatorname{rk}(0) = 0$, and $\operatorname{rk}(n + 1) = \max\{\operatorname{rk}(k) + 1 : k \le n\} = n + 1$.
4. By induction on $n$ we show: $x \in H_{n+1}$ exactly when $\operatorname{rk}(x) \le n$. For $n = 0$, $H_1 = \{\emptyset\}$, and $\emptyset$ is the only set of rank $0$. For the step, $x \in H_{n+2}$ means $x \subseteq H_{n+1}$, that is, each element of $x$ has rank at most $n$, that is, $\operatorname{rk}(x) \le n + 1$. So $x$ has rank $n$ exactly when $x \in H_{n+1}$ and $x \notin H_n$.
:::

::: solution exr:tfr-which-normal
1. Not normal: it is strictly increasing, but $f(\omega) = \omega + 2$ and $\sup_n f(n) = \omega$.
2. Normal: it is $\alpha \mapsto 5 + \alpha$ of @ex:tfr-ordinal-sum, by @prop:tfr-recursion-unique.
3. Not normal: it is strictly increasing, but at each limit $f(\lambda)$ is one more than the supremum of the earlier values.
4. Normal: $f(\alpha) = \sup\{\beta + 1 : \beta < \alpha\} = \alpha$ for each $\alpha$, as in @chk:tfr-induction, so $f$ is the identity.
:::

::: solution exr:tfr-recursion-proof
1. Let $g$ and $h$ be approximations with domains $D$ and $E$. The set $D \cap E$ is closed downward. Apply @prop:tfr-well-founded-induction to the relation $R$ on $D \cap E$, which is well-founded, and to the set of the $x$ with $g(x) = h(x)$. If $g$ and $h$ agree on $\operatorname{pred}_R(x) \subseteq D \cap E$, then $g(x) = G(x, g \restriction \operatorname{pred}_R(x)) = G(x, h \restriction \operatorname{pred}_R(x)) = h(x)$.
2. The intersection of all subsets of $A$ that are closed downward and contain $x$ is closed downward and contains $x$. Call it $\downarrow x$; it is $\{x\}$ together with the sets $\downarrow y$ for $y \mathrel{R} x$. Let $X$ be the set of the $x \in A$ that have an approximation with domain $\downarrow x$. Suppose $\operatorname{pred}_R(x) \subseteq X$. For each $y \mathrel{R} x$ let $g_y$ be the approximation on $\downarrow y$, unique by part 1. By replacement the set $\{g_y : y \mathrel{R} x\}$ exists. Its union $h$ is a function by part 1, with domain $\bigcup_{y \mathrel{R} x} \downarrow y$, which is closed downward. Then $g = h \cup \{(x, G(x, h \restriction \operatorname{pred}_R(x)))\}$ is an approximation on $\downarrow x$. So $x \in X$, and $X = A$.
3. By replacement the approximations $g_x$ on $\downarrow x$ for $x \in A$ form a set. Their union $F$ is a function by part 1, with domain $A$. For each $x$, $F$ agrees with $g_x$ on $\downarrow x$, which contains $\operatorname{pred}_R(x)$, so $F(x) = G(x, F \restriction \operatorname{pred}_R(x))$. Uniqueness is @exr:tfr-wf-induction-proof.
4. In part 2, to form the set of the approximations $g_y$, and in part 3, to form the set of the $g_x$. Each step applies a class function, $y \mapsto g_y$, to a set.
:::

::: solution exr:tfr-fixed-point-proof
1. If $f^{n+1}(\alpha) = f^n(\alpha)$ for some $n$, then all later iterates are equal to $f^n(\alpha)$, so $\beta = f^n(\alpha)$, and it is a fixed point. If not, the iterates strictly increase, and $\beta$ is a limit (@exr:tfr-iterates). Each $\gamma < \beta$ has $\gamma < f^n(\alpha)$ for some $n$, so $f(\gamma) < f^{n+1}(\alpha) \le \beta$. Each $f^{n+1}(\alpha) = f(f^n(\alpha))$ is a value at a point below $\beta$. So $\sup_{\gamma < \beta} f(\gamma) = \sup_n f^{n+1}(\alpha) = \beta$, and continuity gives $f(\beta) = \beta$.
2. $\alpha = f^0(\alpha) \le \beta$. Let $\delta \ge \alpha$ be a fixed point. By induction on $n$, $f^n(\alpha) \le \delta$: if $f^n(\alpha) \le \delta$, then $f^{n+1}(\alpha) \le f(\delta) = \delta$, as $f$ is increasing. So $\beta \le \delta$.
3. If $S$ has a greatest element, $\sup S$ is that element, a fixed point. If not, $\mu = \sup S$ is a limit, and $f(\mu) = \sup_{\gamma < \mu} f(\gamma)$. Each $\gamma < \mu$ lies below some $\delta \in S$, so $f(\gamma) < f(\delta) = \delta \le \mu$. So $f(\mu) \le \mu$, and $f(\mu) \ge \mu$ by @ex:tfr-increasing.
4. Define $g$ with three cases: $g(0)$ is the least fixed point, $\sup_n f^n(0)$; $g(\alpha + 1)$ is the least fixed point above $g(\alpha)$, that is, $\sup_n f^n(g(\alpha) + 1)$; and $g(\lambda) = \sup_{\beta < \lambda} g(\beta)$, a fixed point by part 3. Then $g$ is normal. By induction, $g(\alpha)$ is the $\alpha$-th fixed point: each fixed point is $g(\alpha)$ for some $\alpha$, namely the least $\alpha$ with $g(\alpha) \ge$ that fixed point.
:::

::: solution exr:tfr-mostowski-proof
1. Let $X$ be the set of the $x \in A$ such that $\pi(x) = \pi(y)$ implies $x = y$ for each $y \in A$. Suppose $\operatorname{pred}_R(x) \subseteq X$, and let $\pi(x) = \pi(y)$. If $z \mathrel{R} x$, then $\pi(z) \in \pi(x) = \pi(y)$, so $\pi(z) = \pi(w)$ for some $w \mathrel{R} y$. As $z \in X$, $z = w$, so $z \mathrel{R} y$. In the other direction, if $w \mathrel{R} y$, then $\pi(w) \in \pi(x)$, so $\pi(w) = \pi(z)$ for some $z \mathrel{R} x$, and $z = w$ as $z \in X$. So $x$ and $y$ have the same predecessors, and $x = y$ as $R$ is extensional. Thus $x \in X$, and $X = A$.
2. If $\pi(y) \in \pi(x)$, then $\pi(y) = \pi(z)$ for some $z \mathrel{R} x$. By part 1, $y = z$, so $y \mathrel{R} x$.
3. Let $x \in A$. Each element of $\sigma(x)$ is in $T'$, as $T'$ is transitive, so it is $\sigma(y)$ for some $y$, and then $y \mathrel{R} x$. Conversely, $y \mathrel{R} x$ gives $\sigma(y) \in \sigma(x)$. So $\sigma(x) = \{\sigma(y) : y \mathrel{R} x\}$. This is the recursion that defines $\pi$, so $\sigma = \pi$ by the uniqueness in @thm:tfr-recursion-wf, and $T' = \sigma[A] = \pi[A] = T$.
:::

::: solution exr:tfr-collapse-omega
1. $\pi(n) = n$ for each $n$, and the image is $\omega$. By induction: $\pi(n) = \{\pi(m) : m < n\} = \{m : m < n\} = n$.
2. $\pi(n) = n - 1$ for $n \ge 1$, by induction as in part 1. Then $\pi(0) = \{\pi(n) : n \ge 1\} = \omega$. The image is $\omega \cup \{\omega\} = \omega + 1$.
3. $\pi(0, k) = k$ by part 1. Then $\pi(1, 0) = \{\pi(0, k) : k \in \omega\} = \omega$, and $\pi(1, n) = \omega + n$ by induction on $n$, so $\pi(1, 3) = \omega + 3$. Finally $\pi(2, 0) = \omega \cup \{\omega + n : n \in \omega\} = \omega \cdot 2$, the least limit above $\omega$.
:::

::: solution exr:tfr-hartogs
1. A well-order $<$ on $Y \subseteq X$ is a subset of $Y \times Y \subseteq X \times X$. So $(Y, <) \in \mathcal{P}(X) \times \mathcal{P}(X \times X)$, and separation with the formula "$<$ is a well-order on $Y$" gives $W(X)$.
2. The order type of $(Y, <)$ is the image of its collapse, which @thm:tfr-mostowski defines from $(Y, <)$ by a formula. So it is a class function on $W(X)$, and replacement gives the set $h(X)$ of its values.
3. If $(Y, <) \in W(X)$ has order type $\alpha$, the inverse of the collapse is a bijection from $\alpha$ onto $Y$, an injection $\alpha \to X$. Conversely, an injection $f : \alpha \to X$ carries the order of $\alpha$ to a well-order of its image, with order type $\alpha$. If $\beta < \alpha$ and $\alpha \in h(X)$, then $f \restriction \beta$ shows $\beta \in h(X)$. So $h(X)$ is a transitive set of ordinals, and an ordinal by @prop:wo-sup. If there were an injection $h(X) \to X$, then $h(X) \in h(X)$, which no ordinal satisfies.
4. Let $X$ be a set. There is no injection $h(X) \to X$, so by the hypothesis there is an injection $f : X \to h(X)$. Then $x \prec y \iff f(x) < f(y)$ is a well-order on $X$, since $f[X]$ is a set of ordinals.
5. Hartogs worked in Zermelo's system of axioms without the axiom of choice. For each set he gave a well-ordered set that cannot be mapped injectively into it. So the comparability of any two sets implies the well-ordering theorem, and with it the axiom of choice. Kanamori [@kanamori2012] reports that Hessenberg told him how to render well-orders through systems of final segments, which avoids the ordinals of von Neumann, not yet defined in 1915. Chapter 6 uses $h(X)$ to build the initial ordinals.
:::

::: solution exr:tfr-cantor-derived
1. $P' = \{0\}$, since each interval around $0$ contains points $1/n$, and each $1/n$ has an interval around it with no other point of $P$. $P'' = \emptyset$, as a single point has no limit points. For the second set, a sequence of points $1/m + 1/n$ with $m$ and $n$ bounded takes finitely many values. Otherwise one of $m$ and $n$ grows along a subsequence, and the limit is some $1/k$ or $0$. Each $1/k = 1/(2k) + 1/(2k)$ is in $P$, so $P$ is closed, and $P' = \{0\} \cup \{1/k : k \ge 1\}$. Then $P'' = \{0\}$ and $P''' = \emptyset$.
2. A derived set is always closed, and an intersection of closed sets is closed. So each $P^{(\alpha)}$ is closed, by induction. The derived set of a closed set $Q$ is a subset of $Q$, so $P^{(\alpha + 1)} \subseteq P^{(\alpha)}$. By induction on $\beta$, $P^{(\beta)} \subseteq P^{(\alpha)}$ for $\alpha \le \beta$: the successor step uses the last remark, and at a limit $\beta$ the set $P^{(\beta)}$ is an intersection that includes $P^{(\alpha)}$ among its terms.
3. By induction on $\beta \ge \alpha$. If $P^{(\beta)} = P^{(\alpha)}$, then $P^{(\beta + 1)} = (P^{(\alpha)})' = P^{(\alpha)}$. At a limit $\lambda > \alpha$, the sets $P^{(\beta)}$ with $\alpha \le \beta < \lambda$ are all equal to $P^{(\alpha)}$, and the earlier ones contain it by part 2. So the intersection is $P^{(\alpha)}$.
4. Fix a list $I_0, I_1, \dots$ of the open intervals with rational ends. Let $P^{(\alpha + 1)} \ne P^{(\alpha)}$. As $P^{(\alpha + 1)} \subseteq P^{(\alpha)}$, the set $P^{(\alpha)}$ has a point $x$ that is not a limit point of it, and some $I_k$ meets $P^{(\alpha)}$ in exactly $\{x\}$. Send $\alpha$ to the least such $k$. If $\alpha < \beta$ both go to the same $k$, then $I_k \cap P^{(\beta)} \subseteq I_k \cap P^{(\alpha)} = \{x\}$, so $x \in P^{(\beta)} \subseteq P^{(\alpha + 1)}$, a contradiction. So the $\alpha$ with $P^{(\alpha + 1)} \ne P^{(\alpha)}$ form a countable set. By part 3 they form an initial segment of the ordinals, a countable ordinal $\alpha^*$, and $P^{(\alpha^* + 1)} = P^{(\alpha^*)}$.
5. Cantor defined the derived sets $P^{(n)}$ in 1872, in his paper on trigonometric series [@cantor1872]. To go past all of them, he needed indices beyond the natural numbers, and the fifth part of his series [@cantor1883] introduced the transfinite numbers. The same paper names the perfect sets, those with $P' = P$, and states a first form of the theorem that a closed set is the union of a perfect set and a countable set. Part 4 is the heart of that theorem: $P^{(\alpha^*)}$ is perfect, and the points removed on the way form a countable set.
:::

::: solution exr:tfr-collapse-compute
1. The ranks are $a: 0$, $b: 1$, $c: 2$, $d: 2$, $e: 3$ and $f: 4$. The predecessor sets $\emptyset$, $\{a\}$, $\{b\}$, $\{a, b\}$, $\{a, c\}$ and $\{d, e\}$ are distinct, so $R$ is extensional.
2. $\pi(a) = \emptyset$ with code $0$; $\pi(b) = \{\emptyset\}$ with code $1$; $\pi(c) = \{\{\emptyset\}\}$ with code $2$; $\pi(d) = \{\emptyset, \{\emptyset\}\}$ with code $3$; $\pi(e) = \{\emptyset, \{\{\emptyset\}\}\}$ with code $2^0 + 2^2 = 5$; $\pi(f) = \{\pi(d), \pi(e)\}$ with code $2^3 + 2^5 = 40$.
3. No: $g$ has the predecessor set $\{a\}$, the same as $b$. The point $g$ gets the code $1$, the code of $b$, so the collapse is not injective.
:::
