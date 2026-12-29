---
title: Solutions
---

## Check yourself

::: answer chk:stn-opening

1. No. The set of the primes is infinite, and its complement contains all even numbers above $2$, so it is infinite too.
2. Yes. An upper bound of $Z$ contains each $\{n\}$, so it is $\mathbb{N}$. Thus $\mathbb{N}$ is the only upper bound, and it is the least one.
:::

::: answer chk:stn-recall

1. Each ultrafilter $U$ contains $\{1\} \cup \{2\} \cup \{3\}$. It is prime by @prop:stn-prime-ultrafilter, so it contains some $\{i\}$. Then $\mathord{\uparrow} \{i\} \subseteq U$, and $\mathord{\uparrow} \{i\}$ is an ultrafilter, so $U = \mathord{\uparrow} \{i\}$. So the ultrafilters are $\mathord{\uparrow} \{1\}$, $\mathord{\uparrow} \{2\}$ and $\mathord{\uparrow} \{3\}$.
2. It is $U = f^{-1}(1)$. In that ring $a \wedge b = ab$ and $a' = 1 + a$. So $U$ contains $1$, since $f(1) = 1$, and not $0$. It is closed under meets, since $f(ab) = f(a) f(b)$. Let $a \in U$ and $a \le b$. Then $ab = a$, so $f(a) f(b) = f(ab) = f(a) = 1$. In $\mathbb{Z}/2$ a product is $1$ only if both factors are $1$, so $f(b) = 1$. Since $f(a') = 1 + f(a)$, exactly one of $a$ and $a'$ lies in $U$. So $U$ is an ultrafilter by @prop:stn-prime-ultrafilter.
:::

::: answer chk:stn-boolean-spaces

1. Yes. The space $X$ is closed and bounded in $\mathbb{R}$, so it is compact, and it is Hausdorff. Each point $1/n$ is isolated, and $\{1/n\}$ is closed, so it is clopen. The sets $\{0\} \cup \{1/k : k \ge m\}$ are closed, and their complements are finite sets of isolated points. So they are clopen, and they form a basis at $0$.
2. Let $X$ be finite and Hausdorff, and let $x \in X$. For each $y \ne x$ choose an open set $U_y$ that contains $x$ and misses $y$. The intersection of these finitely many sets is open, and it is $\{x\}$. So each point is open.
:::

::: answer chk:stn-stone-space

1. They are the non-principal ultrafilters. The point $\mathord{\uparrow} \{n\}$ does not contain the cofinite set $\mathbb{N} \setminus \{n\}$. Now let $U$ be non-principal. If a finite set $F$ lies in $U$, then $U$ contains some $\{n\}$ with $n \in F$, since $U$ is prime. Then $U = \mathord{\uparrow} \{n\}$, which is false. So for $a$ cofinite, $a' \notin U$ and $a \in U$.
2. Each $\widehat{a}$ with $a \in U$ is open and contains $U$. Let $W$ be a neighbourhood of $U$. It contains an open set that contains $U$, and this set is a union of basic sets. So $U \in \widehat{a} \subseteq W$ for some $a$, and then $a \in U$.
:::

::: answer chk:stn-recover

1. $\operatorname{Clop} X = \{\varnothing, \{p\}, \{q\}, X\}$, $\varepsilon(p) = \{\{p\}, X\}$ and $\varepsilon(q) = \{\{q\}, X\}$.
2. It is the set of the clopen sets that contain $\infty$. These are the sets $\mathbb{N}^* \setminus K$ with $K \subseteq \mathbb{N}$ finite. Indeed, the complement $K$ of such a set is clopen and lies in $\mathbb{N}$. It is compact (@thm:tcpt-closed-subset), and the open sets $\{n\}$ cover it, so it is finite.
:::

::: answer chk:stn-maps

1. The algebra $\{0, 1\}$ has one ultrafilter, $\{1\}$. So $h^*$ sends each point of $S(B)$ to this one point. If $B$ has one element, then $S(B)$ is empty and $h^*$ is the empty map.
2. The filter $\{1\}$ gives $\widehat{1} = S(A)$. The filter $A$ gives a set inside $\widehat{0} = \varnothing$, so it gives $\varnothing$.
:::

::: answer chk:stn-examples

1. It has $2^{2^3} = 256$ elements. It is $\operatorname{Clop} 2^3 = \mathcal{P}(2^3)$, so its atoms are the $8$ one-point sets.
2. No. Each $\{n\}$ is an atom of $\operatorname{FC}(\mathbb{N})$.
:::

::: answer chk:stn-complete

1. All of them. In a discrete space each set $O$ is open and closed, so the interior of its closure is $O$.
2. $(0, 1)^\perp = (-\infty, 0) \cup (1, \infty)$. Next, $((0, 1) \cup (1, 2))^\perp = (-\infty, 0) \cup (2, \infty)$, so $((0, 1) \cup (1, 2))^{\perp\perp} = (0, 2)$.
:::

::: answer chk:stn-next

1. @thm:stn-recover: each Boolean space $X$ is homeomorphic to $S(\operatorname{Clop} X)$.
2. By @thm:stn-stone-space and @exr:stn-finite, an algebra with $n$ atoms has $2^n$ elements. So the algebra has $3$ atoms, and its Stone space is the discrete space with $3$ points.
:::

## Exercises

::: solution exr:stn-atoms
By @thm:stn-stone-space, $b \ne 0$ gives $\widehat{b} \ne \varnothing$, and $\widehat{b} = \widehat{p}$ gives $b = p$. Let $p$ be an atom. Then $\mathord{\uparrow} p$ is an ultrafilter (@sec:stn-recall). If $p \in U$, then $\mathord{\uparrow} p \subseteq U$, so $U = \mathord{\uparrow} p$. Thus $\widehat{p} = \{\mathord{\uparrow} p\}$.

Conversely, let $\widehat{p}$ have one point. Then $p \ne 0$. If $0 < b \le p$, then $\varnothing \ne \widehat{b} \subseteq \widehat{p}$, so $\widehat{b} = \widehat{p}$ and $b = p$. So $p$ is an atom.

A point $U$ is isolated when $\{U\}$ is open. Then $\{U\}$ is a union of basic sets, so $\{U\} = \widehat{p}$ for some $p$. This $p$ is an atom, and $U = \mathord{\uparrow} p$. Conversely, $\{\mathord{\uparrow} p\} = \widehat{p}$ is open for each atom $p$.
:::

::: solution exr:stn-finite
Let $U$ be an ultrafilter, and let $m$ be the meet of its finitely many elements. Then $m \in U$, so $m \ne 0$. Since $A$ is finite, some atom $p$ satisfies $p \le m$. If $p' \in U$, then $p \le m \le p'$, so $p = 0$, which is false. So $p \in U$, and $U = \mathord{\uparrow} p$.

Thus each point of $S(A)$ is $\mathord{\uparrow} p$ for an atom $p$, and it is isolated by @exr:stn-atoms. If $p \in \mathord{\uparrow} q$ for atoms $p$ and $q$, then $q \le p$ and $q = p$. So different atoms give different points, and $S(A)$ is discrete with $n$ points.
:::

::: solution exr:stn-empty
In the one-element algebra $0 = 1$, so each filter contains $0$. So there is no proper filter and no ultrafilter, and the Stone space is empty. The only subset of $\varnothing$ is $\varnothing$, and it is clopen, so $\operatorname{Clop} \varnothing = \{\varnothing\}$ has one element. For $X = \varnothing$ the map $\varepsilon$ is the empty map of $\varnothing$ onto $S(\operatorname{Clop} \varnothing) = \varnothing$, which is a homeomorphism. The only clopen set $K = \varnothing$ satisfies $\varepsilon(K) = \varnothing = \widehat{K}$.
:::

::: solution exr:stn-cofinite-map
A union of two sets of $\operatorname{FC}(\mathbb{N})$ is cofinite exactly when one of them is cofinite. An intersection is cofinite exactly when both sets are, and $a$ is cofinite exactly when $\mathbb{N} \setminus a$ is not. Also $h(\varnothing) = 0$ and $h(\mathbb{N}) = 1$. So $h$ is a homomorphism.

The algebra $\{0, 1\}$ has the one ultrafilter $\{1\}$, and $h^*(\{1\}) = h^{-1}(1)$ is the set of the cofinite sets. This is the point $U_\infty$ of @ex:stn-finite-cofinite. The closed set of the filter $U_\infty$ is the set of the ultrafilters that contain $U_\infty$, which is $\{U_\infty\}$. As part (4) says, it is the image of $h^*$. The map $h$ is onto and not injective, and $h^*$ is injective and not onto.
:::

::: solution exr:stn-metrizable
The clopen sets form a basis of $X$, so $X$ is second countable. It is compact and Hausdorff, so it is normal by @thm:sax-compact-normal. Points are closed, so $X$ is regular. By @thm:metz-urysohn it is metrizable.

Conversely, let $X$ be a metrizable Boolean space. It is compact, so it is a Lindelöf space, and it is second countable by @prop:metz-necessary. Let $\mathcal{B}$ be a countable basis. A clopen set is a union of members of $\mathcal{B}$, and it is compact, so it is a finite union of them. There are countably many finite subsets of $\mathcal{B}$, so $\operatorname{Clop} X$ is countable.
:::

::: solution exr:stn-cylinders
A clopen set $K \subseteq 2^{\mathbb{N}}$ is open and compact, so it is a finite union of cylinders $[s_1], \dots, [s_m]$. The domain of each $s_i$ is a finite set $H_i$. Choose $n$ with $H_i \subseteq \{0, \dots, n - 1\}$ for all $i$. Then $[s_i]$ is the union of the cylinders $[t]$ for the words $t$ of length $n$ that agree with $s_i$ on $H_i$. So $K$ is a union of cylinders of words of length $n$.

For a word $t = t_0 \dots t_{n-1}$ put $c_t = \sum_{k < n} 2 t_k 3^{-(k+1)}$ and $I_t = [c_t, c_t + 3^{-n}]$. By induction on $n$, the intervals $I_t$ are the $2^n$ intervals of $C_n$. Indeed, $I_{t0}$ and $I_{t1}$ are the left third and the right third of $I_t$. Let $x \in 2^{\mathbb{N}}$, and let $u$ be the word of its first $n$ values. Then
$$ h(x) = c_u + \sum_{k \ge n} 2 x_k 3^{-(k+1)} , $$
and the last sum lies in $[0, 3^{-n}]$. So $h(x) \in I_u$. The intervals of $C_n$ are disjoint, so $h(x) \in I_t$ exactly when $u = t$, that is, when $x \in [t]$. Since $h$ maps $2^{\mathbb{N}}$ onto $C$, we get $h([t]) = C \cap I_t$, a piece of level $n$.
:::

::: solution exr:stn-subalgebras
(1) Let $\iota \colon D \to A$ be the inclusion. Then $\iota^*(U) = U \cap D$, so $U \sim V$ exactly when $\iota^*(U) = \iota^*(V)$. By @thm:stn-maps, $\iota^*$ is continuous, and it is onto since $\iota$ is injective. The relation $\sim$ is the inverse image of the diagonal of $S(D) \times S(D)$ under $\iota^* \times \iota^*$. The diagonal is closed, since $S(D)$ is Hausdorff. So $\sim$ is closed. The map $\iota^*$ gives a bijection of $S(A) / {\sim}$ onto $S(D)$, which is continuous by the definition of the quotient topology. Its domain is compact, as the image of $S(A)$ under the quotient map. By @thm:tcpt-homeomorphism it is a homeomorphism.

(2) Let $q \colon X \to X / E$ be the quotient map, and let $D$ be the set of the clopen sets that are unions of classes. Unions, intersections and complements of such sets are again unions of classes, so $D$ is a subalgebra of $\operatorname{Clop} X$. For $L$ clopen in $X / E$, the set $q^{-1}(L)$ lies in $D$. Conversely, let $K \in D$. Then $q^{-1}(q(K)) = K$ is open, and $q^{-1}(q(X \setminus K)) = X \setminus K$ is open. So $q(K)$ is clopen. Thus $D$ consists of the sets $q^{-1}(L)$ with $L \in \operatorname{Clop}(X / E)$.

By @thm:stn-recover we may replace $S(\operatorname{Clop} X)$ by $X$ and $U$ by $\varepsilon(x)$. Then $\varepsilon(x) \sim \varepsilon(y)$ means that $x$ and $y$ lie in the same members of $D$. This means that $q(x)$ and $q(y)$ lie in the same clopen sets of $X / E$. A clopen set separates any two different points of a Boolean space. So it means $q(x) = q(y)$, that is, $x \mathrel{E} y$.

(3) By @ex:stn-inclusion-dual, $\iota^*$ is injective on $\mathbb{N}$ and sends all of $\beta \mathbb{N} \setminus \mathbb{N}$ to $\infty$. So the classes of $\sim$ are the one-point sets $\{\mathord{\uparrow} \{n\}\}$ and the set of the non-principal ultrafilters on $\mathbb{N}$.
:::

::: solution exr:stn-generated
For $\epsilon \ne \delta$, choose $i$ with $\epsilon_i \ne \delta_i$. Then $m_\epsilon \wedge m_\delta \le g_i \wedge g_i' = 0$. By the distributive laws,
$$ 1 = (g_1 \vee g_1') \wedge \dots \wedge (g_n \vee g_n') = \bigvee_\epsilon m_\epsilon . $$
For a set $E \subseteq \{0, 1\}^n$ write $m_E = \bigvee_{\epsilon \in E} m_\epsilon$, with $m_\varnothing = 0$. By the two facts above and distributivity, $m_E \wedge m_{D} = m_{E \cap D}$, and the complement of $m_E$ is $m_{E^c}$, where $E^c$ is the complement of $E$. Also $m_E \vee m_{D} = m_{E \cup D}$. So the elements $m_E$ form a subalgebra. It contains each $g_i = \bigvee_\epsilon (g_i \wedge m_\epsilon)$, since $g_i \wedge m_\epsilon$ is $m_\epsilon$ if $\epsilon_i = 1$ and $0$ if $\epsilon_i = 0$. So it is $B$.

Let $m_\epsilon \ne 0$ and $0 < b \le m_\epsilon$. Write $b = m_E$. For $\delta \in E$ with $\delta \ne \epsilon$, we get $m_\delta = m_\delta \wedge m_\epsilon = 0$. Since $b \ne 0$, $\epsilon \in E$ and $b = m_\epsilon$. So $m_\epsilon$ is an atom. Conversely, let $p = m_E$ be an atom. Some $m_\delta \ne 0$ with $\delta \in E$ satisfies $m_\delta \le p$, so $p = m_\delta$.

There are $2^{2^n}$ sets $E$, so $B$ has at most $2^{2^n}$ elements. If all $m_\epsilon$ are nonzero and $\epsilon \in E \setminus D$, then $m_\epsilon \wedge m_E = m_\epsilon \ne 0 = m_\epsilon \wedge m_{D}$. So $E \mapsto m_E$ is injective, and $B$ has $2^{2^n}$ elements. If some $m_\epsilon = 0$, then $m_{\{\epsilon\}} = m_\varnothing$, and $B$ has fewer elements.

Let $F = \operatorname{Clop} 2^G$ with $G = \{x_1, \dots, x_n\}$ be the free algebra of @prop:stn-free. It has $2^{2^n}$ elements. Let $f \colon F \to B$ be the homomorphism with $f(e(x_i)) = g_i$. Its image is a subalgebra that contains the $g_i$, so $f$ is onto. If $B$ has $2^{2^n}$ elements, then $f$ is a bijection. So $f$ is an isomorphism, and $B$ is free on $g_1, \dots, g_n$. Conversely, if $B$ is free on the $g_i$, let $k \colon B \to F$ be the homomorphism with $k(g_i) = e(x_i)$. Then $k \circ f$ fixes each $e(x_i)$, so $k \circ f$ is the identity, by the uniqueness in @def:stn-free. So $f$ is injective, and $B$ has $2^{2^n}$ elements.
:::

::: solution exr:stn-intervals
Let $A$ be the set of these finite unions. We may take $0 \le a < b \le 1$. Then $\varnothing \in A$ and $Q = Q \cap [0, 1) \in A$, and $A$ is closed under finite unions. Since $[a, b) \cap [c, d) = [\max(a, c), \min(b, d))$, distributivity shows that $A$ is closed under finite intersections. The complement of $Q \cap [a, b)$ in $Q$ is $(Q \cap [0, a)) \cup (Q \cap [b, 1))$. The complement of a finite union is the intersection of the complements, so it lies in $A$. Thus $A$ is a subalgebra of $\mathcal{P}(Q)$, with $0 \ne 1$.

There are countably many finite lists of rational numbers, so $A$ is countable. Let $x \in A$ be nonempty. It contains a set $Q \cap [a, b)$ with $a < b$. Put $c = (a + b) / 2$. Then $Q \cap [a, c)$ is a nonempty element below $x$, and it misses $c \in x$. So $x$ is not an atom, and $A$ is atomless. By @thm:stn-cantor, $A$ is isomorphic to $\operatorname{Clop} C$. So its Stone space is homeomorphic to $S(\operatorname{Clop} C)$, which is homeomorphic to the Cantor set $C$ by @thm:stn-recover.
:::

::: solution exr:stn-compute
The package codes $\mathcal{P}(\{0, \dots, n - 1\})$, a copy of $\mathcal{P}(\{1, \dots, n\})$. An element is a bit mask, and a family of elements is a bit mask of length $2^n$. The function `Ultrafilters` tests each of the $2^{2^n}$ families, which is $65536$ families for $n = 4$. The test below asks for a proper filter that contains exactly one of $a$ and $a'$ for each $a$. By @prop:stn-prime-ultrafilter, these families are the ultrafilters.

```go file=examples/A14/stone/stone.go region=ultrafilter
in := func(a int) bool { return f>>a&1 == 1 }
if !in(b.Top()) || in(0) {
    return false
}
for a := range b.Size() {
    if in(a) == in(b.Complement(a)) {
        return false
    }
    for c := range b.Size() {
        if in(a) && in(c) && !in(a&c) {
            return false
        }
        if in(a) && a&c == a && !in(c) {
            return false
        }
    }
}
return true
```

The search finds $1, 2, 3, 4$ ultrafilters for $n = 1, 2, 3, 4$. The test `TestUltrafiltersArePrincipal` checks that each of them is a principal ultrafilter $\mathord{\uparrow} \{i\}$, as @exr:stn-finite predicts.
:::

::: solution exr:stn-nonprincipal
Let $\mathord{\uparrow} q$ be a principal ultrafilter. Then $q \ne 0$. If $0 < b < q$, then $q \le b$ or $q \le b'$. The first is false. The second gives $b = b \wedge q \le b \wedge b' = 0$, which is also false. So $q$ is an atom.

Suppose that each ultrafilter of $A$ is principal. Then each point of $S(A)$ is isolated by @exr:stn-atoms, so $S(A)$ is discrete. It is compact by @thm:stn-stone-space, whose proof uses @thm:bool-ultrafilter-lemma. The one-point sets cover it, so it is finite. Then $A \cong \operatorname{Clop} S(A)$ is finite.
:::

::: solution exr:stn-ro-reals
The algebra is complete by @prop:stn-regular-open. An open interval $(a, c)$ is regular open, since its closure is $[a, c]$ and the interior of $[a, c]$ is $(a, c)$. Let $O$ be a nonempty regular open set. It contains an interval $(a, c)$ with $a < c$. Put $b = (a + c) / 2$. Then $(a, b)$ is a nonzero element below $O$, and $b \in O \setminus (a, b)$. So $O$ is not an atom, and the algebra is atomless.

Each open set is the union of the intervals with rational ends that it contains. So the map $O \mapsto \{(r, s) \in \mathbb{Q}^2 : (r, s) \subseteq O\}$ is injective, and there are at most $|\mathcal{P}(\mathbb{Q}^2)| = \mathfrak{c}$ open sets. The sets $(0, t)$ with $t > 0$ are $\mathfrak{c}$ different regular open sets. So $\operatorname{RO}(\mathbb{R})$ has the cardinality $\mathfrak{c}$ of $\mathbb{R}$.

An isomorphism keeps atoms. A power set $\mathcal{P}(S)$ with $0 \ne 1$ has the atoms $\{s\}$, so it is not isomorphic to $\operatorname{RO}(\mathbb{R})$. The Stone space is extremally disconnected by @prop:stn-complete. By @exr:stn-atoms, an isolated point would be $\mathord{\uparrow} p$ for an atom $p$, and there is no atom.
:::

::: solution exr:stn-ed-zero-dim
(1) Let $x \in O$ with $O$ open. The space $X$ is normal by @thm:sax-compact-normal, and $\{x\}$ is closed. So there are disjoint open sets $V \ni x$ and $W \supseteq X \setminus O$. Then $\overline{V} \subseteq X \setminus W \subseteq O$. The set $\overline{V}$ is open, since $X$ is extremally disconnected. So $\overline{V}$ is a clopen set with $x \in \overline{V} \subseteq O$, and $X$ is zero-dimensional. Thus $X$ is a Boolean space. By @thm:stn-recover, $S(\operatorname{Clop} X)$ is homeomorphic to $X$, so it is extremally disconnected. By @prop:stn-complete, $\operatorname{Clop} X$ is complete.

(2) Let $A$ be complete. By @prop:stn-complete, $S(A)$ is an extremally disconnected compact Hausdorff space, and $A \cong \operatorname{Clop} S(A)$ by @thm:stn-stone-space. Part (1) gives the converse.

(3) The space $\beta \mathbb{N}$ is extremally disconnected (@sec:stn-complete), so $\overline{O}$ is clopen. So $\overline{O} = \widehat{s}$ for some $s \subseteq \mathbb{N}$ (@thm:stn-stone-space). Write $u_n = \mathord{\uparrow} \{n\}$. Then $u_n \in \widehat{s}$ exactly when $n \in s$. The set $\{u_n\} = \widehat{\{n\}}$ is open. So if $u_n \in \overline{O}$, then $\{u_n\}$ meets $O$, and $u_n \in O$. Thus $s = \{n : u_n \in \overline{O}\} = \{n : u_n \in O\} = a$.
:::

::: solution exr:stn-completion
Write $S = S(A)$. Each $\widehat{a}$ is clopen, so it is its own closure and its own interior, and it is regular open. In $\operatorname{RO}(S)$ the meet of $\widehat{a}$ and $\widehat{b}$ is $\widehat{a} \cap \widehat{b} = \widehat{a \wedge b}$. The complement of $\widehat{a}$ is $\widehat{a}^\perp = S \setminus \widehat{a} = \widehat{a'}$. The join is
$$ (\widehat{a} \cup \widehat{b})^{\perp\perp} = \widehat{a \vee b}^{\perp\perp} = \widehat{a \vee b} . $$
Also $\widehat{0} = \varnothing$ and $\widehat{1} = S$. So $a \mapsto \widehat{a}$ is a homomorphism, and it is injective by @thm:stn-stone-space.

A nonzero element $O$ of $\operatorname{RO}(S)$ is a nonempty open set. So it contains a nonempty basic set $\widehat{a}$, and $a \ne 0$.

Let $A$ be complete. Then $S$ is extremally disconnected by @prop:stn-complete. For $O \in \operatorname{RO}(S)$ the closure $\overline{O}$ is open, so it is its own interior. Thus $O = \overline{O}$, and $O$ is clopen. By @thm:stn-stone-space, $O = \widehat{a}$ for some $a \in A$.
:::

::: solution exr:stn-chains
Write $(a, \to)$ and $(\leftarrow, b)$ for the open rays. A basic open set is a finite intersection of rays: a ray, a set $\{c : a < c < b\}$, or $C$.

(1) Let $x < y$. If some $z$ satisfies $x < z < y$, the rays $(\leftarrow, z)$ and $(z, \to)$ separate $x$ and $y$. Otherwise the rays $(\leftarrow, y)$ and $(x, \to)$ are disjoint, and they separate $x$ and $y$. So $C$ is a Hausdorff space.

Let $C$ be compact. If $C$ had no least element, the rays $(a, \to)$ with $a \in C$ would cover $C$. Finitely many of them would cover $C$, but the least of their ends lies in none of them. So $C$ has a least element $0$, and in the same way a largest element $1$. The empty set has the join $0$. Now let $M \subseteq C$ be nonempty, and let $T$ be the set of its upper bounds, so $1 \in T$. Suppose that $T$ has no least element. Then the rays $(\leftarrow, m)$ with $m \in M$ and $(t, \to)$ with $t \in T$ cover $C$. Indeed, a point that is no upper bound lies below some $m$, and a point of $T$ lies above some other point of $T$. Finitely many of these rays cover $C$; let $m_1, \dots, m_r$ and $t_1, \dots, t_s$ be their ends. Let $m$ be the largest of $m_1, \dots, m_r$ and of one more element of $M$. Then $m \ge m_i$ for all $i$ and $m \le t_j$ for all $j$, so $m$ lies in none of the rays, which is false. Thus $\bigvee M$ exists, and $C$ is complete.

Conversely, let $C$ be complete, and let $\mathcal{O}$ be an open cover. Let $L$ be the set of the $x$ such that finitely many members of $\mathcal{O}$ cover $\{c : c \le x\}$. Then $0 \in L$. Let $s = \bigvee L$, let $O \in \mathcal{O}$ contain $s$, and let $N$ be a basic set with $s \in N \subseteq O$. Either $N$ contains all $c \le s$, or for some $a < s$ it contains all $c$ with $a < c \le s$. In the second case some $d \in L$ satisfies $d > a$, since $a < \bigvee L$. In both cases $O$ and finitely many more members of $\mathcal{O}$ cover $\{c : c \le s\}$, so $s \in L$. Suppose that $s < 1$. If $N$ contains all $c \ge s$, then $1 \in L$, which is false. Otherwise, for some $b > s$, the set $N$ contains all $c$ with $s \le c < b$. If some $c$ satisfies $s < c < b$, then $c \in L$. If not, then $\{c : c \le b\} = \{c : c \le s\} \cup \{b\}$, and $b \in L$. Both contradict $s = \bigvee L$. So $s = 1 \in L$, and $C$ is compact.

(2) In a chain the join of a finite nonempty set is its largest element, and $\bigvee \varnothing = 0$. So $0$ is compact. Let $p \prec k$ and $k \le \bigvee M$. If each $m \in M$ satisfied $m < k$, then $m \le p$ for all $m$, and $\bigvee M \le p < k$. So $k \le m$ for some $m \in M$, and $k$ is compact. Now let $k > 0$ with no $p \prec k$, and let $M = \{c : c < k\}$. If $\bigvee M = q < k$, then some $c$ satisfies $q < c < k$, and $c \in M$, which is false. So $\bigvee M = k$. The join of a finite $T \subseteq M$ is $0$ or the largest element of $T$, so it lies below $k$. Thus $k$ is not compact.

(3) Let $C$ be algebraic and $a < b$. If each compact element below $b$ were below $a$, their join $b$ would be below $a$. So some compact $q \le b$ satisfies $q > a$. Then $q \ne 0$, so $p \prec q$ for some $p$ by (2), and $a \le p$. Conversely, suppose the condition, let $x \in C$, and let $s$ be the join of the compact elements below $x$. If $s < x$, choose $p \prec q$ with $s \le p < q \le x$. By (2), $q$ is compact, and $q \le x$, so $q \le s$, which is false. So $s = x$, and $C$ is algebraic.

Let the condition hold, and let $x < y$. Choose $p \prec q$ with $x \le p < q \le y$. Then $(\leftarrow, q) = \{c : c \le p\}$ is open, and its complement $(p, \to)$ is open. So it is a clopen set that contains $x$ and not $y$. A connected set that contains $x$ and $y$ would meet both parts, so $C$ is totally disconnected. By (1) and @prop:stn-boolean-space it is zero-dimensional.

Conversely, let $C$ be zero-dimensional, and let $a < b$. Some clopen $K$ contains $a$ and not $b$. The set $L = \{c \in K : c \le b\}$ is closed and contains $a$. Let $p = \bigvee L$. Each basic set $N$ that contains $p$ meets $L$. Indeed, either $a \in N$, or $N$ contains all $c$ with $e < c \le p$ for some $e < p$. In the second case some element of $L$ lies above $e$, since $e < \bigvee L$, and it lies in $N$. So $p \in L$, and $a \le p < b$. In the same way the meet $q$ of the closed set $\{c \notin K : p \le c \le b\}$ lies in this set, so $p < q \le b$. An element $c$ with $p < c < q$ would lie neither in $K$, by the choice of $p$, nor outside $K$, by the choice of $q$. So $p \prec q$.

Now the claim follows. A Boolean space is compact, so $C$ is complete by (1), and algebraic by (3). An algebraic lattice is complete, so $C$ is compact and Hausdorff by (1), and zero-dimensional by (3).
:::

::: solution exr:stn-lean
Mathlib has this as `Set.isAtom_iff`. The direction from right to left is `Set.isAtom_singleton`. We checked the solution with Lean 4.36.0 and Mathlib at commit fc4f59e577f.

```lean
import Mathlib.Order.Atoms

example {α : Type*} (s : Set α) : IsAtom s ↔ ∃ x, s = {x} :=
  Set.isAtom_iff
```
:::
