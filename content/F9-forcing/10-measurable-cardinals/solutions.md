---
title: Solutions
---

## Check yourself

::: answer chk:msbl-opening
1. Let $m'(B) = m(f^{-1}(B))$ for $B \subseteq T$. Preimages respect disjoint unions, so property 3 is true. Property 2 is the hypothesis on $f$, and $m'(T) = m(S) = 1$.
2. It fails at the first step: $A_n \in U$ means $5 > n$, so $A_n \notin U$ for $n \ge 5$. In fact this $U$ is closed under all intersections. Two functions are equal on a set in $U$ if and only if they have the same value at $5$. Since $f_n(5) = \max(5 - n, 0)$, the functions $f_n$ with $n \ge 5$ are equal on such a set.
3. If not, then each set $S \setminus g^{-1}(\{n\})$ is in $U$. Their intersection is empty, and it would be in $U$ too.
:::

::: answer chk:msbl-measurable
1. Yes. Each intersection of sets that contain $0$ contains $0$. So without the word "nonprincipal" each uncountable cardinal would be measurable.
2. At least one $B_n$ is large, since countably many sets of measure $0$ have a union of measure $0$. If the sets are pairwise disjoint, then exactly one is large. If not, many can be large.
3. For each $\xi < \kappa$ the set $\kappa \setminus \{\xi\}$ is in $U$. These are $\kappa < \kappa^+$ sets, and their intersection is empty.
4. It does not fail. We have $2^\omega \ge \omega_1$, and the intersection of the $\omega$ sets $A_\alpha$ is large, since $U$ is $\aleph_1$-complete. So there is no nonprincipal $\aleph_1$-complete ultrafilter on $\omega_1$. This is a second proof of @thm:club-ulam.
:::

::: answer chk:msbl-normal
1. Preimages under $f$ respect intersections, so $D$ is $\kappa$-complete. Each $f^{-1}(\{\gamma\})$ has at most one element, so $D$ is nonprincipal. The set of the successor ordinals is in $D$. Let $g(\alpha + 1) = \alpha$, and $g(\xi) = 0$ for the other $\xi$. Then $g(\xi) < \xi$ on a set in $D$. But $g$ takes each value $\gamma$ at only one successor, so it is constant on no set in $D$.
2. The identity on a large set. If $g <_U \mathrm{id}$, then $g$ is constant on a large set, so $g \notin \mathcal{F}$. So the identity is a least function in $\mathcal{F}$. If $h$ is another one, then neither $h <_U \mathrm{id}$ nor $\mathrm{id} <_U h$ is true, and so $h =_U \mathrm{id}$.
3. At the start: $\omega_1$ is not measurable, so there is no normal ultrafilter on it. We can still choose for each $\alpha$ an uncountable set $H_\alpha$ with one color. But the diagonal intersection of uncountable sets can be $\{0\}$.
4. Infinitely many colors are possible, if there are fewer than $\kappa$. With $\kappa$ colors the theorem is false. There are only $\kappa$ pairs, so we can give a different color to each pair. Then no set with three points is homogeneous.
:::

::: answer chk:msbl-ultrapower
1. The element $[c_\emptyset]$. Its class for $=_U$ consists of all $f$ with $\{s : f(s) = \emptyset\} \in U$. Outside a large set such an $f$ can have any values.
2. The formula "$z = \{x, y\}$" is true for $f(s), a(s), b(s)$ at each $s$. By @thm:msbl-los it is true in $M$ for $[f], [a], [b]$. Since $M$ is transitive, it is then true in $\mathbf{V}$.
3. In the step for $\neg \varphi$. For a filter $A \notin U$ does not imply $S \setminus A \in U$.
4. The sequence $([f_n])_{n \in \omega}$ exists in $\mathbf{V}$. The sentence says only that no *element of the ultrapower* satisfies the definition of such a sequence. So no element of $\operatorname{Ult}(\mathbf{V}, U)$ represents this one.
:::

::: answer chk:msbl-embedding
1. For $\alpha < \kappa$ we have $\alpha = j(\alpha)$, and $j(\alpha) \in j(X)$ if and only if $\alpha \in X$. If $X \subseteq \beta < \kappa$, then $j(X) \subseteq j(\beta) = \beta$. So $j(X) = X$.
2. Since $\kappa = [\mathrm{id}]$, the function $\xi \mapsto \xi + 1$ represents $\kappa + 1$, and $\xi \mapsto 2^{|\xi|}$ represents $(2^\kappa)^M$. This is @thm:msbl-los for the definitions of these ordinals.
3. No. The supremum of the $j(\alpha) = \alpha$ is $\kappa$, and $\kappa < j(\kappa)$.
4. No. The numbers and $\omega$ have $\Delta_0$ definitions, so $j(n) = n$ and $j(\omega) = \omega$. So $\kappa > \omega$, and by part 2 of @thm:msbl-embedding $\kappa$ is measurable. Then it is inaccessible, and $\omega_1$ is not.
:::

::: answer chk:msbl-scott
1. At the end. We still get $M = \mathbf{V}$, and $\kappa$ and $j(\kappa)$ are both measurable. But two different measurable cardinals are no contradiction. For any $\kappa$ we can use $U \notin M$ instead.
2. Yes, for example $N = \mathbf{L}$. The other way round is possible too, if measurable cardinals are consistent. Let $\kappa$ be measurable in $N = \mathbf{L}[U]$ (@exr:msbl-l-of-u), and let $\mathbf{V} = N[G]$, where $G$ makes $\kappa$ countable. Then $\mathbf{V} = \mathbf{L}[A]$ for a set $A$ that codes $U \cap N$ and $G$. A measurable $\mu$ in $\mathbf{V}$ is above $\kappa$, so $A \in V_\mu$. This contradicts @ex:msbl-l-of-real.
3. Exactly the ones with a principal $U$. By @thm:msbl-ultrapower-wf the ultrafilter $U$ must be countably complete. A nonprincipal one would give a measurable cardinal by @prop:msbl-least.
:::

::: answer chk:msbl-reals-of-l
1. A countable $X$ has a collapse $L_\beta$ with a countable $\beta$. The last step of the proof writes each $x \in P$ as $\pi(y)$, and for this the collapse must be all of $L_\kappa$. So we need $|X| = \kappa$.
2. No. The collapse of $B$ is $L_\kappa$, so $B$ contains $\kappa$ ordinals. In the proof there would be $\kappa$ colors, and @thm:msbl-rowbottom needs fewer.
3. Yes. By @thm:msbl-silver it is inaccessible in $\mathbf{L}$. The sequence $\aleph_0, \aleph_1, \aleph_2, \dots$ of $\mathbf{V}$ is cofinal in it, and this sequence is not an element of $\mathbf{L}$.
:::

::: answer chk:msbl-hierarchy
1. This poset has $\kappa$ elements. So $\kappa$ is a union of $\kappa$ sets $A^0_r \cup A^1_r$, and all of them can have measure $0$. In fact $\kappa$ is countable in $M[G]$.
2. First force CH with the poset for theory 1 in @cor:msbl-ch. In the new model $\kappa$ is measurable and $\aleph_n^{\aleph_0} = \aleph_n$ for $n \ge 1$. Then force with $\operatorname{Fn}(\omega_n \times \omega, 2)$, which has $\aleph_n < \kappa$ elements. By @thm:cnch-continuum we get $2^{\aleph_0} = \aleph_n$, and $\kappa$ is still measurable.
3. Let $j : \mathbf{V} \to M$ with $V_{\kappa + 2} \subseteq M$, and let $U$ be a nonprincipal $\kappa$-complete ultrafilter on $\kappa$. Then $U \in V_{\kappa + 2}$, so $U \in M$ and $\kappa$ is measurable in $M$. So "there is a measurable cardinal below $j(\kappa)$" is true in $M$. By elementarity there is one below $\kappa$.
4. For $\lambda = \kappa$ it satisfies both conditions, by @prop:msbl-closure. For $\lambda = \kappa^+$ it does not. Suppose that the sequence of the $j(\alpha)$ for $\alpha < \kappa^+$ is in $M$. It is cofinal in $j(\kappa^+)$, since a function from $\kappa$ to $\kappa^+$ is bounded. So $j(\kappa^+)$ has a cofinality of at most $\kappa^+ < j(\kappa^+)$ in $M$. But $j(\kappa^+)$ is regular in $M$.
:::

::: answer chk:msbl-computing
1. For $a = 1$ red has $2, 4, 6, 8$ and blue has $3, 5, 7$, so $H_1 = \{2, 4, 6, 8\}$. From there all pairs are blue. The list is $1$ (red), $2$, $4$, $6$ (blue), $8$ (free), and the result is $\{2, 4, 6, 8\}$. It is as large as possible: a blue set has only even or only odd numbers. A red set has at most one even and one odd number.
2. The sizes are $100, 33, 11, 4, 1, 0$. So $t(100) = 5$ and $h(100) = 1 + \lceil 4 / 3 \rceil = 3$.
3. It gives $t(6) = 3$ and $h(6) = 2$, so only two points. The bound is weaker than the truth.
:::

## Exercises

::: solution exr:msbl-principal
If all sets $A_i$ contain $a$, then $\bigcap_i A_i$ contains $a$, for any number of sets. Conversely let $\mu > 2^{|S|}$. Then the intersection $A$ of *all* sets in $U$ is in $U$, so it has an element $a$. The set $S \setminus \{a\}$ does not contain $A$, so it is not in $U$. Hence $\{a\} \in U$, and $U$ is principal.
:::

::: solution exr:msbl-small-unions
A set $N$ has measure $0$ if and only if $S \setminus N \in U$. By De Morgan's law $S \setminus \bigcup_i N_i = \bigcap_i (S \setminus N_i)$. So the statement on unions of the sets $N_i$ is the statement on intersections of their complements.

Let $S$ be cut into fewer than $\mu$ parts. If all of them had measure $0$, then $S$ would have measure $0$. So one part is large. Two large parts would have the intersection $\emptyset \in U$.
:::

::: solution exr:msbl-omega
There is a nonprincipal ultrafilter on $\omega$ (@thm:club-ultrafilter-exists), and each ultrafilter is closed under intersections of fewer than $\omega$ sets. So only "uncountable" fails. Both parts of the proof are true for $\omega$: a finite union of finite sets is finite, and $2^n < \omega$ for $n < \omega$.

There is no such ultrafilter. Let $f(n) = n - 1$ for $n > 0$ and $f(0) = 0$. Then $f(n) < n$ on a large set. But $f$ takes each value at most twice, and finite sets have measure $0$.
:::

::: solution exr:msbl-not-moved
The function $f$ cuts $\kappa$ into at most $\omega_5 < \kappa$ parts. So it has a constant value $\beta$ on a large set, and $[f] = [c_\beta] = j(\beta) = \beta$. By @prop:msbl-identity $j(\omega) = \omega$ and $j(\omega_5) = \omega_5$. By elementarity $j(\{3, \omega\}) = \{j(3), j(\omega)\} = \{3, \omega\}$. Also by elementarity $j(\kappa + \alpha) = j(\kappa) + j(\alpha)$, and $j(\alpha) = \alpha$.
:::

::: solution exr:msbl-small-sets
Each set $\{a\}$ has measure $0$, since $U$ is nonprincipal. The set $A$ is a union of $|A| < \kappa$ sets of this kind. So it has measure $0$ by @exr:msbl-small-unions.

For the example take a nonprincipal $\kappa$-complete ultrafilter $D$ on $\kappa$, and let $U = \{A \subseteq \kappa^+ : A \cap \kappa \in D\}$. This is the image of $D$ under the inclusion of $\kappa$ in $\kappa^+$. So it is $\kappa$-complete and nonprincipal, and $\kappa$ itself is a large set in it.
:::

::: solution exr:msbl-club
Let $f(\xi) = \sup(C \cap \xi)$, with $\sup \emptyset = 0$. Let $\xi \notin C$ and $\xi > 0$. Then $f(\xi) < \xi$, since $C$ is closed. Suppose that $C \notin U$. Then $f(\xi) < \xi$ on a large set $A$ that is disjoint from $C$. So $f$ has a constant value $\gamma$ on a large $B \subseteq A$. Let $\delta$ be an element of $C$ above $\gamma$. For $\xi > \delta$ we have $f(\xi) \ge \delta > \gamma$, so $B \subseteq \delta + 1$. This set has fewer than $\kappa$ elements, a contradiction.

With the embedding: $j(C)$ is closed in $j(\kappa)$, by elementarity. We have $j(C) \cap \kappa = C$, and this is unbounded in $\kappa$. So $\kappa \in j(C)$. Since $U$ is normal, $\kappa = [\mathrm{id}]$, and part 3 of @prop:msbl-identity gives $C \in U$.
:::

::: solution exr:msbl-regular-cardinals
An ordinal $\alpha > 0$ is an infinite regular cardinal if and only if $\operatorname{cf} \alpha = \alpha$ and $\alpha > 1$. Suppose that the claim is false. Then $\operatorname{cf} \alpha < \alpha$ on a large set. So there are a $\gamma < \kappa$ and a large $A$ with $\operatorname{cf} \alpha = \gamma$ for all $\alpha \in A$.

For $\alpha \in A$ choose $c_\alpha : \gamma \to \alpha$ such that $\alpha$ is the least ordinal above all $c_\alpha(\delta)$. For each $\delta < \gamma$ the map $\alpha \mapsto c_\alpha(\delta)$ is below the identity on $A$. So it has a constant value $e(\delta)$ on a large set $A_\delta \subseteq A$. The intersection of the $\gamma < \kappa$ sets $A_\delta$ is large. But each $\alpha$ in it is the least ordinal above all $e(\delta)$. So it has at most one element, a contradiction.
:::

::: solution exr:msbl-gch
Let $U$ be a normal ultrafilter on $\kappa$ such that $2^\alpha = \alpha^+$ on a set in $U$. If the equation is true for each infinite cardinal $\alpha < \kappa$, then each normal ultrafilter has this property, since the infinite cardinals below $\kappa$ form a set in it by @prop:msbl-many-inaccessibles. By @thm:msbl-los the sentence $2^\kappa = \kappa^+$ is true in $M$, since $\kappa = [\mathrm{id}]$. So in $M$ there is a bijection from $\mathcal{P}(\kappa)$ to $(\kappa^+)^M$. By @prop:msbl-closure $M$ contains all subsets of $\kappa$. The cardinal $\kappa^+$ of $\mathbf{V}$ is a cardinal in $M$ too, so $(\kappa^+)^M \le \kappa^+$. Hence $2^\kappa \le \kappa^+$ in $\mathbf{V}$.
:::

::: solution exr:msbl-v-kappa
By part 3 of @lem:msbl-critical each $x \in V_\kappa$ satisfies $x = j(x) \in M$. Rank is absolute, so $V_\kappa = (V_\kappa)^M \in M$. Let $X \subseteq V_\kappa$. For $x \in V_\kappa$ we have $x \in X$ if and only if $x = j(x) \in j(X)$. So $X = j(X) \cap V_\kappa$, and this set is in $M$. Hence $V_{\kappa + 1} \subseteq M$.

The ultrafilter $U$ is a set of subsets of $\kappa$, so $U \in V_{\kappa + 2}$. By part 3 of @prop:msbl-closure $U \notin M$.
:::

::: solution exr:msbl-principal-ult
We have $f =_U g$ if and only if $f(a) = g(a)$, and $f \in_U g$ if and only if $f(a) \in g(a)$. So $[f] \mapsto f(a)$ is well defined and injective, and it respects the relations in both directions. Each set $x$ is the value of $c_x$ at $a$. So the map is an isomorphism onto the transitive class $\mathbf{V}$. By the uniqueness in @thm:msbl-ultrapower-wf it is the collapse. So $M = \mathbf{V}$ and $j(x) = c_x(a) = x$.
:::

::: solution exr:msbl-limits
Let $U$ be normal. By the proof of @prop:msbl-many-inaccessibles each inaccessible cardinal of $\mathbf{V}$ is inaccessible in $M$. There are $\kappa$ of them below $\kappa$. So "$\kappa$ is an inaccessible limit of inaccessible cardinals" is true in $M$. Since $\kappa = [\mathrm{id}]$, the set $A$ of the $\alpha < \kappa$ with this property is in $U$. So it has $\kappa$ elements.

Each $\alpha \in A$ has the same property in $M$, and $A$ is unbounded in $\kappa$. So $\kappa$ is in $M$ an inaccessible limit of cardinals of the new kind. As before, a large set of $\alpha < \kappa$ has this property.
:::

::: solution exr:msbl-tree-property
Since $T$ has $\kappa$ levels with fewer than $\kappa$ nodes each, $|T| = \kappa$. So there is a nonprincipal $\kappa$-complete ultrafilter $U$ on the set $T$. Let $\alpha < \kappa$. The nodes of the levels up to $\alpha$ form a set of fewer than $\kappa$ elements, since $\kappa$ is regular. So the set of the nodes above the level $\alpha$ is large. Each of them is above exactly one node of the level $\alpha$. This cuts a large set into fewer than $\kappa$ parts. So there is exactly one $x_\alpha$ in the level $\alpha$ such that $B_\alpha = \{y \in T : x_\alpha < y\}$ is large.

Let $\alpha < \beta$. The set $B_\alpha \cap B_\beta$ is large, so it has an element $y$. The nodes below $y$ are linearly ordered, and $x_\alpha$ and $x_\beta$ are two of them. So $x_\alpha < x_\beta$. Hence the nodes $x_\alpha$ form a branch that meets each level.
:::

::: solution exr:msbl-iterate
1. The statement is "$U$ is a nonprincipal $\kappa$-complete ultrafilter on $\kappa$", and we apply $j$ to it. So @prop:msbl-identity in $M$ says $\operatorname{crit}(k) = j(\kappa)$.
2. In $\mathbf{V}$ the set $j(x)$ is the value of a formula $\chi(U, x)$: "the element $[c_x]$ of the ultrapower by $U$". By elementarity $j(j(x))$ is the value of $\chi$ in $M$ for $j(U)$ and $j(x)$, and this is $k(j(x))$.

   The class $M$ is defined by a formula $\mu(U, \cdot)$. In $M$ the same formula with $j(U)$ defines $N$. Let $a \in M$ and let $\varphi$ be a formula. Then "$\varphi^M(a)$" is a statement about $U$ and $a$. By elementarity it is true if and only if $\varphi^N(j(a))$ is true. So $j \restriction M$ is an elementary embedding into $N$. The two maps are different: $k(\kappa) = \kappa$, since $\kappa < j(\kappa) = \operatorname{crit}(k)$, but $j(\kappa) > \kappa$.
3. For $X \subseteq \kappa \times \kappa$ let $X_\alpha = \{\beta : (\alpha, \beta) \in X\}$. If $X \notin U^2$, then $X_\alpha \notin U$ on a large set. For these $\alpha$ the complement of $X$ has a large part at $\alpha$, so the complement is in $U^2$. For fewer than $\kappa$ sets in $U^2$, a large set of $\alpha$ is good for all of them. For these $\alpha$ the intersection of the parts at $\alpha$ is large. So $U^2$ is a $\kappa$-complete ultrafilter. A set with one pair is not in it.

   For a function $f$ on $\kappa \times \kappa$ let $F(\alpha)$ be the function $\beta \mapsto f(\alpha, \beta)$ on $\kappa$. Then $[F]$ is in $M$ a function with domain $j(\kappa)$, so it represents an element $e(f)$ of $N$. By @thm:msbl-los for $U$,
   $$ \{\beta < j(\kappa) : [F](\beta) \in [G](\beta)\} \in j(U) \iff \{\alpha : \{\beta : f(\alpha, \beta) \in g(\alpha, \beta)\} \in U\} \in U . $$
   So $e(f) \in e(g)$ if and only if $f \in_{U^2} g$, and the same is true for equality. Each function in $M$ with domain $j(\kappa)$ is $[F]$ for some $F$ whose values are functions with domain $\kappa$. So $e$ gives an isomorphism from the ultrapower by $U^2$ to $N$. For the constant function with the value $x$ the function $[F]$ is constant with the value $j(x)$. So it represents $k(j(x))$.
:::

::: solution exr:msbl-l-of-u
1. By part 1 of @thm:cstr-l-of-a with $A = U$ we have $U \cap \mathbf{L}[U] \in \mathbf{L}[U]$, and $\mathbf{L}[U]$ is an inner model of ZFC. We check the definition there. $\kappa$ is an uncountable cardinal in $\mathbf{V}$, so also in $\mathbf{L}[U]$. For $X \subseteq \kappa$ in $\mathbf{L}[U]$ exactly one of $X$ and $\kappa \setminus X$ is in $U$, and both are in $\mathbf{L}[U]$. No set with one element is in $W$. If a family of fewer than $\kappa$ sets in $W$ is an element of $\mathbf{L}[U]$, then its intersection is in $\mathbf{L}[U]$ and in $U$. So it is in $W$. If $f \in \mathbf{L}[U]$ is below the identity on a set in $W$, then there is a $\gamma$ with $\{\alpha : f(\alpha) = \gamma\} \in U$. This set is in $\mathbf{L}[U]$, so it is in $W$.
2. We have $W \in \mathbf{L}[U]$, so $\mathbf{L}[W] \subseteq \mathbf{L}[U]$ by the second claim in @thm:cstr-l-of-a. Conversely $U \cap \mathbf{L}[W] = W \cap \mathbf{L}[W]$, since $\mathbf{L}[W] \subseteq \mathbf{L}[U]$. This set is in $\mathbf{L}[W]$. So the same claim for $N = \mathbf{L}[W]$ gives $\mathbf{L}[U] \subseteq \mathbf{L}[W]$. The stages of $\mathbf{L}[W]$ are the same in the inner model $\mathbf{L}[U]$, which contains $W$. So $\mathbf{V} = \mathbf{L}[W]$ is true there.
:::

::: solution exr:msbl-real-valued
1. $A$ is not an atom, so there is a $B \subseteq A$ with $0 < m(B) < m(A)$. One of $B$ and $A \setminus B$ has a positive measure of at most $m(A) / 2$. We repeat this until the measure is less than $\varepsilon$.
2. Let $a = m(A)$. Let $B_0, \dots, B_{n - 1}$ be disjoint subsets of $A$ with total measure $b_n \le a / 2$. Let $s_n$ be the supremum of $m(B)$ for all $B \subseteq A \setminus (B_0 \cup \dots \cup B_{n - 1})$ with $m(B) \le a / 2 - b_n$. Choose such a $B_n$ with $m(B_n) \ge s_n / 2$. Let $B$ be the union of all $B_n$. Then $m(B) \le a / 2$. Suppose that $m(B) < a / 2$. By part 1 there is a $C \subseteq A \setminus B$ with $0 < m(C) < a / 2 - m(B)$. The set $C$ was possible in each step, so $m(B_n) \ge m(C) / 2$ for all $n$. Then the sum of the $m(B_n)$ is infinite, a contradiction.
3. By part 2 there are sets $S_w$ for all finite sequences $w$ of zeros and ones, such that $S_w$ is the disjoint union of $S_{w0}$ and $S_{w1}$ and $m(S_w) = 2^{-n}$ if $w$ has length $n$. Each $s \in S$ determines an infinite sequence of digits. Let $\varphi(s)$ be the number with these binary digits. Preimages respect disjoint unions, so $\nu$ has property 3. A point $x$ is in at most two of the intervals $[i / 2^n, (i + 1) / 2^n]$. So $\varphi^{-1}(\{x\})$ is contained in the union of at most two sets $S_w$ with $w$ of length $n$, and $\nu(\{x\}) \le 2 \cdot 2^{-n}$ for each $n$. So $\nu(\{x\}) = 0$.

   Each of the $2^n$ intervals has a measure $\nu$ of at least $2^{-n}$. They have only end points in common, so the sum of the measures is $1$, and each one is $2^{-n}$. So $\nu$ and the Lebesgue measure are equal on these intervals, and then on all Borel sets. A set of Lebesgue measure $0$ is contained in a Borel set of measure $0$. So $\nu$ is equal to the Lebesgue measure on all Lebesgue measurable sets.
4. Let $m$ be such a function on $\omega_1$. Countable sets have measure $0$. For each $\xi < \omega_1$ the sets $A_{n, \xi}$ for $n \in \omega$ are disjoint, and their union $\{\beta : \beta > \xi\}$ has measure $1$. So there is an $n(\xi)$ with $m(A_{n(\xi), \xi}) > 0$. One number $n$ is $n(\xi)$ for uncountably many $\xi$. For these $\xi$ the sets $A_{n, \xi}$ are pairwise disjoint, since each $f_\beta$ is injective. For some $i$ infinitely many of them have a measure above $1 / i$. This contradicts $m(\omega_1) = 1$.

   If there is a measure $\nu$ as in part 3, then CH is false. Under CH there is a bijection from $[0, 1]$ to $\omega_1$, and it would carry $\nu$ to $\omega_1$.
:::

::: solution exr:msbl-kunen
1. By @thm:msbl-embedding $\kappa_0$ is a measurable cardinal. By elementarity each $\kappa_n$ is a cardinal, and $\kappa_0 < \kappa_1$ gives $\kappa_n < \kappa_{n + 1}$. So $\lambda$ is a cardinal. The sequence $s = (\kappa_n)_{n \in \omega}$ is a set by replacement for a formula with $j$. By elementarity $j(s)$ is a sequence with domain $\omega$ and the values $j(s)(n) = j(\kappa_n) = \kappa_{n + 1}$. Its supremum is $j(\lambda)$, and it is also $\lambda$. So $j(\lambda) = \lambda$ and $j(\lambda^+) = j(\lambda)^+ = \lambda^+$.
2. The set $S$ is stationary: the supremum of the first $\omega$ elements of a club is in the club and in $S$. For each $\beta < \lambda^+$ the axiom of choice gives an injection $f_\beta$. Let $A_{\eta, \xi} = \{\beta \in S : \beta > \xi, \ f_\beta(\xi) = \eta\}$. For a fixed $\xi$ the $\lambda$ sets $A_{\eta, \xi}$ cover $S \setminus (\xi + 1)$, which is stationary. If none of them were stationary, then $\lambda$ clubs would show that $S \setminus (\xi + 1)$ is not stationary. So there is an $\eta(\xi)$ such that $A_{\eta(\xi), \xi}$ is stationary. Since $\lambda^+$ is regular, one $\eta$ is $\eta(\xi)$ for $\lambda^+$ many $\xi$. For different $\xi$ of this kind the sets $A_{\eta, \xi}$ are disjoint, since $f_\beta$ is injective. Take $\kappa_0$ of them, and add the rest of $S$ to one of them.
3. The set $S$ is defined from $\lambda^+$, and $j(\lambda^+) = \lambda^+$. So $j(S) = S$. Now apply $j$ to the statement "$(S_\alpha)_{\alpha < \kappa_0}$ is a sequence of pairwise disjoint stationary subsets of $\lambda^+$ with the union $S$". The value of the new sequence at $j(\alpha)$ is $j(S_\alpha)$, and $j(\alpha) = \alpha$ for $\alpha < \kappa_0$.
4. Let $C$ be the set of all limit ordinals $\alpha < \lambda^+$ with $j(\beta) < \alpha$ for each $\beta < \alpha$. The restriction of $j$ to $\lambda^+$ is a function from $\lambda^+$ to $\lambda^+$, and it is a set by replacement. So $C$ is a club, as for each function from $\lambda^+$ to $\lambda^+$. Let $\beta \in C \cap S$. There is a sequence $(\beta_n)_{n \in \omega}$ with supremum $\beta$. By elementarity $j(\beta)$ is the supremum of the $j(\beta_n)$. These are less than $\beta$, so $j(\beta) \le \beta$. Hence $j(\beta) = \beta$.
5. $T_{\kappa_0}$ is stationary, so there is a $\beta \in C \cap T_{\kappa_0}$. It is in $S$, so $\beta \in S_\alpha$ for some $\alpha < \kappa_0$. Then $\beta = j(\beta) \in j(S_\alpha) = T_\alpha$. But $T_\alpha$ and $T_{\kappa_0}$ are disjoint, a contradiction.

   Choice gave the injections $f_\beta$ and the sets $S_\alpha$, and it makes $\lambda^+$ regular. For an embedding into a class $M$ the set $T_{\kappa_0}$ is stationary in $M$ only. The club $C$ does not have to be in $M$, and then the last step fails.
:::

::: solution exr:msbl-sixty
The algorithm finds 4 points two times, 5 points seven times and 6 points eleven times. So its largest set has 6 points. The bound is `Bound(2, 2, 60)`, and it is $h(60) = 1 + \lceil 5 / 2 \rceil = 4$. The full search with `Largest` finds 8 points for 18 of the colorings and 9 points for the other two. So the algorithm is better than its bound, and still far from the best set. The test `TestSixty` checks these numbers.
:::

::: solution exr:msbl-lean
```lean
import Mathlib.Order.Filter.CardinalInter
import Mathlib.Order.Filter.Ultrafilter.Basic

open Cardinal Set

universe u

theorem least_complete {α : Type u} (U : Ultrafilter α)
    [CountableInterFilter (U : Filter α)] (hU : ∀ a, {a} ∉ U)
    (least : ∀ (β : Type u) (D : Ultrafilter β),
      CountableInterFilter (D : Filter β) → (∀ b, {b} ∉ D) → #α ≤ #β) :
    CardinalInterFilter (U : Filter α) #α := by
  classical
  refine ⟨fun S hS hmem ↦ ?_⟩
  by_contra hnot
  have hN : (⋂₀ S)ᶜ ∈ U := Ultrafilter.compl_mem_iff_notMem.2 hnot
  obtain ⟨s₀, h₀⟩ : S.Nonempty := by
    rw [nonempty_iff_ne_empty]
    rintro rfl
    exact hnot (by simp)
  let f : α → S := fun x ↦
    if h : ∃ s ∈ S, x ∉ s then ⟨h.choose, h.choose_spec.1⟩ else ⟨s₀, h₀⟩
  have key : ∀ x ∈ (⋂₀ S)ᶜ, x ∉ (f x : Set α) := by
    intro x hx
    have h : ∃ s ∈ S, x ∉ s := by simpa using hx
    simp only [f, dif_pos h]
    exact h.choose_spec.2
  refine absurd (least S (U.map f) ?_ fun s hs ↦ ?_) (not_le.2 hS)
  · rw [Ultrafilter.coe_map]
    infer_instance
  · have h1 : f ⁻¹' {s} ∈ U := hs
    have h2 : (s : Set α) ∈ U := hmem s s.2
    refine U.empty_notMem (Filter.mem_of_superset
      (Filter.inter_mem (Filter.inter_mem h1 h2) hN) ?_)
    rintro x ⟨⟨hx, hxs⟩, hxN⟩
    have : f x = s := hx
    exact key x hxN (this ▸ hxs)
```

The set `S` has fewer than `#α` members, all of them in `U`. If its intersection is not in `U`, then the complement of the intersection is. The function `f` sends each point `x` of this complement to a member of `S` that does not contain `x`. The image `U.map f` is a countably complete ultrafilter on `S`. It is nonprincipal: a point `x` in the complement with `f x = s` is not in `s`, but `s` is large. So `least` gives `#α ≤ #S`, a contradiction. The proof never uses the hypothesis `hU`, and Lean reports it as an unused variable. The claim is also true for a principal `U`.
:::
