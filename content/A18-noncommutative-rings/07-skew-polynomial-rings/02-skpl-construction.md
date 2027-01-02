---
title: The ring R[x; σ, δ]
---

A ring of left polynomials with the rule $x r = \sigma(r) x + \delta(r)$ exists exactly when $\sigma$ is a ring endomorphism and $\delta$ is a skew derivation. We build it from operators.

## What the rule forces

Let a ring $S$ contain the ring $R$ and an element $x$, with $1, x, x^2, \dots$ a basis of $S$ as a left $R$-module. Let $\sigma, \delta : R \to R$ be maps with $x r = \sigma(r) x + \delta(r)$ for all $r \in R$. For $r, u \in R$ we compute $x (r u)$ in two ways:
$$ \begin{aligned} \sigma(r u) \, x + \delta(r u) &= (x r) u = \sigma(r) x u + \delta(r) u \\ &= \sigma(r) \sigma(u) \, x + \sigma(r) \delta(u) + \delta(r) u . \end{aligned} $$
Since $1$ and $x$ are independent over $R$, $\sigma(r u) = \sigma(r) \sigma(u)$ and $\delta(r u) = \sigma(r) \delta(u) + \delta(r) u$. In the same way $x (r + u) = x r + x u$ makes $\sigma$ and $\delta$ additive, and $x \cdot 1 = x$ gives $\sigma(1) = 1$ and $\delta(1) = 0$.

::: definition def:skpl-skew-derivation (Skew derivation) {lean="none: Mathlib has Derivation for the untwisted product rule only"}
Let $R$ be a ring and $\sigma : R \to R$ a ring endomorphism. A **skew derivation** of $R$, or a $\sigma$-derivation, is an additive map $\delta : R \to R$ with
$$ \delta(r u) = \sigma(r) \, \delta(u) + \delta(r) \, u \qquad (r, u \in R) . $$ {#eq:skpl-twisted-leibniz}
For $\sigma = 1$, the identity of $R$, a $\sigma$-derivation is a derivation.
:::

Every $\sigma$-derivation has $\delta(1) = 0$, since $\delta(1) = \delta(1 \cdot 1) = \sigma(1) \delta(1) + \delta(1) = 2 \delta(1)$ (@exr:skpl-delta-one). The map $\delta = 0$ is a $\sigma$-derivation for every $\sigma$. For $a \in R$ the map $r \mapsto a r - \sigma(r) a$ is a $\sigma$-derivation (@exr:skpl-inner-change).

::: definition def:skpl-skew-polynomial-ring (Skew polynomial ring) {lean="none: Mathlib's SkewPolynomial has an endomorphism and no derivation"}
Let $R$ be a ring, $\sigma$ a ring endomorphism of $R$ and $\delta$ a $\sigma$-derivation. A **skew polynomial ring** $R[x; \sigma, \delta]$ is a ring $S$ that contains $R$ as a subring, with an element $x \in S$, such that

1. $1, x, x^2, \dots$ is a basis of $S$ as a left $R$-module, and
2. $x r = \sigma(r) x + \delta(r)$ for all $r \in R$.

We write $R[x; \sigma]$ when $\delta = 0$, and $R[x; \delta]$ when $\sigma = 1$.
:::

So each element of $S$ is $f = \sum_i r_i x^i$, with unique $r_i \in R$ and only finitely many $r_i \neq 0$. The coefficients stand on the left. Chapter 2 writes the variable of $K[t; \sigma]$ as $t$; here it is $x$, and $t$ is the variable of the ordinary polynomials in the next proof. The product @eq:oreq-skew-product of Chapter 2 is the case $\delta = 0$.

## Existence and the universal property

::: proposition prop:skpl-existence (Existence and universal property) {lean="none: Mathlib has no ring R[x; σ, δ] with a skew derivation"}
Let $R$ be a ring, $\sigma$ a ring endomorphism of $R$ and $\delta$ a $\sigma$-derivation.

1. There is a skew polynomial ring $S = R[x; \sigma, \delta]$.
2. Let $T$ be a ring, $\varphi : R \to T$ a ring homomorphism and $y \in T$ an element with $y \varphi(r) = \varphi(\sigma(r)) y + \varphi(\delta(r))$ for all $r \in R$. Then there is exactly one ring homomorphism $\psi : S \to T$ with $\psi(r) = \varphi(r)$ for $r \in R$ and $\psi(x) = y$.
3. Let $S'$ with the element $x'$ be a second skew polynomial ring for $R$, $\sigma$ and $\delta$. Then there is a ring isomorphism $S \to S'$ that is the identity on $R$ and sends $x$ to $x'$.
:::

::: proof
*Part 1.* Let $M = R[t]$, the ordinary polynomials over $R$, and use only that $M$ is an abelian group with the basis $t^i$ over $R$. Let $E$ be the ring of additive maps $M \to M$, with composition as product. For $r \in R$ let $L_r \in E$ be left multiplication, $L_r \bigl( \sum_i r_i t^i \bigr) = \sum_i r r_i t^i$. Let $X \in E$ be the map
$$ X \Bigl( \sum_i r_i t^i \Bigr) = \sum_i \bigl( \sigma(r_i) \, t^{i+1} + \delta(r_i) \, t^i \bigr) , $$
which is additive since $\sigma$ and $\delta$ are. The map $r \mapsto L_r$ is a ring homomorphism from $R$ to $E$, and it is one to one, since $L_r(1) = r$.

We show that $X L_r = L_{\sigma(r)} X + L_{\delta(r)}$. Both sides are additive, so we test them on $u t^i$ with $u \in R$. By @eq:skpl-twisted-leibniz,
$$ \begin{aligned} X L_r (u t^i) &= \sigma(r u) t^{i+1} + \delta(r u) t^i \\ &= \sigma(r) \sigma(u) t^{i+1} + \sigma(r) \delta(u) t^i + \delta(r) u t^i , \end{aligned} $$
and this is $L_{\sigma(r)} X (u t^i) + L_{\delta(r)} (u t^i)$.

Let $S \subseteq E$ be the set of finite sums $\sum_i L_{r_i} X^i$. It is closed under addition, and it contains $L_r$ and $X$. It is closed under left multiplication by $L_r$, since $L_r L_{r_i} = L_{r r_i}$. It is closed under left multiplication by $X$, since
$$ X L_{r_i} X^i = L_{\sigma(r_i)} X^{i+1} + L_{\delta(r_i)} X^i . $$
The set of $e \in E$ with $e S \subseteq S$ is a subring of $E$, and it contains all $L_r$ and $X$. Each element of $S$ is a sum of products of these, so $S S \subseteq S$, and $S$ is a subring of $E$ with $1 = L_1 \in S$.

Now we show that the $X^i$ are a basis over $R$. Since $\sigma(1) = 1$ and $\delta(1) = 0$, we get $X(t^i) = \sigma(1) t^{i+1} + \delta(1) t^i = t^{i+1}$. So $X^i(1) = t^i$ by induction, and
$$ \Bigl( \sum_i L_{r_i} X^i \Bigr) (1) = \sum_i r_i t^i . $$
If $\sum_i L_{r_i} X^i = 0$, then all $r_i = 0$. We identify $r$ with $L_r$ and put $x = X$. Then $S$ is a skew polynomial ring $R[x; \sigma, \delta]$.

*Part 2.* A homomorphism $\psi$ with these values must send $\sum_i r_i x^i$ to $\sum_i \varphi(r_i) y^i$. So there is at most one, and we define $\psi$ by this formula. It is additive, $\psi(1) = 1$, $\psi(r) = \varphi(r)$ and $\psi(x) = y$. For $g = \sum_i g_i x^i \in S$ and $r \in R$ we have $\psi(r g) = \sum_i \varphi(r) \varphi(g_i) y^i = \varphi(r) \psi(g)$. We also have
$$ \psi(x g) = \sum_i \Bigl( \varphi(\sigma(g_i)) \, y^{i+1} + \varphi(\delta(g_i)) \, y^i \Bigr) = \sum_i y \, \varphi(g_i) \, y^i = y \, \psi(g) , $$
by the condition on $y$ with $r = g_i$. Let $F$ be the set of $f \in S$ with $\psi(f g) = \psi(f) \psi(g)$ for all $g \in S$. It contains $1$, and it is closed under addition. If $f \in F$, then $\psi(x f g) = y \psi(f g) = y \psi(f) \psi(g) = \psi(x f) \psi(g)$, so $x f \in F$. In the same way $r f \in F$. Each $r x^i = r \, x \cdots x \cdot 1$ is built from $1$ by left multiplications, so $F = S$, and $\psi$ is a ring homomorphism.

*Part 3.* By part 2 with $T = S'$, $\varphi$ the inclusion and $y = x'$, there is a homomorphism $\psi : S \to S'$ with $\psi(\sum_i r_i x^i) = \sum_i r_i x'^i$. It sends the basis $x^i$ to the basis $x'^i$, so it is bijective.
:::

The proof used $\sigma(1) = 1$ and $\delta(1) = 0$ only to get $X(t^i) = t^{i+1}$ and so the basis. If $R$ is generated as a ring by a set $G$, the condition on $y$ in part 2 needs a check only for $r \in G$. Indeed, the set of $r$ for which it holds contains $1$ and is closed under sums, negatives and products. For products, $y \varphi(r u) = \bigl( \varphi(\sigma(r)) y + \varphi(\delta(r)) \bigr) \varphi(u)$, and the condition for $u$ and @eq:skpl-twisted-leibniz give $\varphi(\sigma(r u)) y + \varphi(\delta(r u))$.

## First examples

::: example ex:skpl-weyl (The Weyl algebra)
Let $k$ be a field and let $\delta = d/dx$ on $R = k[x]$, a derivation. In $S = k[x][\partial; d/dx]$ we have $\partial x = x \partial + 1$, the relation of $A_1(k)$ in @def:weya-weyl-algebra. So there is a homomorphism $A_1(k) \to S$ that sends $x$ and $\partial$ to $x$ and $\partial$. It sends the basis $x^a \partial^b$ of @prop:weya-basis to the basis $x^a \partial^b$ of $S$ over $k$. So $A_1(k) \cong k[x][\partial; d/dx]$.

In the same way, for $n \geq 1$, let $R = A_{n-1}(k)[x_n]$, the polynomials in a variable $x_n$ that commutes with $A_{n-1}(k)$, and let $\delta = \partial / \partial x_n$ be the derivation with $\delta(A_{n-1}(k)) = 0$ and $\delta(x_n) = 1$. Then the relations of @def:weya-weyl-algebra hold in $R[\partial_n; \delta]$, and bases go to bases, so
$$ A_n(k) \cong A_{n-1}(k)[x_n][\partial_n; \partial / \partial x_n] . $$ {#eq:skpl-weyl-iterated}
:::

::: example ex:skpl-shift (The shift algebra)
Let $\sigma$ be the automorphism of $k[y]$ with $\sigma(y) = y + 1$, that is, $\sigma(f)(y) = f(y + 1)$. In $k[y][x; \sigma]$ we have $x y = (y + 1) x$, the rule of the shift operator $E$ of @sec:skpl-opening. By induction, $x^n f(y) = f(y + n) \, x^n$.
:::

::: check chk:skpl-construction

1. Let $\delta$ be a $\sigma$-derivation and $c \in R$ central with $\sigma(c) = c$. Is $c \delta$ a $\sigma$-derivation?
2. In $R[x; \sigma, \delta]$, write $x^2 r$ as $a x^2 + b x + c$ with $a, b, c \in R$.
:::
