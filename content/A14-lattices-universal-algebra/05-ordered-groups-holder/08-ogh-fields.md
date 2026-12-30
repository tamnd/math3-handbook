---
title: Ordered fields
---

An [[ordered-field|ordered field]] $K$ is an ordered group under addition (@def:reals-ordered-field). It is Archimedean when this group is Archimedean: for all $a > 0$ and $b$ in $K$ some $n \ge 1$ has $na > b$. Hölder's theorem then places $K$ inside $\mathbb{R}$.

::: proposition prop:ogh-archimedean-field (Archimedean fields) {lean="none: Mathlib has Real.nonemptyOrderRingHom for the existence and OrderRingHom.subsingleton for the uniqueness at commit fc4f59e577f; the tie waits for Math3/A14/Ch05OrderedGroups.lean"}
Let $K$ be an Archimedean ordered field. There is exactly one ring homomorphism $\varphi \colon K \to \mathbb{R}$ that keeps the order. It is injective.
:::

::: proof
*Existence.* Let $\varphi = \varphi_1$ be the map of @thm:ogh-holder for the group $(K, +)$ with $e = 1$. It is additive and injective, it keeps the order, and $\varphi(1) = 1$. Fix $a > 0$. The map $b \mapsto \varphi(ab)$ is additive and injective. It keeps the order, since $b \le b'$ gives $ab \le ab'$ for $a > 0$. By @prop:ogh-holder-unique there is a $c > 0$ with $\varphi(ab) = c \varphi(b)$ for all $b$. Put $b = 1$: $c = \varphi(a)$. So $\varphi(ab) = \varphi(a) \varphi(b)$ for $a > 0$. For $a = 0$ both sides are $0$. For $a < 0$ we get $\varphi(ab) = -\varphi((-a) b) = -\varphi(-a) \varphi(b) = \varphi(a) \varphi(b)$.

*Uniqueness.* Let $\psi \colon K \to \mathbb{R}$ be a ring homomorphism that keeps the order. Its kernel is an ideal of the field $K$ that does not contain $1$, so it is $\{0\}$ and $\psi$ is injective. By @prop:ogh-holder-unique, $\psi = c \varphi$ for some $c > 0$, and $c = \psi(1)/\varphi(1) = 1$.
:::

For a complete ordered field $K$, the uniqueness also follows from @prop:reals-unique-field.

::: example ex:ogh-rational-functions (The field ℝ(x))
Let $\mathbb{R}(x)$ be the field of fractions of the [[polynomial-ring|polynomial ring]] $\mathbb{R}[x]$. Write each element as $f = p/q$ with $q$ monic. Put $f > 0$ when $p \ne 0$ and the leading coefficient $\mathrm{LC}(p)$ is positive. This does not depend on the choice: $p/q = p'/q'$ with $q, q'$ monic gives $pq' = p'q$, so $\mathrm{LC}(p) = \mathrm{LC}(p')$.

Let $P$ be the set of the $f > 0$, together with $0$. Let $f = p/q$ and $g = r/s$ lie in $P$ and be nonzero. Then $fg = pr/qs$ with $\mathrm{LC}(pr) = \mathrm{LC}(p) \mathrm{LC}(r) > 0$. Also $f + g = (ps + rq)/qs$. The leading coefficient of $ps + rq$ is that of $ps$, that of $rq$, or their sum, as the degrees compare. In each case it is positive. For $f \ne 0$, exactly one of $f$ and $-f$ lies in $P$. So $f \le g$ when $g - f \in P$ makes $\mathbb{R}(x)$ an ordered field.

For each real number $r$, $x - r$ has leading coefficient $1$, so $x > r$. In particular $x > n \cdot 1$ for each $n \ge 1$. So $\mathbb{R}(x)$ is not Archimedean. It has no ring homomorphism $\psi$ into $\mathbb{R}$ that keeps the order, since $\psi(x) \ge \psi(n \cdot 1) = n$ would hold for each $n$.
:::

::: check chk:ogh-fields

1. Is $(x^2 - 3x)/(x + 1)$ positive in $\mathbb{R}(x)$? Compare $x^2$ with $100x$.
2. The field $\mathbb{Q}(\sqrt{2})$ has a second order, pulled back from the order of $\mathbb{R}$ by $a + b\sqrt{2} \mapsto a - b\sqrt{2}$. Which map does @prop:ogh-archimedean-field give for this order?
:::
