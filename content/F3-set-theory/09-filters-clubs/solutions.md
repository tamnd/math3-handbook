---
title: Solutions
---

## Check yourself

::: answer chk:club-filters
1. (a) A filter: it is $\langle \{0, 1\} \rangle$. (b) Not a filter: the even and the odd numbers are infinite, and their intersection is empty. (c) A filter: it is $\langle E \rangle$, where $E$ is the set of the even numbers. (d) A filter, the sets $A$ with $E \setminus A$ finite. Property 4 holds since $E \setminus (A \cap B) = (E \setminus A) \cup (E \setminus B)$. It is nonprincipal: a set $A$ with $\langle A \rangle$ equal to it would lie in each $\omega \setminus \{e\}$ for $e \in E$, so $E \setminus A = E$ would be infinite.
2. The intersection of the two sets is $\{b\}$, so the filter is $\langle \{b\} \rangle = \{\{b\}, \{a, b\}, \{b, c\}, \{a, b, c\}\}$.
3. The sets $A \subseteq \omega_1$ whose complement is countable.
:::

::: answer chk:club-ultrafilters
1. There are three: $\langle \{a\} \rangle = \{\{a\}, \{a, b\}, \{a, c\}, \{a, b, c\}\}$, and $\langle \{b\} \rangle$ and $\langle \{c\} \rangle$ in the same way.
2. (a) and (b) must be in $U$: they are cofinite, and $U$ contains no finite set. (c) and (d) need not be. The primes and the other numbers are both infinite, so some nonprincipal ultrafilter contains the primes and another contains the other numbers.
3. The union of the even numbers and the odd numbers is $\omega$, which is in the Fréchet filter. Neither set is cofinite.
:::

::: answer chk:club-ultrafilter-uses
1. The first limit is $0$, the usual limit. The second is $1$: for $\varepsilon > 0$, the set of the $n$ with $|x_n - 1| < \varepsilon$ contains all the large even numbers, so it contains a set in $U$. For the third sequence, the even $n$ give $1$ when $4 \mid n$ and $-1$ when $n \equiv 2 \pmod 4$. So the limit is $1$ or $-1$, as $U$ contains the multiples of $4$ or not, and the given facts do not decide this.
2. The even numbers form a homogeneous set of colour $0$. A homogeneous set of colour $1$ has at most two elements: of three numbers, two have the same parity, and their sum is even.
3. $[n \mapsto n] > [r]$ for each real $r$, since the set of the $n$ with $n > r$ is cofinite. The class is infinitely large.
:::

::: answer chk:club-clubs
1. (a) A club: it is $0$ together with the countable limit ordinals. (b) Not a club: it is a set of successor ordinals, so it is not closed. (c) A club: a tail. (d) A club: these are the nonzero multiples of $\omega^2$, the range of the normal map $\alpha \mapsto \omega^2 \cdot (1 + \alpha)$.
2. Its supremum is a countable union of countable ordinals, so it is countable by @prop:cho-countable-union, and it is below $\omega_1$.
3. Regularity keeps $\beta_{n+1}$, a supremum of $\lambda < \kappa$ ordinals, below $\kappa$. The condition $\operatorname{cf} \kappa > \omega$ keeps $\alpha = \sup_n \beta_n$ below $\kappa$.
:::

::: answer chk:club-stationary
1. A point $\xi$ is in the diagonal intersection if $\xi > \alpha + 1$ for each $\alpha < \xi$. This holds for $\xi = 0$ and for the limit ordinals. It fails for $\xi = \beta + 1$, with $\alpha = \beta$. So the answer is $\{0\}$ together with the limit ordinals.
2. No. It is disjoint from the club of the countable limit ordinals.
3. A countable set $A$ is bounded by some $\beta < \omega_1$. The tail $C$ above $\beta$ is a club, so $S \cap C$ is stationary, and $S \cap C \subseteq S \setminus A$.
:::

::: answer chk:club-fodor
1. Yes, since $0 < \alpha$ for each $\alpha > 0$. The value $0$ has all the nonzero countable ordinals as arguments, and they form a club, so a stationary set.
2. $\omega \cdot 5 = \omega \cdot 4 + \omega$, so $f(\omega \cdot 5) = 4$. Next, $\omega^2 + \omega = \omega \cdot \omega + \omega$, so $f(\omega^2 + \omega) = \omega$. Finally, $\omega^2 = \omega \cdot \omega$ with $\omega$ a limit, so it is not of the form $\omega \cdot \beta + \omega$, and $f(\omega^2) = 0$.
3. The proof uses that $S$ is stationary to find $\alpha \in S \cap C$ with $\alpha > 0$. It uses that $f$ is regressive to get $\gamma = f(\alpha) < \alpha$, which puts $\alpha$ in $C_\gamma$.
:::

::: answer chk:club-ulam
1. Property 3. The limit ordinals and the successor ordinals are disjoint, and both have uncountable complements, so both have $\mu = 0$. Their union is $\omega_1$ minus $\{0\}$, with $\mu = 1$.
2. The union is the set of the $\beta > 5$. A set $A_{5, n}$ can be empty: if each $f_\beta$ with $\beta > 5$ sends $5$ to $0$, then $A_{5, n} = \emptyset$ for each $n \ge 1$.
3. In the choice of the injections $f_\beta$, one for each $\beta < \omega_1$. The rest of the proof takes least elements.
:::

## Exercises

::: solution exr:club-which-filters
1. A filter: the principal ultrafilter $\langle \{3\} \rangle$.
2. An ideal, the dual of the Fréchet filter. It is not a filter, since it contains $\emptyset$.
3. A filter: the principal filter of the set of the multiples of $10$.
4. Neither. It is not a filter, since $\{0, 1\} \cap \{2, 3\} = \emptyset$. It is not an ideal, since it contains $\omega$.
5. Neither. The sets $\omega \setminus \{0, 1, 2\}$ and $\omega \setminus \{3, 4, 5\}$ are members, and their intersection misses six points. It contains $\omega$, so it is not an ideal.
:::

::: solution exr:club-three-point
1. The ultrafilters are $\langle \{a\} \rangle$, $\langle \{b\} \rangle$ and $\langle \{c\} \rangle$. Each has the four sets that contain its point. The first two contain $\{a, b\}$.
2. $\{a, b\} \cap \{a, c\} = \{a\}$ is not a member, so property 4 fails.
3. $\langle A \rangle$ contains $\{a, b\}$ if and only if $A \subseteq \{a, b\}$. So there are three: $\langle \{a\} \rangle$, $\langle \{b\} \rangle$ and $\langle \{a, b\} \rangle$.
:::

::: solution exr:club-clubs-omega1
1. A club: it is unbounded, and a supremum of ordinals at least $\omega^\omega$ is at least $\omega^\omega$.
2. Not a club. Its members are successors, and $\omega^2$ is the supremum of the members $\omega \cdot n + 1$, so the set is not closed.
3. Not a club. The set contains each $\omega \cdot \beta + \omega$, so it is unbounded. But $\omega^2$ is the supremum of the members $\omega \cdot (n + 1)$, and $\omega^2$ is a limit of limits, so the set is not closed.
4. A club, by @prop:club-fixed-points: these are the fixed points of the normal map $\alpha \mapsto \omega^\alpha$.
5. Not a club. It is closed, but it is bounded by $\omega^2 + 1$.
:::

::: solution exr:club-ultrafilter-char
1. Let $U$ be an ultrafilter. The union of the $A_i$ is $S \in U$, so some $A_i \in U$, by part 3 of @prop:club-ultrafilter-char and induction on $k$. Two disjoint sets are not both in $U$, since their intersection is empty. Conversely, apply the condition to the partition of $S$ into $A$ and $S \setminus A$.
2. Let $A \cup B \in U$. Partition $S$ into $A$, $B \setminus A$ and $S \setminus (A \cup B)$. Exactly one part is in $U$, and it is not the last, whose complement is in $U$. So $A \in U$, or $B \setminus A \in U$ and then $B \in U$.
3. The family $U_A = \{B \cap A : B \in U\}$ is the family of the subsets of $A$ that are in $U$, since $B \cap A \in U$ for $B \in U$. So it contains $A$ and not $\emptyset$, and it is closed under supersets inside $A$ and under intersections. For $C \subseteq A$, either $C \in U$, or $S \setminus C \in U$ and then $A \setminus C = (S \setminus C) \cap A \in U_A$.
:::

::: solution exr:club-finite-principal
1. If $F = \langle A \rangle$, then the intersection of its members is $A$, which is in $F$. Conversely, let $K$ be the intersection, with $K \in F$. Each member contains $K$, and each superset of $K$ is in $F$, so $F = \langle K \rangle$.
2. The sets $A$ such that $E \setminus A$ is finite, where $E$ is the set of the even numbers. It is nonprincipal by @chk:club-filters. It contains $E$, which is not cofinite, so it is not the Fréchet filter. It is not an ultrafilter: it contains neither the multiples of $4$ nor their complement, since $E$ minus either set is infinite.
3. Let $A$ be cofinite. The finite set $S \setminus A$ is not in $U$, by @prop:club-finite-principal. So $A \in U$.
:::

::: solution exr:club-two-clubs
1. The intersection is closed, since both sets are closed. For the bound, let $\beta < \omega_1$. Let $c_0$ be the least element of $C$ above $\beta$, let $d_n$ be the least element of $D$ above $c_n$, and let $c_{n+1}$ be the least element of $C$ above $d_n$. The supremum $\alpha$ of these points is a countable limit ordinal. Both $C \cap \alpha$ and $D \cap \alpha$ are cofinal in $\alpha$, so $\alpha \in C \cap D$.
2. $C' \subseteq C$, since $C$ is closed. Let $\alpha$ be a limit with $\sup (C' \cap \alpha) = \alpha$, and let $\gamma < \alpha$. There is $\delta \in C'$ with $\gamma < \delta < \alpha$, and $C \cap \delta$ is cofinal in $\delta$, so a point of $C$ lies between $\gamma$ and $\delta$. So $C \cap \alpha$ is cofinal in $\alpha$, and $\alpha \in C'$. For the bound, take points $c_0 < c_1 < \dots$ of $C$ above $\beta$. Their supremum is in $C'$.
:::

::: solution exr:club-stationary-unbounded
1. If $S$ is bounded by $\beta$, then the tail $\{\xi : \xi > \beta\}$ is a club disjoint from $S$.
2. Let $C$ be a club in $\omega_2$. For $\xi < \omega_1$, let $c_\xi$ be the least element of $C$ above all $c_\eta$ with $\eta < \xi$. These are fewer than $\aleph_2$ ordinals, so their supremum is below $\omega_2$, and $c_\xi$ exists. Let $\alpha = \sup_{\xi < \omega_1} c_\xi$. Then $\alpha < \omega_2$, since $\omega_2$ is regular, and $\alpha \in C$, since $C$ is closed. The points $c_\xi$ are cofinal in $\alpha$, so $\operatorname{cf} \alpha \le \omega_1$. Suppose that a countable set $X$ is cofinal in $\alpha$. For $x \in X$, let $\xi_x$ be the least $\xi$ with $c_\xi > x$. The countably many $\xi_x$ are bounded by some $\eta < \omega_1$, and then $c_\eta > x$ for each $x \in X$, so $X$ is not cofinal. Hence $\operatorname{cf} \alpha = \omega_1$.
3. The sets $S$ of @prop:club-cof-omega-stationary and $T$ of part 2 are disjoint and stationary. If the club filter contained $S$, then a club would lie inside $S$ and miss $T$. If it contained $\omega_2 \setminus S$, a club would miss $S$. Both are impossible.
:::

::: solution exr:club-ultralimit
1. Let $L = \lim_U x_n$ and $M = \lim_U y_n$. For $\varepsilon > 0$, the set of the $n$ with $|x_n - L| < \varepsilon / 2$ and $|y_n - M| < \varepsilon / 2$ is in $U$, and on it $|x_n + y_n - L - M| < \varepsilon$. For products, let $|x_n| \le B$ for each $n$. Then $|x_n y_n - LM| \le B |y_n - M| + |M| |x_n - L|$, and the same argument works with $\delta$ small enough in place of $\varepsilon / 2$.
2. Suppose that $L > M$, and let $\varepsilon = (L - M)/2$. The set of the $n$ with $x_n > L - \varepsilon$ and $y_n < M + \varepsilon$ is in $U$, so it is not empty. For such $n$, $y_n < x_n$, a contradiction.
3. The set of the $n$ with $|x_n - L| < \varepsilon$ is cofinite, so it is in $U$ by @exr:club-finite-principal. The sequence $(-1)^n$ has limit $1$ along each $U$ that contains the even numbers, and $-1$ along the others. Section 9.2 shows that both kinds exist.
:::

::: solution exr:club-count-filters
1. The program finds $0, 1, 3, 7, 15$ filters and $0, 1, 2, 3, 4$ ultrafilters.
2. Without the test for intersections, the program counts the families that contain $S$, omit $\emptyset$ and are closed under supersets. It finds $0, 1, 4, 18$ and $166$ of them. These are the up-closed families of subsets other than the empty family and $\mathcal{P}(S)$.
3. For $S = \{0, 1\}$ the families are $\{S\}$, $\{S, \{0\}\}$, $\{S, \{1\}\}$ and $\{S, \{0\}, \{1\}\}$. The last is not a filter, since $\{0\} \cap \{1\} = \emptyset$.
:::

::: solution exr:club-ultrafilter-exists
A family $\mathcal{B}$ is in $\mathcal{T}$ if and only if each finite subfamily of $\mathcal{B}$ is in $\mathcal{T}$: the finite intersection property of $F \cup \mathcal{B}$ concerns finitely many members of $\mathcal{B}$ at a time. So $\mathcal{T}$ has finite character. It contains $\emptyset$, since $F$ has the finite intersection property. By Tukey's lemma it has a maximal member $\mathcal{B}$.

Adding $F$ or the intersection of two members of $\mathcal{B}$ or a superset of a member keeps the finite intersection property of $F \cup \mathcal{B}$. By maximality, $\mathcal{B}$ contains $F$ and is closed under intersections and supersets. It contains $S$ and not $\emptyset$, so it is a filter. Let $A \subseteq S$. If $\mathcal{B} \cup \{A\} \notin \mathcal{T}$, then some $B \in \mathcal{B}$ has $B \cap A = \emptyset$, so $B \subseteq S \setminus A$ and $S \setminus A \in \mathcal{B}$. If $\mathcal{B} \cup \{A\} \in \mathcal{T}$, then $A \in \mathcal{B}$ by maximality. So $\mathcal{B}$ is an ultrafilter.
:::

::: solution exr:club-ramsey
1. Let $X_0 = \omega$. Given an infinite $X_k$, let $h_k = \min X_k$. Of the two sets $\{m \in X_k : m > h_k, c(h_k, m) = i\}$ for $i = 0, 1$, at least one is infinite. Let $i_k$ be $0$ if the first is infinite and $1$ if not, and let $X_{k+1}$ be the set for $i_k$. No choice is made. Some colour $i$ equals $i_k$ for infinitely many $k$. Let $H$ be the set of the $h_k$ with $i_k = i$. If $j < k$, then $h_k \in X_k \subseteq X_{j+1}$, so $c(h_j, h_k) = i_j = i$.
2. In the proof of @thm:club-ramsey, the sets $R^0_n, \dots, R^{r-1}_n$ partition a set in $U$, so exactly one is in $U$, by @exr:club-ultrafilter-char. The rest of the proof is the same, with $r$ sets $\{n : f(n) = i\}$.
3. Colour the pair $n < m$ with $0$ if $x_n < x_m$ and with $1$ if $x_n > x_m$. An infinite homogeneous set lists the indices of an increasing or a decreasing subsequence.
:::

::: solution exr:club-fodor
Let $C$ be a club disjoint from $S$, and let $f(\alpha) = \sup (C \cap \alpha)$ for $\alpha \in S$, with $\sup \emptyset = 0$. Then $f(\alpha) \le \alpha$. Suppose that $f(\alpha) = \alpha > 0$. A supremum of ordinals below a successor $\gamma + 1$ is at most $\gamma$, so $\alpha$ is a limit. Then $\alpha \in C$, since $C$ is closed, but $\alpha \in S$. So $f$ is regressive. Let $\gamma < \kappa$, and let $c$ be the least element of $C$ above $\gamma$. If $f(\alpha) = \gamma$, then no point of $C$ lies in $(\gamma, \alpha)$, so $\alpha \le c$. So the set of the $\alpha$ with $f(\alpha) = \gamma$ is bounded by $c + 1$, and it is not stationary by @exr:club-stationary-unbounded.
:::

::: solution exr:club-ulam
Let $U$ be such an ultrafilter on $\lambda^+$. As in the text, $U$ contains no set of size at most $\lambda$, and if a union of at most $\lambda$ sets is in $U$, then one of the sets is. Each $\beta < \lambda^+$ has $|\beta| \le \lambda$. With choice, fix injections $f_\beta : \beta \to \lambda$, and let $A_{\alpha, \nu} = \{\beta : \alpha < \beta, f_\beta(\alpha) = \nu\}$ for $\alpha < \lambda^+$ and $\nu < \lambda$. The sets in a row are disjoint, and the union of a column is $\{\beta : \beta > \alpha\}$, whose complement has size at most $\lambda$. So for each $\alpha$ some $A_{\alpha, \nu}$ is in $U$; let $\nu_\alpha$ be the least such $\nu$. The map $\alpha \mapsto \nu_\alpha$ from $\lambda^+$ to $\lambda$ is not injective. Two indices $\alpha \ne \alpha'$ with $\nu_\alpha = \nu_{\alpha'}$ give two disjoint sets in $U$, a contradiction.
:::

::: solution exr:club-tarski
This is a reading exercise. Write each measure with values $0$ and $1$ as the family of the sets of measure $1$, as in Section 9.7. Then compare the steps of the proof with the steps of the proof of @thm:club-ultrafilter-exists: where a chain of filters appears, and where the union of the chain serves as an upper bound.
:::

::: solution exr:club-fodor-paper
This is a reading exercise. Translate each hypothesis on a set into the language of clubs and of @def:club-stationary. Then find where the proof uses a diagonal intersection, explicitly or in another form, and compare it with @prop:club-diagonal.
:::

::: solution exr:club-ulam-paper
This is a reading exercise. Write the measure as in @thm:club-ulam, and the sets of the matrix as in @eq:club-ulam-matrix. Check which properties of the measure the argument uses: additivity over countably many sets, the values on points, and the values $0$ and $1$.
:::

::: solution exr:club-ramsey-paper
This is a reading exercise. Write the colourings of the paper as functions on $[\omega]^k$, as in Section 9.3. Then compare the construction of the homogeneous set with the proof of @thm:club-ramsey and with the proof without choice of @exr:club-ramsey.
:::
