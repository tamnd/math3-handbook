---
title: Hölder's theorem
---

We now prove **Hölder's theorem**: the Archimedean ordered groups are the subgroups of $(\mathbb{R}, +)$, up to isomorphism. Fix $e > 1$ as a unit of measure. To measure $g$, compare the powers $g^n$ with the powers of $e$. If $e^m \le g^n$, then $n$ copies of $g$ contain $m$ units, and $g$ measures at least $m/n$.

::: theorem thm:ogh-holder (Hölder's theorem) {lean="none: Mathlib has Archimedean.exists_orderAddMonoidHom_real_injective, the embedding for abelian groups, at commit fc4f59e577f; the tie waits for Math3/A14/Ch05OrderedGroups.lean"}
Let $G$ be an Archimedean ordered group.

1. The group $G$ is abelian.
2. Let $e \in G$ with $e > 1$. For $g \in G$ let $L(g)$ be the set in the braces below, and put
$$ \varphi_e(g) = \sup \{ m/n : m \in \mathbb{Z}, \ n \ge 1, \ e^m \le g^n \} . $$ {#eq:ogh-holder}
Then $\varphi_e$ is an injective homomorphism $G \to (\mathbb{R}, +)$ with $\varphi_e(e) = 1$, and $g \le h$ holds exactly when $\varphi_e(g) \le \varphi_e(h)$.
:::

The proof has four steps. Step 1 proves that $G$ is abelian, with the help of @lem:ogh-halves. Step 2 shows that the [[supremum|supremum]] exists and squeezes it between two fractions. Step 3 proves that $\varphi_e$ is additive, and Step 4 proves that it is injective and keeps the order.

::: proof
*Step 1.* If $G$ has a least element above $1$, then $G$ is isomorphic to $\mathbb{Z}$ by @prop:ogh-discrete, so it is abelian. Otherwise, suppose $a, b \in G$ do not commute. After a change of names, $ba < ab$. Put $g = (ba)^{-1} ab$, so $g > 1$. @lem:ogh-halves gives an $f > 1$ with $f^2 \le g$. By @eq:ogh-floor there are integers $m, n$ with $f^m \le a < f^{m+1}$ and $f^n \le b < f^{n+1}$. Then
$$ ab < f^{m+1} f^{n+1} = f^{m+n} f^2 \le b a f^2 , $$ {#eq:ogh-commute}
where the first inequality is strict because $a < f^{m+1}$ and $b < f^{n+1}$, and the last one uses $f^n f^m \le ba$. Multiply on the left by $(ba)^{-1}$: $g < f^2$ (@fig:ogh-commute). This contradicts $f^2 \le g$. So $G$ is abelian.

*Step 2.* Write $\varphi$ for $\varphi_e$. Since $G$ is abelian, $(gh)^n = g^n h^n$. In any ordered group, $a \le b$ gives $a^n \le b^n$ for $n \ge 1$, since $a^k a \le b^k a \le b^k b$. We claim the following.

(H) If $e^k \le g^n$ with $n \ge 1$, then $k/n$ lies in the set $L(g)$ of @eq:ogh-holder. If $g^n \le e^k$ with $n \ge 1$, then each element of $L(g)$ is at most $k/n$.

The first part is the definition. For the second, let $e^m \le g^q$ with $q \ge 1$. Then $e^{mn} \le g^{qn} \le e^{kq}$. The powers of $e$ increase strictly, so $mn \le kq$ and $m/q \le k/n$.

For $n \ge 1$, @eq:ogh-floor gives exactly one integer $m_n(g)$ with
$$ e^{m_n(g)} \le g^n < e^{m_n(g) + 1} . $$ {#eq:ogh-mn}
By (H) the set $L(g)$ is nonempty and bounded above, so its supremum exists (@def:reals-complete-field). By (H) again,
$$ \frac{m_n(g)}{n} \le \varphi(g) \le \frac{m_n(g) + 1}{n} \qquad (n \ge 1) . $$ {#eq:ogh-bracket}
In particular $\varphi(g) = \lim_{n \to \infty} m_n(g)/n$, and $m_n(e) = n$ gives $\varphi(e) = 1$.

*Step 3.* Let $g, h \in G$, $n \ge 1$, $m = m_n(g)$ and $k = m_n(h)$. Multiply the inequalities @eq:ogh-mn for $g$ and $h$:
$$ e^{m + k} \le g^n h^n = (gh)^n < e^{m + k + 2} . $$ {#eq:ogh-add}
By (H), $(m + k)/n \le \varphi(gh) \le (m + k + 2)/n$. Together with @eq:ogh-bracket for $g$ and $h$ this gives $\lvert \varphi(gh) - \varphi(g) - \varphi(h) \rvert \le 2/n$. This holds for each $n$, so $\varphi(gh) = \varphi(g) + \varphi(h)$.

*Step 4.* If $g \le h$, then $g^n \le h^n$ for each $n$, so $L(g) \subseteq L(h)$ and $\varphi(g) \le \varphi(h)$. Let $g > 1$. Since $G$ is Archimedean, some $n$ has $e < g^n$, so $1/n \in L(g)$ and $\varphi(g) \ge 1/n > 0$. Now let $g < h$. Then $g^{-1} h > 1$, so $\varphi(h) - \varphi(g) = \varphi(g^{-1} h) > 0$. So $\varphi$ is strictly increasing. Since the order of $G$ is total, $\varphi$ is injective, and $\varphi(g) \le \varphi(h)$ gives $g \le h$.
:::

::: figure fig:ogh-commute {fig=a14-ogh-commute width=0.8}
Step 1 of the proof of @thm:ogh-holder, drawn on a line with $f$ as the unit. Both $ba$ and $ab$ lie in $[f^{m+n}, f^{m+n+2})$, so $ab < f^{m+n+2} \le ba f^2$. Since $ab = ba \, g$ and multiplication by $ba$ on the left keeps the order, $g < f^2$.
:::

Hölder proved the theorem in 1901 for systems of positive magnitudes, not for groups. His Section 5 proves the commutativity of addition [@holder1901, pp. 13-14]. His Section 10 defines the measure by cuts of fractions, and his Section 12 proves that it is additive [@holder1901, pp. 22 and 25]. Two footnotes say that these sections need only his axioms I to VI and the Archimedean axiom [@holder1901, pp. 14-15 and 22]. Step 1 follows Clay and Rolfsen, who state the theorem for groups [@clayrolfsen2015, Lemma 2.4; compare Lemma 2.5 and Theorem 2.6]. Their Lemma 2.5 is a strict form of @lem:ogh-halves, and our proof of @lem:ogh-halves is our own.

::: proposition prop:ogh-holder-unique (Uniqueness up to a factor) {lean="none: Mathlib has OrderRingHom.subsingleton for ordered fields, and this book found no uniqueness statement for group embeddings at commit fc4f59e577f; the tie waits for Math3/A14/Ch05OrderedGroups.lean"}
Let $G$ be an Archimedean ordered group, and let $\varphi, \psi \colon G \to \mathbb{R}$ be injective homomorphisms that keep the order. Then there is a $c > 0$ with $\psi = c \varphi$.
:::

::: proof
If $G = \{1\}$, take $c = 1$. Otherwise fix $e > 1$. Then $\varphi(e) \ge \varphi(1) = 0$, and $\varphi(e) \ne 0$ since $\varphi$ is injective, so $\varphi(e) > 0$. Let $g \in G$ and $n \ge 1$. Apply $\varphi$ to @eq:ogh-mn: $m_n(g) \varphi(e) \le n \varphi(g) \le (m_n(g) + 1) \varphi(e)$. So $\varphi(g)/\varphi(e)$ lies between $m_n(g)/n$ and $(m_n(g) + 1)/n$ for each $n$, and it equals $\lim m_n(g)/n$. The same holds for $\psi$. So $\psi(g) = c \varphi(g)$ with $c = \psi(e)/\varphi(e) > 0$.
:::

The proof also shows $\varphi = \varphi(e) \, \varphi_e$. So each embedding is a multiple of Hölder's map. By Step 1, the group $\mathrm{Aff}$ of @ex:ogh-affine is not Archimedean. Indeed, $T_{1,1}^n = T_{1,n} < T_{2,0}$ for all $n$, since $T_{1,n}^{-1} T_{2,0} = T_{2,-n}$ has slope $2$.

::: example ex:ogh-z2-orders (The Archimedean orders of ℤ²)
Let $\le$ be an Archimedean total order of $\mathbb{Z}^2$ kept by addition. @thm:ogh-holder gives an embedding $\varphi$, and $\varphi(a, b) = as + bt$ with $s = \varphi(1, 0)$ and $t = \varphi(0, 1)$. Here $s \ne 0$, and $\alpha = t/s$ is irrational. Indeed, $\alpha = p/q$ would give $\varphi(-p, q) = 0$ with $(-p, q) \ne (0, 0)$. Let $\varepsilon$ be the sign of $s$. Then $(a, b) > 0$ exactly when $\varepsilon(a + b\alpha) > 0$.

Conversely, each irrational $\alpha$ and each sign $\varepsilon$ give such an order, pulled back from $\mathbb{R}$ by the injective map $(a, b) \mapsto \varepsilon(a + b\alpha)$. By @prop:ogh-holder-unique, the order fixes $\varphi$ up to a positive factor, so it fixes $\alpha$ and $\varepsilon$. So the Archimedean orders of $\mathbb{Z}^2$ correspond to the pairs $(\alpha, \varepsilon)$, and there are uncountably many.
:::

::: example ex:ogh-sqrt2 (The group ℤ + ℤ√2)
Let $G = \mathbb{Z} + \mathbb{Z}\sqrt{2}$, a subgroup of $\mathbb{R}$, with $e = 1$ and $g = \sqrt{2}$. The group is additive, so @eq:ogh-mn asks for the integer $m_n$ with $m_n \le n\sqrt{2} < m_n + 1$. We compare with integers only: for $m \ge 0$, $m \le n\sqrt{2}$ holds exactly when $m^2 \le 2n^2$. For $n = 5$ we get $49 \le 50 < 64$, so $m_5 = 7$.

| $n$ | 1 | 2 | 5 | 12 | 29 | 50 |
| --- | --- | --- | --- | --- | --- | --- |
| $m_n$ | 1 | 2 | 7 | 16 | 41 | 70 |
| $m_n / n$ | 1 | 1 | 1.4 | 1.3333 | 1.41379 | 1.4 |

By @eq:ogh-bracket, $41/29 \le \varphi_1(\sqrt{2}) \le 42/29$. The inclusion of $G$ in $\mathbb{R}$ is an embedding with value $1$ at $e = 1$. So by @prop:ogh-holder-unique, $\varphi_1$ is the inclusion and $\varphi_1(\sqrt{2}) = \sqrt{2}$. @fig:ogh-holder shows the fractions.
:::

::: figure fig:ogh-holder {fig=a14-ogh-holder width=0.85}
The fractions $m/n$ with $n \le 12$ and $1 \le m/n \le \sqrt{2}$, one row for each $n$. The largest fraction in each row is $m_n/n$. All of them lie below $\varphi_1(\sqrt{2}) = \sqrt{2}$, and the largest one is $7/5$.
:::

::: check chk:ogh-holder

1. In $(\mathbb{Z}, +)$ with $e = 3$, find $\varphi_e(g)$ for each integer $g$.
2. For $\mathbb{Z} \times \mathbb{Z}$ with the lexicographic order, $e = (1, 0)$ and $g = (0, 1)$, which value does @eq:ogh-holder give? Which step of the proof fails?
:::
