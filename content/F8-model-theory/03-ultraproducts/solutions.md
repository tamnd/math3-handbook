---
title: Solutions
---

## Check yourself

::: answer chk:ulpr-opening
1. $[a] = 0$, because $a(p) = 0$ for all but finitely many $p$.
2. None or two. If $s^2 = -1$ in a field, then $x^2 + 1 = (x - s)(x + s)$, so $s$ and $-s$ are the only solutions. They are different, since the characteristic is not 2. Which case happens depends on $U$.
3. The field is isomorphic to $\mathbb{F}_5$. Yes, $-1 = 4 = 2^2$ there.
:::

::: answer chk:ulpr-los
1. Yes. Let $c$ be the class of the function $i \mapsto i$. By @prop:ulpr-definable-sets, $D$ is the set of the $x$ with $x > c$.
2. The class $c$ of $i \mapsto i$ lies above each $m \in \mathbb{N}$, since $i > m$ for all but finitely many $i$. There is no greatest element, because $m + 1 \in \mathbb{N}$ for each $m \in \mathbb{N}$. Suppose $\mathbb{N} = \prod_i D_i / U$. This set is not empty and has the upper bound $c$. By the theorem of Łoś, with a symbol for $D_i$, the set $D_i$ is not empty and has the upper bound $i$ for $U$-almost all $i$. So $D_i$ has a greatest element for these $i$, and the ultraproduct $\mathbb{N}$ has one too. This is false.
3. For none. If $p$ is odd, then $1$ and $-1$ have the same square, so $f_p$ is not injective, and it is not onto because $\mathbb{F}_p$ is finite. So $f_p$ is onto only for $p = 2$, and $\{2\} \notin U$. By the theorem of Łoś the ultraproduct is not onto.
:::

::: answer chk:ulpr-size
1. It has $2^{\aleph_0}$ elements by @thm:ulpr-size-countable. After the change there are 3 elements if the set of the even numbers is in $U$. If not, the set of the odd numbers is in $U$, and there are $2^{\aleph_0}$ elements.
2. In the claim that $k(i) \geq m$ for $U$-almost all $i$. It needs $i \geq m$ for $U$-almost all $i$.
3. $2^{\aleph_0}$. The ultrafilter is regular, so @thm:ulpr-size-regular gives $\lvert \mathbb{R} \rvert^{\aleph_0} = (2^{\aleph_0})^{\aleph_0} = 2^{\aleph_0}$.
:::

::: answer chk:ulpr-saturation
1. Yes. Take the conditions $x > m$ for $m \in \mathbb{N}$ and $x < d_n$ for $n \in \mathbb{N}$. For finitely many of them let $m$ be the largest number and $d_n$ the least element that occurs. Then $m + 1$ is a solution, because $d_n$ lies above all of $\mathbb{N}$. By @thm:ulpr-countable-saturation there is a common solution.
2. The empty intersection. It says that no $i$ lies in all $Y_n$, so there is a largest $n$ with $i \in Y_n$.
3. No. Then $\Sigma$ is a finite part of itself, and the hypothesis is the claim.
:::

::: answer chk:ulpr-classes
1. It is closed under elementary equivalence, because a structure that is elementarily equivalent to a finite one is isomorphic to it (@cor:mstr-common-extension). It is not closed under ultraproducts, by the groups $\mathbb{Z}/n$ of @ex:ulpr-no-axioms.
2. Suppose that $\sigma$ together with the axioms of fields describes the class. Then $\sigma$ is true in $\mathbb{K}$, so it is true in $\mathbb{F}_p$ for some $p$. Then $\mathbb{F}_p$ has characteristic 0, which is false.
3. The sentence $\sigma$ is true in $\mathfrak{N}$ because $X_\sigma \in U$. For the principal ultrafilter of one $\Delta$ the ultraproduct is isomorphic to $\mathfrak{N}_\Delta$, and this structure need only satisfy the sentences of $\Delta$.
:::

::: answer chk:ulpr-isomorphic
1. No. The algebraic closures of $\mathbb{Q}$ and of $\mathbb{Q}(t)$ are countable and elementarily equivalent (@prop:mstr-spectra). They have the transcendence degrees 0 and 1, so they are not isomorphic. The theorem gives an isomorphism of the ultrapowers only.
2. Each successor step adds at most two elements. At a limit $\alpha < \omega_1$ the domain is a union of countably many countable sets, since $\alpha$ is countable.
3. So that the union $f$ is onto. Without it, $f$ is an elementary embedding of $\mathfrak{M}^*$ into $\mathfrak{N}^*$.
:::

::: answer chk:ulpr-pseudofinite
1. $(\mathbb{N}, <)$ is not pseudofinite. The sentence "$<$ is a linear order without a last element" is true in it and has no finite model. An infinite set without structure is pseudofinite. It is elementarily equivalent to an ultraproduct of the sets $\{1, \dots, n\}$ over a nonprincipal ultrafilter, because all infinite sets satisfy the same sentences (@prop:mstr-spectra).
2. Yes. Let $H = \prod_p (\mathbb{Z}/p) / U$ with a nonprincipal $U$ on the primes. For $k \geq 1$ the map $x \mapsto kx$ is a bijection of $\mathbb{Z}/p$ for each $p > k$, so it is a bijection of $H$. Hence $H$ is a vector space over $\mathbb{Q}$, and $H \neq 0$. The theory of the nonzero vector spaces over $\mathbb{Q}$ is complete (@prop:mstr-spectra), so $(H, +) \equiv (\mathbb{Q}, +)$. In particular the map $x \mapsto 2x$ gives no contradiction, since it is onto.
3. No. The fields $\mathbb{Q}(\sqrt{2})$ and $\mathbb{Q}(\sqrt{3})$ are extensions of degree 2 that are not isomorphic, against @prop:ulpr-field-extensions.
:::

::: answer chk:ulpr-ax-kochen
1. In $\mathbb{Q}_p$ the sum is $p$, with the digit $0$ at $p^0$ and the digit $1$ at $p^1$. In $\mathbb{F}_p((t))$ the sum is $0$.
2. The finite set of exceptions depends on the sentence, so for one $p$ there can be sentences that differ. There is always one: $\chi_p$ is true in $\mathbb{F}_p((t))$ and false in $\mathbb{Q}_p$.
3. Each form of degree $d$ in more than $d^2$ variables over this $\mathbb{Q}_p$ has a nontrivial zero. For more than $d^2 + 1$ variables put $0$ for the others. If the new form is the zero polynomial, each point is a zero of it.
:::

::: answer chk:ulpr-hyperreals
1. The standard parts are $9$ and $2$. For the second one, $\frac{2 + \varepsilon}{1 - \varepsilon} - 2 = \frac{3 \varepsilon}{1 - \varepsilon}$ is infinitely small.
2. Neither. If $\delta$ is positive and infinitely small, then so are $\delta / 2$ and $2 \delta$.
3. The second one is false. The set of the infinitely small numbers is not empty and has the upper bound $1$. A least upper bound $s$ is positive. If $s$ is infinitely small, then $2s$ is infinitely small and larger than $s$. If not, then $s / 2$ is a smaller upper bound. The first statement is a sentence about elements, so it transfers. The second one speaks about all subsets, and in ${}^*\mathbb{R}$ transfer gives it only for internal sets.
:::

## Exercises

::: solution exr:ulpr-principal
By definition, $S \in U$ if and only if $i_0 \in S$. So $[a] = [b]$ if and only if $a(i_0) = b(i_0)$. This shows that the map is well defined and injective. It is onto: for $m \in M_{i_0}$ take a function $a$ with $a(i_0) = m$ and any values elsewhere, which exist since the factors are nonempty.

For a relation symbol $R$ and a tuple $a$ of functions, $R([a])$ is true in the ultraproduct if and only if the set $\{i : R(a(i)) \text{ is true in } \mathfrak{M}_i\}$ contains $i_0$. This means that $R(a(i_0))$ is true in $\mathfrak{M}_{i_0}$. A function symbol $F$ gives $F([a]) = [i \mapsto F(a(i))]$, which goes to $F(a(i_0))$. A constant $c$ is the class of the function whose value at $i$ is the meaning of $c$ in $\mathfrak{M}_i$, and this goes to the meaning in $\mathfrak{M}_{i_0}$.
:::

::: solution exr:ulpr-characteristic
1. If $U$ is the principal ultrafilter of the prime $q$, then the ultraproduct is isomorphic to $\mathbb{F}_q$, and its characteristic is $q$. If $U$ is nonprincipal, the characteristic is 0 by @ex:ulpr-characteristic.
2. For $p \neq 2, 5$ let $a(p)$ be the inverse of $10$ in $\mathbb{F}_p$, and let $a(2) = a(5) = 0$. Then $10 \cdot a(p) = 1$ for all $p$ but two, so $10 \cdot [a] = 1$. The values at $2, 3, 5, 7, 11, 13$ are $0, 1, 0, 5, 10, 4$, because $10 \cdot 1 = 9 + 1$, $10 \cdot 5 = 49 + 1$, $10 \cdot 10 = 99 + 1$ and $10 \cdot 4 = 39 + 1$. The values at $2$ and $5$ do not matter.
:::

::: solution exr:ulpr-groups
The axioms of groups are sentences, and "there are exactly $n$ elements" is a sentence too. They are true in each $G_i$, so by the theorem of Łoś they are true in the ultraproduct.

A group with $n$ elements is cyclic if and only if the sentence
$$ \exists x \, \forall y \, (y = x \vee y = x x \vee \dots \vee y = x x \cdots x) $$
is true in it, where the last product has $n$ factors. So the ultraproduct is cyclic if and only if $G_i$ is cyclic for $U$-almost all $i$.
:::

::: solution exr:ulpr-infinitely-small
1. An element is infinitely small if and only if it is finite and has the standard part 0. By @prop:ulpr-standard-part, $\operatorname{st}(\delta + \delta') = 0 + 0$, $\operatorname{st}(\delta \delta') = 0 \cdot 0$ and $\operatorname{st}(x \delta) = \operatorname{st}(x) \cdot 0$. All three are 0.
2. If $x$ is not infinitely small, there is a real $r > 0$ with $\lvert x \rvert \geq r$. So $x \neq 0$ and $\lvert 1/x \rvert \leq 1/r$.
3. With the $\varepsilon$ of Section 3.9, take $\varepsilon^2 / \varepsilon = \varepsilon$, then $2 \varepsilon / \varepsilon = 2$, and $\varepsilon / \varepsilon^2 = 1 / \varepsilon$.
:::

::: solution exr:ulpr-few-factors
1. Let $S_j$ be the set of the $i$ with $\mathfrak{M}_i \cong \mathfrak{N}_j$. Then $S_1 \cup \dots \cup S_k = I$. If no $S_j$ were in $U$, then all complements $I \setminus S_j$ would be in $U$, and so would be their intersection, which is empty. So let $S_j \in U$. For $i \in S_j$ let $h_i \colon \mathfrak{M}_i \to \mathfrak{N}_j$ be an isomorphism, and for $i \notin S_j$ let $h_i \colon M_i \to N_j$ be any function. For $a \in \prod_i M_i$ let $h(a)(i) = h_i(a(i))$. For each formula $\varphi$, each tuple $a$ and each $i \in S_j$, $\varphi(a(i))$ is true in $\mathfrak{M}_i$ if and only if $\varphi(h(a)(i))$ is true in $\mathfrak{N}_j$. By the theorem of Łoś, used twice,
$$ \prod_{i \in I} \mathfrak{M}_i / U \models \varphi([a]) \iff \mathfrak{N}_j^I / U \models \varphi([h(a)]) . $$
For the formula $x = y$ this says that $[a] \mapsto [h(a)]$ is well defined and injective. The other formulas show that it respects all symbols. It is onto: for $b \colon I \to N_j$ take $a(i) = h_i^{-1}(b(i))$ for $i \in S_j$ and any value for $i \notin S_j$.

2. In a finite language there are only finitely many structures with the universe $\{1, \dots, m\}$. So up to isomorphism there are finitely many structures with at most $n$ elements. Let $\mathfrak{N}_1, \dots, \mathfrak{N}_k$ be factors, one for each isomorphism type that occurs. By part 1 the ultraproduct is isomorphic to an ultrapower of some $\mathfrak{N}_j$. Since $\mathfrak{N}_j$ is finite, this ultrapower is isomorphic to $\mathfrak{N}_j$ (@exr:lsk-finite-ultrapower).
:::

::: solution exr:ulpr-torsion
1. The sentence $\exists x \, (x \neq 0 \wedge x + x = 0)$ is true in $\mathbb{Z}/n$ if and only if $n$ is even. So $H$ has an element of order 2 if and only if the set of the even numbers is in $U$.
2. For $k \geq 1$ let $D_k$ be the set of the multiples of $k$ that are at least 1. Take the family of all $D_k$ and all sets with finite complement. An intersection of finitely many members contains all large multiples of the product of the numbers $k$ that occur, so it is not empty. By @lem:lsk-fip there is an ultrafilter $U$ that contains the family, and it is nonprincipal. For $n \in D_k$ the element $n/k$ of $\mathbb{Z}/n$ has the order $k$. A sentence says that there is an element of order $k$, and $D_k \in U$, so $H$ has one.

For the second $U$ take the family that contains the set $P$ of the primes and all sets with finite complement. Since $P$ is infinite, we get a nonprincipal $U$ with $P \in U$. Let $k \geq 1$. For each prime $p > k$ the number $k$ is invertible modulo $p$, so $kx = 0$ implies $x = 0$ in $\mathbb{Z}/p$. This holds for $U$-almost all $n$, so it holds in $H$. This is true for each $k$, so $0$ is the only element of finite order.
:::

::: solution exr:ulpr-natural-numbers
1. Let $[a] \in M \setminus \mathbb{N}$ and $m \in \mathbb{N}$. For each $j \leq m$ we have $[a] \neq j$, so $\{i : a(i) = j\} \notin U$. The union of these $m + 1$ sets is not in $U$, so $\{i : a(i) > m\} \in U$ and $[a] > m$.

The sentence "each element that is not the least one has a previous element" is true in $(\mathbb{N}, <)$ and so in $\mathfrak{M}$. Let $x \in M \setminus \mathbb{N}$, and let $y$ be its previous element. If $y \in \mathbb{N}$, then the next element of $y$ is $y + 1 \in \mathbb{N}$, so $x \in \mathbb{N}$, which is false. So $y \in M \setminus \mathbb{N}$ and $y < x$. Hence $M \setminus \mathbb{N}$ has no least element. It is not empty, since it contains the class of $i \mapsto i$.

2. The theorem of Łoś is about first-order sentences, and these speak about elements. The statement about all nonempty subsets is no such sentence. For sets that are definable with parameters, and for internal sets, it does carry over. So $M \setminus \mathbb{N}$ is not internal.
:::

::: solution exr:ulpr-connected
1. Let $x = [n \mapsto 0]$ and $y = [n \mapsto n]$. For $k \geq 1$ a formula $\delta_k(x, y)$ says that there is a path of length at most $k$ from $x$ to $y$. In $P_n$ it is true for the vertices $0$ and $n$ only if $n \leq k$, so only for finitely many $n$. So $\delta_k(x, y)$ is false in the ultraproduct for each $k$, and no path joins $x$ and $y$.
2. Let $G_i$ be a graph that is not connected, for each $i \in I$. Let $A_i$ be the set of the vertices of one connected component, and let $B_i$ be the set of the other vertices. Both are not empty, and no edge joins them. Add two unary symbols for $A_i$ and $B_i$. Sentences say that both sets are not empty, that each vertex lies in exactly one of them, and that no edge joins them. By the theorem of Łoś this is true in the ultraproduct. A path stays on one side, so the ultraproduct is not connected.

Let $Z$ be the graph with the vertex set $\mathbb{Z}$ in which $x$ and $x + 1$ are joined. It is connected. Let $Z'$ be its ultrapower over a nonprincipal ultrafilter on $\mathbb{N}$. As in part 1, no path joins the classes of $i \mapsto 0$ and $i \mapsto i$. So $Z'$ is not connected, and $Z \equiv Z'$. The class is not closed under elementary equivalence, so it has no axioms.
:::

::: solution exr:ulpr-squares
Let $p$ be odd, and let $g$ be a generator of the cyclic group $\mathbb{F}_p^\times$ (@prop:ffld-generators). Its order $p - 1$ is even, so $g^j$ is a square if and only if $j$ is even. So this sentence is true in $\mathbb{F}_p$, with $c = g$: there is a $c \neq 0$ that is not a square, and for each $x \neq 0$, $x$ is a square or $cx$ is a square. It is true for all primes but one, so it is true in $\mathbb{K}$.

The nonzero squares of a field form a subgroup $Q$ of the multiplicative group. In $\mathbb{K}$ we have $c \notin Q$, and each $x \in \mathbb{K}^\times$ lies in $Q$ or in $c^{-1} Q$. So $Q$ has index 2.

The quotient $\mathbb{K}^\times / Q$ has two elements. The product $(-1) \cdot 2 \cdot (-2) = 4$ is in $Q$, so an even number of the three factors lies outside $Q$. This number is 0 or 2, so three or one of them are squares.
:::

::: solution exr:ulpr-cubes
1. The sentence $\exists x \, (x \cdot x \cdot x = 1 + 1)$ is true in $\mathbb{F}_p$ if and only if $p \in S$. By the theorem of Łoś it is true in $\mathbb{K}$ if and only if $S \in U$. In $\mathbb{F}_3$ we have $2^3 = 8 = 2$. In $\mathbb{F}_5$ we have $3^3 = 27 = 2$. In $\mathbb{F}_7$ the cubes are $0$, $1$ and $6$. In $\mathbb{F}_{31}$ we have $4^3 = 64 = 2$. So 3, 5 and 31 are in $S$, and 7 is not.
2. Let $T$ be the set of the primes that have the form $3k + 2$. If $p \in T$, then 3 does not divide the order $p - 1$ of $\mathbb{F}_p^\times$. So there is no element of order 3, the homomorphism $x \mapsto x^3$ of $\mathbb{F}_p^\times$ is injective, and it is onto because the group is finite. So each element of $\mathbb{F}_p$ is a cube.

The set $T$ is infinite. Let $n \geq 2$. The number $3 \cdot n! - 1$ has the form $3k + 2$, and it is not divisible by 3. If all its prime factors had the form $3k + 1$, then it would have this form too. So it has a prime factor $p \in T$, and $p > n$.

As in the proof of @prop:ulpr-minus-one there is a nonprincipal $U$ with $T \in U$. The sentence $\forall y \, \exists x \, (x \cdot x \cdot x = y)$ is true in $\mathbb{F}_p$ for $U$-almost all $p$, so it is true in $\mathbb{K}$.
:::

::: solution exr:ulpr-limits
1. Let $a_n \to L$, let $N$ be infinite and let $e > 0$ be real. There is an $m \in \mathbb{N}$ such that the sentence "if $n \in \mathbb{N}$ and $n \geq m$, then $\lvert a_n - L \rvert < e$" is true. By transfer it is true for all $n \in {}^*\mathbb{N}$ and ${}^*a$. By part 1 of @exr:ulpr-natural-numbers we have $N > m$. So $\lvert {}^*a(N) - L \rvert < e$. This holds for each $e$, so ${}^*a(N) \approx L$.

Now suppose that $a_n$ does not converge to $L$. Then there are a real $e > 0$ and for each $i \in \mathbb{N}$ an $n(i) \geq i$ with $\lvert a_{n(i)} - L \rvert \geq e$. Let $N = [n]$. For each $m$ we have $n(i) > m$ for all $i > m$, so $N > m$. Hence $N$ is infinite, and $\lvert {}^*a(N) - L \rvert \geq e$ by the theorem of Łoś.

2. Let $c_n = a_n b_n$, and let $N$ be infinite. By transfer ${}^*c(N) = {}^*a(N) \cdot {}^*b(N)$. By part 1, $\operatorname{st}({}^*a(N)) = L$ and $\operatorname{st}({}^*b(N)) = M$. So $\operatorname{st}({}^*c(N)) = LM$ by @prop:ulpr-standard-part. This holds for each infinite $N$, so $c_n \to LM$ by part 1.
:::

::: solution exr:ulpr-countably-incomplete
1. On a finite set each ultrafilter is principal, so the set is infinite, say $I = \{i_0, i_1, i_2, \dots\}$ without repetition. Let $X_n = I \setminus \{i_0, \dots, i_n\}$. A nonprincipal ultrafilter contains no finite set, so $X_n \in U$. The intersection of all $X_n$ is empty.
2. Let $X_0, X_1, \dots$ be sets in $U$ with empty intersection. For $i \in I$ let $h(i)$ be the least $n$ with $i \notin X_n$. Then $h^{-1}(n)$ is disjoint from $X_n \in U$, so it is not in $U$. Conversely, let $h$ be a map as in the exercise, and let $X_n = \{i : h(i) > n\}$. The complement of $X_n$ is the union of the $n + 1$ sets $h^{-1}(0), \dots, h^{-1}(n)$ that are not in $U$. So it is not in $U$, and $X_n \in U$. No $i$ lies in all $X_n$.

A map $h$ as in part 2 says that $U$ is not closed under countable intersections. Section 3.4 mentions the question if there are nonprincipal ultrafilters without such a map.
:::

::: solution exr:ulpr-finite-order
1. Regard the first and the last elements of $A$ and of $L_m$ as pairs of points that are chosen before the game. Duplicator keeps this condition when $r$ rounds are left. The chosen points are in the same order on both sides. For two neighboring chosen points, the numbers of the elements strictly between them are equal on both sides, or both numbers are at least $2^r - 1$. Here an infinite number counts as at least $2^r - 1$.

At the start $r = n$. In $A$ there are infinitely many elements between the two points, and in $L_m$ there are $m - 2 \geq 2^n - 1$.

Let the condition hold with $r \geq 1$ rounds left, and let Spoiler choose a point. If it was chosen before, Duplicator takes its partner. Otherwise it lies between two neighboring chosen points $x < x'$, with $d_1$ elements between $x$ and the new point and $d_2$ elements between the new point and $x'$. Let $y < y'$ be the partners on the other side. If the numbers between $x, x'$ and between $y, y'$ are equal and finite, Duplicator takes the point at the same place. Otherwise both numbers are at least $2^r - 1$, and there are three cases.

If $d_1 < 2^{r - 1} - 1$, Duplicator goes $d_1 + 1$ steps up from $y$. Then there are $d_1$ elements below the new point in both gaps. Above it there are at least $2^r - 1 - 1 - d_1 \geq 2^{r - 1}$ elements on both sides. If $d_2 < 2^{r - 1} - 1$, Duplicator goes $d_2 + 1$ steps down from $y'$, with the same count. If $d_1$ and $d_2$ are both at least $2^{r - 1} - 1$, Duplicator goes $2^{r - 1}$ steps up from $y$. This leaves $2^{r - 1} - 1$ elements below the point and at least $2^r - 1 - 2^{r - 1} = 2^{r - 1} - 1$ above it. The steps are possible, because each element except the last one has a next element and each element except the first one has a previous one. So the condition holds with $r - 1$ rounds left.

At the end the chosen points are in the same order on both sides, so Duplicator wins.

2. Let $\sigma$ be a sentence that is true in $A$, let $n$ be its rank, and let $m = 2^n + 1$. By @thm:dfn-ef, $\sigma$ is true in $L_m$, and this structure is finite. So $A$ is pseudofinite. The orders $(\mathbb{N}, <)$ and $(\mathbb{Q}, <)$ satisfy the sentence "$<$ is a linear order without a last element". A finite nonempty linear order has a last element, so this sentence has no finite model.
:::

::: solution exr:ulpr-no-countable-ultrapower
If $U$ is the principal ultrafilter of $i_0$, then $[a]$ is equal to the class of the constant function with the value $a(i_0)$, so the diagonal map is onto. If $U$ is nonprincipal, then $\mathfrak{M}^{\mathbb{N}} / U$ has $2^{\aleph_0}$ elements by @thm:ulpr-size-countable, so it is uncountable.

For the second part let $U$ be nonprincipal, let $\mathfrak{M}^* = \mathfrak{M}^{\mathbb{N}} / U$, and regard $\mathfrak{M}$ as an elementary substructure of $\mathfrak{M}^*$. Choose $b \in M^* \setminus M$. By @thm:mstr-downward with $X = M \cup \{b\}$ and $\kappa = \aleph_0$ there is a countable $\mathfrak{N} \preccurlyeq \mathfrak{M}^*$ with $M \cup \{b\} \subseteq N$. For a formula $\varphi$ and a tuple $a$ in $M$, $\varphi(a)$ has the same truth value in $\mathfrak{M}$ and $\mathfrak{M}^*$, and the same truth value in $\mathfrak{N}$ and $\mathfrak{M}^*$. So $\mathfrak{M} \preccurlyeq \mathfrak{N}$, and $b \in N \setminus M$.
:::

::: solution exr:ulpr-not-aleph-zero
Closure under isomorphisms holds, because isomorphic sets have the same size. For elementary equivalence, recall that all infinite sets satisfy the same sentences (@prop:mstr-spectra). So $\mathbb{R} \in \mathcal{C}$ and $\mathbb{N} \notin \mathcal{C}$ are elementarily equivalent.

Now let $M_i \in \mathcal{C}$ for each $i \in I$, let $U$ be an ultrafilter on $I$ and $M = \prod_{i \in I} M_i / U$. Suppose that $M$ is infinite. We show that $M$ is uncountable. Let $[a_0], [a_1], [a_2], \dots$ be elements of $M$. We need an element of $M$ that is not in this list. Each $M_i$ is finite or uncountable, so one of two cases holds.

*The set of the $i$ with uncountable $M_i$ is in $U$.* For these $i$ choose $b(i) \in M_i$ that is different from all $a_n(i)$ with $n \in \mathbb{N}$. Choose any $b(i)$ for the other $i$. Then $b(i) \neq a_n(i)$ for $U$-almost all $i$, so $[b] \neq [a_n]$ for each $n$. This argument needs no property of $U$.

*The set $S$ of the $i$ with finite $M_i$ is in $U$.* For $n \in \mathbb{N}$ let $X_n = \{i \in S : \lvert M_i \rvert \geq n\}$. Since $M$ is infinite, the sentence "there are at least $n$ elements" is true in $M$, so $X_n \in U$. No $i$ lies in all $X_n$, so $U$ is countably incomplete. The conditions $x \neq [a_n]$ for $n \in \mathbb{N}$ have a common solution for each finite part, because $M$ is infinite. The language is countable, so by @thm:ulpr-countable-saturation there is an element of $M$ that satisfies all of them.

So $\lvert M \rvert \neq \aleph_0$, and $M \in \mathcal{C}$. By @thm:ulpr-elementary-class the class $\mathcal{C}$ has no axioms. Closure under elementary equivalence cannot be replaced by closure under isomorphisms in that theorem.
:::

::: solution exr:ulpr-frobenius
1. In characteristic $p$ we have $(x + y)^p = x^p + y^p$. So the map $x \mapsto x^p$ on $\overline{\mathbb{F}_p}$ is a homomorphism of fields, and it is injective. It is onto, since each polynomial $x^p - a$ has a root. So it is an automorphism, and by the remark after @prop:ulpr-definable-sets these maps give an automorphism $\Phi$ of $L$. The polynomial $x^p - x$ has at most $p$ roots, and $\overline{\mathbb{F}_p}$ is infinite. So in each factor some element is moved. With a symbol for the map this is a sentence, so $\Phi$ moves some element of $L$.
2. By @ex:ulpr-complex, $L$ is algebraically closed, has characteristic 0 and has $2^{\aleph_0}$ elements. Let $k$ be as in the hint. It is countable and algebraically closed, and each $t \in L \setminus k$ is transcendental over $k$.

*Step 1. Each isomorphism $\rho \colon F \to F'$ between countable subfields of $L$ extends to an automorphism of $L$.* Let $B$ and $B'$ be transcendence bases of $L / F$ and $L / F'$ (@thm:aclo-degree-invariant). Since $L$ is algebraic over $F(B)$, $\lvert L \rvert \leq \lvert B \rvert + \aleph_0$, so $\lvert B \rvert = 2^{\aleph_0}$. The same holds for $B'$. A bijection from $B$ to $B'$ extends $\rho$ to an isomorphism $F(B) \to F'(B')$. The field $L$ is an algebraic closure of both, so the isomorphism extends to $L$ by @thm:aclo-uniqueness.

*Step 2. Let $F \subseteq L$ be a countable subfield and $s \in L \setminus F$. Then an automorphism of $L$ moves $s$ and fixes each element of $F$.*

If $s$ is algebraic over $F$, its minimal polynomial has degree at least 2, and it is separable, since the characteristic is 0. So it has a root $s' \neq s$ in $L$, and there is an isomorphism $F(s) \to F(s')$ over $F$ that sends $s$ to $s'$. If $s$ is transcendental over $F$, there is an automorphism of $F(s)$ over $F$ that sends $s$ to $s + 1$. Now use Step 1.

*Step 3. $\sigma(t) = r(t)$.* Let $t \in L \setminus k$. The parameters of $\sigma$ lie in $k$. So an automorphism $\tau$ of $L$ that fixes each element of $k(t)$ maps the graph of $\sigma$ onto itself. The pair $(t, \sigma(t))$ goes to $(t, \tau(\sigma(t)))$, so $\tau(\sigma(t)) = \sigma(t)$. By Step 2 with $F = k(t)$ we get $\sigma(t) \in k(t)$, so $\sigma(t) = r(t)$ for a rational function $r \in k(X)$.

*Step 4. The same $r$ serves for all $t$.* Let $t' \in L \setminus k$. There is an isomorphism $k(t) \to k(t')$ over $k$ that sends $t$ to $t'$. By Step 1 it extends to an automorphism $\tau$ of $L$. It maps the graph of $\sigma$ onto itself, and it sends $(t, r(t))$ to $(t', r(t'))$. So $\sigma(t') = r(t')$.

*Step 5. $r(X) = X$.* Choose $t \in L \setminus k$ and $u \in L$ transcendental over the countable field $k(t)$. Then $t$ and $u$ are algebraically independent over $k$, and $u$, $t + u$ and $tu$ are not in $k$. Since $\sigma$ is a homomorphism, $r(t + u) = r(t) + r(u)$ and $r(tu) = r(t) r(u)$. By the independence these are identities in $k(X, Y)$:
$$ r(X + Y) = r(X) + r(Y) , \qquad r(XY) = r(X) r(Y) . $$
Write $r = g / h$ with coprime $g, h \in k[X]$. Then $g(X + Y)$ and $h(X + Y)$ are coprime in $k[X, Y]$, because $X \mapsto X + Y$ is a change of variables. The right side of the first identity has the denominator $h(X) h(Y)$, so $h(X + Y)$ divides $h(X) h(Y)$. If $h$ had a root $z \in k$, then $X + Y - z$ would divide $h(X) h(Y)$. This is a product of a constant and of factors $X - z'$ and $Y - z'$, against unique factorization in $k[X, Y]$. So $h$ is constant, and $r$ is a polynomial, of degree $d$ and with leading coefficient $c$. It is not constant, because $\sigma$ is injective. If $d \geq 2$, the coefficient of $X^{d - 1} Y$ in $r(X + Y)$ is $dc \neq 0$, and in $r(X) + r(Y)$ it is 0. So $r = cX + e$. The first identity gives $e = 2e$, so $e = 0$. The second one gives $c = c^2$, so $c = 1$.

*Step 6.* So $\sigma(t) = t$ for each $t \in L \setminus k$. For $v \in k$ take $t \in L \setminus k$. Then $t + v \notin k$, so $\sigma(v) = \sigma(t + v) - \sigma(t) = v$. Hence $\sigma$ is the identity.

By part 1, $\Phi$ is not the identity, so its graph is not definable. In the factor $\overline{\mathbb{F}_p}$ the formula $y = x \cdot x \cdots x$ with $p$ factors defines the map. This formula changes with $p$, and no formula does it for $U$-almost all $p$.
:::

::: solution exr:ulpr-ax-isomorphic
1. An isomorphism maps algebraic elements onto algebraic elements, so $\mathbb{K}_U \cong \mathbb{K}_V$ implies $\operatorname{Abs}(\mathbb{K}_U) \cong \operatorname{Abs}(\mathbb{K}_V)$.

Conversely, let these two fields be isomorphic. Both $\mathbb{K}_U$ and $\mathbb{K}_V$ are infinite ultraproducts of finite fields, so they are pseudofinite, and they have characteristic 0. By the theorem of Ax they are elementarily equivalent. The proof of @thm:ulpr-isomorphic-ch uses four facts on the two structures $\mathfrak{M}^*$ and $\mathfrak{N}^*$. The language is countable, they are elementarily equivalent, and they have $\aleph_1$ elements. In each of them countably many conditions with countably many parameters have a common solution if each finite part has one. The proof needs ultrapowers only to get these facts. Here the language of rings is countable. Both fields have $2^{\aleph_0} = \aleph_1$ elements by @thm:ulpr-size-countable. The set $P$ is countable, so $U$ and $V$ are countably incomplete, and @thm:ulpr-countable-saturation holds for each ultraproduct. So the same construction of length $\omega_1$ gives an isomorphism $\mathbb{K}_U \cong \mathbb{K}_V$.

2. By the theorem of Łoś, $f$ has a root in $\mathbb{K}_U$ if and only if $S_f \in U$, and the same holds for $V$. So an isomorphism implies $S_f \in U \iff S_f \in V$ for each $f$.

Conversely, suppose this equivalence for each $f$. Let $A = \operatorname{Abs}(\mathbb{K}_U)$ and $B = \operatorname{Abs}(\mathbb{K}_V)$. A root of $f \neq 0$ in $\mathbb{K}_U$ is algebraic, so it lies in $A$. Hence the same polynomials $f \neq 0$ in $\mathbb{Z}[x]$ have roots in $A$ and in $B$, and the same is true for $\mathbb{Q}[x]$, because we can multiply by a common denominator.

Let $F \subseteq A$ be a finite extension of $\mathbb{Q}$. By @thm:sepn-primitive-element, $F = \mathbb{Q}(\theta)$. The minimal polynomial of $\theta$ has a root in $A$, so it has a root in $B$. This gives an embedding $F \to B$. There are at most as many embeddings as the minimal polynomial has roots, so their number is finite.

The field $A$ is countable, so it is a union of finite extensions $F_0 \subseteq F_1 \subseteq F_2 \subseteq \cdots$ of $\mathbb{Q}$. Call an embedding $F_n \to B$ *good* if for each $m \geq n$ it extends to an embedding $F_m \to B$. For each $m$, an embedding of $F_m$ extends its restriction to $F_0$. There are finitely many embeddings of $F_0$, so one of them extends to $F_m$ for infinitely many $m$, and so for all $m$. It is good. Let an embedding of $F_n$ be good. It has finitely many extensions to $F_{n + 1}$, and for each $m > n$ one of these extends to $F_m$. So one of them is good, for the same reason. This is the argument of König's lemma (@thm:psc-konig). We get a sequence of good embeddings in which each one extends the one before, and the union is an embedding $\alpha \colon A \to B$. By symmetry there is an embedding $\beta \colon B \to A$.

Let $j = \beta \circ \alpha \colon A \to A$, and let $\theta \in A$ have the minimal polynomial $g$. The embedding $j$ maps the finite set of the roots of $g$ in $A$ into itself, and it is injective, so it is onto on this set. So $\theta$ is in the image of $j$. Hence $j$ is onto, and so is $\beta$. So $\beta$ is an isomorphism, $A \cong B$, and part 1 gives $\mathbb{K}_U \cong \mathbb{K}_V$.
:::

::: solution exr:ulpr-lean-infinite
```lean
import Mathlib.ModelTheory.Ultraproducts
import Mathlib.SetTheory.Cardinal.Finite

open FirstOrder Language

theorem ultraproduct_infinite {ι : Type*} (U : Ultrafilter ι) (M : ι → Type*)
    [∀ i, Finite (M i)] [∀ i, Nonempty (M i)]
    (h : ∀ n : ℕ, ∀ᶠ i in (U : Filter ι), n ≤ Nat.card (M i)) :
    Infinite ((U : Filter ι).Product M) := by
  let S (i : ι) : Language.empty.Structure (M i) := emptyStructure
  let := Ultraproduct.structure (L := Language.empty) (M := M) (u := U)
  rw [← model_infiniteTheory_iff Language.empty, Theory.model_iff]
  rintro _ ⟨n, rfl⟩
  rw [Ultraproduct.sentence_realize]
  filter_upwards [h n] with i hi
  rw [Sentence.realize_cardGe, ← Nat.cast_card]
  exact_mod_cast hi
```

The two lines with `let` give each $M_i$ and the ultraproduct the structure for the language without symbols. A set is infinite if and only if it satisfies the sentence "there are at least $n$ elements" for each $n$, and the lines `rw` and `rintro` fix one $n$. Then `Ultraproduct.sentence_realize` replaces the truth in the ultraproduct by the truth for $U$-almost all $i$. For these $i$ the hypothesis `h n` gives the sentence, after a change from cardinals to numbers.
:::
