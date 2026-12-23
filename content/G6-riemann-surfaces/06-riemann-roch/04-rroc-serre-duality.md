---
title: Serre duality and the theorem
---

For $D = 0$ the obstructions are the holomorphic differentials. For other divisors they are the differentials with zeros and poles prescribed by $D$.

## The residue pairing

For a divisor $D$ on $X$ let
$$ \Omega(D) = \{ \omega : \omega \text{ is a nonzero meromorphic differential on } X \text{ with } \operatorname{div} \omega \geq D \} \cup \{ 0 \} . $$ {#eq:rroc-omega-space}
Then $\Omega(0) = \Omega(X)$. A positive number $D(p)$ asks for a zero, and a negative one allows a pole. This is the opposite of the rule for $L(D)$. Let $K = \operatorname{div} \omega_0$. Each meromorphic differential is $f \omega_0$ with a meromorphic function $f$ (@prop:sdf-quotient), and $\operatorname{div}(f \omega_0) \geq D$ says that $\operatorname{div} f + K - D \geq 0$. So $f \mapsto f \omega_0$ is an isomorphism $L(K - D) \to \Omega(D)$, and
$$ \dim \Omega(D) = l(K - D) . $$ {#eq:rroc-omega-dimension}

::: definition def:rroc-residue-pairing (Residue pairing)
For $r \in \mathcal{R}$ and a meromorphic differential $\omega$ on $X$ let
$$ \langle r, \omega \rangle = \sum_{p \in X} \operatorname{Res}_p(r_p \, \omega) . $$ {#eq:rroc-residue-pairing}
The *residue pairing* of $H^1(D)$ and $\Omega(D)$ is the bilinear map that sends the class of $r$ and $\omega \in \Omega(D)$ to $\langle r, \omega \rangle$.
:::

::: lean def:rroc-residue-pairing
:::

The sum is finite, since both $r_p$ and $\omega$ are holomorphic at all but finitely many points. The pairing is well defined on classes. Let $\omega \in \Omega(D)$. If $r \in \mathcal{R}(D)$, then $r_p \omega$ has order at least $- D(p) + D(p) = 0$ at $p$, so it has no residue. If $r = f \in \mathcal{M}(X)$, then $\langle f, \omega \rangle$ is the sum of all residues of the meromorphic differential $f \omega$, which is $0$ by @thm:sdf-residue-theorem.

One family is used again and again. Let $\omega \neq 0$, let $k = \operatorname{ord}_p \omega$, and let $z$ be a chart centred at $p$. The *test family* of $\omega$ at $p$ has the germ $z^{-k - 1}$ at $p$ and $0$ elsewhere. Since $\omega = (a z^k + \cdots) \, dz$ with $a \neq 0$, its pairing with $\omega$ is $a \neq 0$.

::: example ex:rroc-pairing (The pairing at infinity in genus 2)
On $y^2 = x^5 - 1$ use the chart $v$ at $\infty$ with $x = 1/u$, $y = v/u^3$ and $v^2 = u - u^6$. Then $u = v^2 + O(v^{12})$, and
$$ \frac{dx}{y} = - \frac{u \, du}{v} = - 2 v^2 \big( 1 + O(v^{10}) \big) \, dv , \qquad \frac{x \, dx}{y} = - \frac{du}{v} = - 2 \big( 1 + O(v^{10}) \big) \, dv . $$
@fig:rroc-pairing shows the pairings with the families that have the germ $v^{-n}$ at $\infty$ and $0$ elsewhere, for $n = 1, \dots, 5$. Only two of them are not $0$. So $v^{-1}$ and $v^{-3}$ represent a basis of $H^1(0)$. The classes of $v^{-2}$, $v^{-4}$ and $v^{-5}$ are $0$, and indeed $x$, $x^2$ and $y$ have these principal parts at $\infty$.
:::

::: figure fig:rroc-pairing {fig=g6-rroc-pairing width=0.8}
The numbers $\operatorname{Res}_\infty(v^{-n} \omega)$ on $y^2 = x^5 - 1$ for $D = 0$. The rows are the basis $dx/y$, $x \, dx/y$ of $\Omega(X)$, and the columns are the tails $v^{-n}$. The last line names a function with this principal part, where one exists.
:::

## Serre duality

::: theorem thm:rroc-serre-duality (Serre duality) {lean="none: the proof needs the residue theorem on a compact surface for the residue pairing, which Mathlib does not have"}
Let $D$ be a divisor on a compact Riemann surface $X$. The residue pairing gives an isomorphism from $\Omega(D)$ to the dual space of $H^1(D)$. In particular
$$ h^1(D) = l(K - D) . $$ {#eq:rroc-serre-dimension}
:::

This is **Serre duality** for divisors on a compact Riemann surface. For the proof we view a functional on $H^1(D)$ as a linear map $\varphi \colon \mathcal{R} \to \mathbb{C}$ that is $0$ on $\mathcal{R}(D)$ and on $\mathcal{M}(X)$. For $f \in \mathcal{M}(X)$ and such a $\varphi$ let
$$ (f \varphi)(r) = \varphi(f r) , \qquad r \in \mathcal{R} . $$
If $f \in L(A)$ and $r \in \mathcal{R}(D - A)$, then $f r \in \mathcal{R}(D)$, since $-A(p) - (D(p) - A(p)) = -D(p)$. So $f \varphi$ is $0$ on $\mathcal{R}(D - A)$ and on $\mathcal{M}(X)$: it is a functional on $H^1(D - A)$. For the functional $\varphi_\omega(r) = \langle r, \omega \rangle$ of a differential, $f \varphi_\omega = \varphi_{f \omega}$.

::: lemma lem:rroc-functionals (Two functionals differ by a function) {lean="none: the proof uses the first form of the Riemann-Roch theorem, which Mathlib does not have"}
Let $\varphi_1$ and $\varphi_2$ be nonzero functionals on $H^1(D)$. There are nonzero $f_1, f_2 \in \mathcal{M}(X)$ with $f_1 \varphi_1 = f_2 \varphi_2$.
:::

::: proof
Let $p \in X$ and $A = n p$ with an integer $n > \max(0, \deg D)$. The map
$$ L(A) \times L(A) \to H^1(D - A)^* , \qquad (f_1, f_2) \mapsto f_1 \varphi_1 - f_2 \varphi_2 , $$
into the dual space of $H^1(D - A)$ is linear. By Riemann's inequality for the effective divisor $A$ the left side has the dimension at least $2(n + 1 - g)$. Since $\deg(D - A) < 0$, $l(D - A) = 0$, and @thm:rroc-first-form gives the dimension of the right side:
$$ h^1(D - A) = - (\deg D - n + 1 - g) = n - \deg D - 1 + g . $$
The left side grows like $2n$ and the right side like $n$. For $n > 3g - 3 - \deg D$ the left side is larger, so there is $(f_1, f_2) \neq (0, 0)$ with $f_1 \varphi_1 = f_2 \varphi_2$. Suppose that $f_1 = 0$. Then $f_2 \neq 0$ and $\varphi_2(f_2 r) = 0$ for each $r \in \mathcal{R}$. Each $s \in \mathcal{R}$ is $f_2 r$ with $r = s/f_2$, so $\varphi_2 = 0$, against the hypothesis. So $f_1 \neq 0$, and in the same way $f_2 \neq 0$.
:::

::: proof (Proof of @thm:rroc-serre-duality)
*Step 1. The map is injective.* Let $\omega \in \Omega(D)$ be nonzero. The pairing of $\omega$ with its test family at any point is not $0$. So $\varphi_\omega \neq 0$.

*Step 2. A comparison with one differential.* Let $\varphi \neq 0$ be a functional on $H^1(D)$. Let $\omega_0$ be any nonzero meromorphic differential on $X$ and $K_0 = \operatorname{div} \omega_0$. Let $D_0$ be the divisor with $D_0(p) = \min(D(p), K_0(p))$. Then $D_0 \leq D$ and $D_0 \leq K_0$, so $\varphi$ and $\varphi_{\omega_0}$ are both $0$ on $\mathcal{R}(D_0)$ and on $\mathcal{M}(X)$. By step 1, for the divisor $K_0$, $\varphi_{\omega_0} \neq 0$. By @lem:rroc-functionals for $D_0$ there are nonzero $f_1, f_2 \in \mathcal{M}(X)$ with $f_1 \varphi = f_2 \varphi_{\omega_0}$.

*Step 3. The differential of $\varphi$.* Let $\omega = (f_2/f_1) \, \omega_0$. For $s \in \mathcal{R}$
$$ \varphi(s) = (f_1 \varphi)(s/f_1) = (f_2 \varphi_{\omega_0})(s/f_1) = \varphi_{\omega_0}(f_2 s/f_1) = \langle s, \omega \rangle . $$ {#eq:rroc-representation}

*Step 4. The divisor of $\omega$ is at least $D$.* Suppose that $k = \operatorname{ord}_p \omega < D(p)$ for some $p$. The test family $s$ of $\omega$ at $p$ has the order $-k - 1 \geq - D(p)$ at $p$, so $s \in \mathcal{R}(D)$ and $\varphi(s) = 0$. But $\langle s, \omega \rangle \neq 0$, against @eq:rroc-representation. So $\omega \in \Omega(D)$ and $\varphi = \varphi_\omega$.

So the map from $\Omega(D)$ to the dual space of $H^1(D)$ is an isomorphism. By @thm:rroc-first-form, $H^1(D)$ has finite dimension, so its dual space has the same dimension. With @eq:rroc-omega-dimension this is @eq:rroc-serre-dimension.
:::

Step 1 is the easy half. It gives $l(K - D) \leq h^1(D)$. The other half says that nothing except differentials can obstruct a function, and it needs the count for large $n$.

## The theorem

::: theorem thm:rroc-riemann-roch (Riemann-Roch theorem) {lean="none: Mathlib has no Riemann-Roch theorem for compact Riemann surfaces"}
Let $D$ be a divisor and $K$ a canonical divisor on a compact Riemann surface $X$ of genus $g$. Then
$$ l(D) - l(K - D) = \deg D + 1 - g . $$ {#eq:rroc-riemann-roch}
:::

::: proof
Put $h^1(D) = l(K - D)$ from @thm:rroc-serre-duality into @thm:rroc-first-form.
:::

This is the **Riemann-Roch theorem**. The left side is about functions and differentials, and the right side needs only the degree of $D$ and the topology of $X$. Neither term on the left is a function of the degree in general, but their difference is. In words, $l(K - D)$ is the dimension of the space of the differentials that vanish on $D$, when $D$ is effective.

Two special cases are checks of the formula. For $D = 0$ it says that $1 - l(K) = 1 - g$, so $l(K) = g$. For $D = K$ it says that $g - 1 = \deg K + 1 - g$, so $\deg K = 2g - 2$. This is @thm:sdf-degree, which we knew already. The formula is symmetric: if $D$ is replaced by $K - D$, then both sides change their sign.

::: example ex:rroc-check-genus-two (All terms in genus 2)
On $y^2 = x^5 - 1$ take $K = 2 \infty$. For $D = Q_0 + \infty$ of @ex:rroc-degree-two the theorem gives $l(K - D) = l(D) - 1 = 0$. So no holomorphic differential except $0$ vanishes at both $Q_0$ and $\infty$. In fact $(a + b x) \, dx/y$ vanishes at $\infty$ only for $b = 0$, and $dx/y$ has no zero except $\infty$. For $D = 2 \infty$ we get $l(K - D) = l(0) = 1$, and this is $dx/y$ itself.
:::

::: check chk:rroc-serre-duality
1. Let $p \in X$. Find $h^1(-p)$ from the first form, and deduce $l(K + p) = g$. What does this say about differentials with one simple pole?
2. Let $\deg D = 2g - 2$. Show that $l(D) = g$ if $D \sim K$, and $l(D) = g - 1$ otherwise.
3. Check @eq:rroc-riemann-roch on a torus for $D = [a] - [b]$ with $a \neq b$.
:::
