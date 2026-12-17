---
title: Solutions
---

## Check yourself

::: answer chk:sepn-derivative
1. Over $\mathbb{F}_7$: $7x^6 + 9x^2 + 1 = 2x^2 + 1$. Over $\mathbb{F}_3$ the term $3x^3$ is 0, so the polynomial is $x^7 + x$, with derivative $7x^6 + 1 = x^6 + 1$.
2. $f = x^3 - 3x - 2$ and $f' = 3x^2 - 3$. Division gives $f = \frac{x}{3}f' - 2x - 2$, and $-2x - 2$ divides $f'$. So $\gcd(f, f') = x + 1$, and $-1$ is a multiple root. Indeed $f = (x + 1)^2(x - 2)$.
3. The derivative is $2x = 0$. So $f'(1) = 0$, and part 1 says that 1 is a multiple root, as $(x + 1)^2$ shows.
:::

::: answer chk:sepn-separable
1. $x^4 + 1$ and $4x^3$ have gcd 1, since the only root of $4x^3$ is 0, and 0 is not a root of $x^4 + 1$. So $x^4 + 1$ is separable. Next, $x^4 + x^2 + 1 = (x^2 + x + 1)(x^2 - x + 1)$ is not irreducible. It is separable all the same: its roots are the primitive cube and sixth roots of unity, four distinct numbers.
2. $(x^3 - t)' = 3x^2 = 0$ and $(x^6 - t)' = 6x^5 = 0$, while $(x^3 - x - t)' = -1$.
3. Here $\beta = t$ lies in $K$, and $x^p - t^p = (x - t)^p$ is not irreducible. The final step of the argument, that $t$ is not a $p$-th power, is where $t$ is needed.
:::

::: answer chk:sepn-perfect
1. No. Write $u = t^2$; then $\mathbb{F}_2(t^2) = \mathbb{F}_2(u)$, and $u$ is not a square in it by the degree argument of @ex:sepn-xp-t. So $x^2 - u = x^2 + t^2$ is irreducible over $\mathbb{F}_2(t^2)$, and its derivative is 0.
2. The derivative of $x^{p^n} - x$ is $p^nx^{p^n - 1} - 1 = -1$, and the derivative of $x^4 + x + 1$ over $\mathbb{F}_2$ is $4x^3 + 1 = 1$. A polynomial with derivative a nonzero constant is coprime to it, so both are separable.
3. $m_{\alpha, \mathbb{Q}} = x^3 - 2$ and $m_{\alpha, E} = x - \sqrt[3]{2}$. The second divides the first in $E[x]$, as in the proof of @prop:sepn-tower.
:::

::: answer chk:sepn-normal
1. Yes to both. $\mathbb{Q}(\sqrt[4]{2}, i)$ is the splitting field of $x^4 - 2$ over $\mathbb{Q}(i)$, since its roots $\pm\sqrt[4]{2}$, $\pm i\sqrt[4]{2}$ generate it over $\mathbb{Q}(i)$. And $\mathbb{Q}(i)/\mathbb{Q}$ has degree 2.
2. Yes. $\omega$ and $\omega^2 = \bar\omega$ are the roots of $x^2 + x + 1$, so $\mathbb{Q}(\omega)$ is its splitting field.
3. $\mathbb{Q}(\sqrt 2 + \sqrt 3) = \mathbb{Q}(\sqrt 2, \sqrt 3)$ is already normal, so it is its own normal closure.
:::

::: answer chk:sepn-embeddings
1. Four embeddings, one for each root $\pm\sqrt[4]{2}$, $\pm i\sqrt[4]{2}$ of the irreducible $x^4 - 2$. Only the real roots lie in $\mathbb{Q}(\sqrt[4]{2})$, so there are two automorphisms: the identity and $\sqrt[4]{2} \mapsto -\sqrt[4]{2}$.
2. $[L : K]_s = 4 = [L : K]$, since $L/\mathbb{Q}$ is separable. The four embeddings change the signs of $\sqrt 2$ and $\sqrt 3$.
3. Yes. An automorphism sends $\beta$ to a root of $x^p - t = (x - \beta)^p$, so to $\beta$.
:::

::: answer chk:sepn-primitive
1. Only $c = 0$. The bad values are $0$ and $-\sqrt 2/\sqrt 5$, and the second is irrational.
2. $\gamma^2 = 5 + 2\sqrt 6$ and $\gamma^3 = (5 + 2\sqrt 6)(\sqrt 2 + \sqrt 3) = 5\sqrt 2 + 5\sqrt 3 + 4\sqrt 3 + 6\sqrt 2 = 11\sqrt 2 + 9\sqrt 3$. So $\gamma^3 - 9\gamma = 2\sqrt 2$, and $\sqrt 2 = \frac12(\gamma^3 - 9\gamma)$.
3. $(s + t)^2 = s^2 + t^2 \in K$, and $s + t \notin K$: otherwise $t \in K(s)$, and $L = K(s)$ would have degree at most 2, not 4. So the minimal polynomial is $x^2 + s^2 + t^2$, which equals $(x + s + t)^2$ in characteristic 2.
:::

## Exercises

::: solution exr:sepn-multiple-roots
$f' = 4x^3 - 6x^2 + 2 = 2(x - 1)^2(2x + 1)$. The gcd is $(x - 1)^2$, since $f(-\frac12) = \frac{1}{16} + \frac14 - 1 - 1 \neq 0$. So the only multiple root is 1, and by @thm:sepn-multiple-root, part 4, it has multiplicity 3. Dividing, $f = (x - 1)^3(x + 1)$. The root $-1$ is simple.
:::

::: solution exr:sepn-f3-cubic
$f' = 3x^2 + 1 = 1$, so $f$ is separable. Since $f(1) = 3 = 0$, $f$ has the root 1 and is not irreducible. Division gives $f = (x - 1)(x^2 + x + 2)$. The quadratic has no root in $\mathbb{F}_3$: its values at 0, 1, 2 are 2, 1, 2. So the factorization into irreducibles is $(x - 1)(x^2 + x + 2)$.
:::

::: solution exr:sepn-sqrt23-normal
$L = \mathbb{Q}(\sqrt 2, \sqrt 3)$ is the splitting field of $(x^2 - 2)(x^2 - 3)$, so it is normal by @thm:sepn-normal-splitting, and separable by @thm:sepn-char-zero. An embedding into $\mathbb{C}$ sends $\sqrt 2$ to $\pm\sqrt 2$ and $\sqrt 3$ to $\pm\sqrt 3$, and all four choices occur by @thm:sepn-embeddings, since $[L : \mathbb{Q}] = 4$. All four images are $L$, so $\lvert\operatorname{Aut}(L/\mathbb{Q})\rvert = 4 = [L : \mathbb{Q}]$, as @prop:sepn-aut-equality predicts.
:::

::: solution exr:sepn-derivatives
Over $\mathbb{F}_5$, $(x^{10} + x^5 + 1)' = 10x^9 + 5x^4 = 0$. So $\gcd(f, f') = f$, and $f$ is not separable; in fact $f = (x^2 + x + 1)^5$. Over $\mathbb{F}_3$, $(x^6 + x^3 + x)' = 6x^5 + 3x^2 + 1 = 1$, so the polynomial is separable. Over $\mathbb{F}_2$, $(x^4 + x^2)' = 4x^3 + 2x = 0$, and $x^4 + x^2 = x^2(x + 1)^2$ is not separable.
:::

::: solution exr:sepn-artin-schreier
$f' = px^{p-1} - 1 = -1$, so $\gcd(f, f') = 1$ and $f$ is separable. If $f(\alpha) = 0$, then by @prop:idom-frobenius-hom
$$ (\alpha + 1)^p - (\alpha + 1) - 1 = \alpha^p + 1 - \alpha - 1 - 1 = f(\alpha) = 0 . $$
By induction $\alpha + k$ is a root for $k = 0, 1, \dots, p - 1$. These $p$ elements are distinct, and $f$ has degree $p$, so they are all the roots.
:::

::: solution exr:sepn-primitive-i-fourth-root
$x^4 - 2$ is irreducible by Eisenstein, so $[\mathbb{Q}(\alpha) : \mathbb{Q}] = 4$. Since $\mathbb{Q}(\alpha) \subset \mathbb{R}$, $i \notin \mathbb{Q}(\alpha)$, and $[L : \mathbb{Q}(\alpha)] = 2$. So $[L : \mathbb{Q}] = 8$.

$L$ is the splitting field of $x^4 - 2$, so it has 8 automorphisms by @prop:sepn-aut-equality. Each sends $\alpha$ to some $i^a\alpha$ and $i$ to $\pm i$, and there are 8 such pairs, so all occur. The images of $\gamma = \alpha + i$ are the eight numbers $i^a\alpha \pm i$. If $i^a\alpha + \varepsilon i = i^{a'}\alpha + \varepsilon' i$ with $a \neq a'$, then $\alpha = (\varepsilon' - \varepsilon)i/(i^a - i^{a'}) \in \mathbb{Q}(i)$, which is false since $\alpha$ has degree 4. So $a = a'$ and $\varepsilon = \varepsilon'$. The eight values are distinct roots of $m_\gamma$, so $[\mathbb{Q}(\gamma) : \mathbb{Q}] = 8$ and $L = \mathbb{Q}(\gamma)$. The package finds $m_\gamma = x^8 + 4x^6 + 2x^4 + 28x^2 + 1$.
:::

::: solution exr:sepn-degree-two
Normality is part 4 of @ex:sepn-normal-examples. Let the characteristic not be 2, and $m_\alpha = x^2 + bx + c$. Its derivative $2x + b$ is not 0, so $m_\alpha$ is separable by @thm:sepn-char-zero. Every element of $L = K(\alpha)$ then lies in a field generated by a separable element, so $L/K$ is separable by @cor:sepn-separable-tower. Completing the square, $\delta = \alpha + \frac b2$ has $\delta^2 = \frac{b^2}{4} - c = d \in K$, and $L = K(\delta) = K(\sqrt d)$. In characteristic 2, let $K = \mathbb{F}_2(t)$ and $L = K(\beta)$ with $\beta^2 = t$. By @ex:sepn-xp-t with $p = 2$, $x^2 - t$ is irreducible and inseparable, so $L/K$ has degree 2 and is not separable.
:::

::: solution exr:sepn-normal-closure-fourth-root
Let $\alpha = \sqrt[4]{2}$. The minimal polynomial is $x^4 - 2$, so the construction after @def:sepn-normal-closure gives $M = \mathbb{Q}(\alpha, i\alpha, -\alpha, -i\alpha) = \mathbb{Q}(\alpha, i)$. By @exr:sepn-primitive-i-fourth-root it has degree 8. There are 4 K-embeddings of $\mathbb{Q}(\alpha)$ into $M$, one for each root of $x^4 - 2$, and 2 automorphisms of $\mathbb{Q}(\alpha)$, for the roots $\pm\alpha$ that lie in it.
:::

::: solution exr:sepn-squarefree-compute
The test `TestExerciseSquareFree` checks both answers. Over $\mathbb{Q}$ the list is $x - 2$, $x + 1$, $x - 1$:
$$ x^6 - 3x^5 + 6x^3 - 3x^2 - 3x + 2 = (x - 2)(x + 1)^2(x - 1)^3 . $$
Over $\mathbb{F}_3$ the polynomial has derivative 0, so the loop finds nothing, and the $p$-th root is $h = x^3 + x^2 + 2x + 2 = (x + 1)(x^2 - 1) = (x + 1)^2(x + 2)$. Then
$$ x^9 + x^6 + 2x^3 + 2 = h^3 = (x + 1)^6(x + 2)^3 , $$
and the map returned is $\{3 \mapsto x + 2,\ 6 \mapsto x + 1\}$.
:::

::: solution exr:sepn-lean-separable
```lean
open Polynomial in
example : (X ^ 3 - C (2 : ℚ)).Separable := by
  exact Polynomial.separable_X_pow_sub_C (2 : ℚ) (by norm_num) (by norm_num)
```
The first `norm_num` proves $(3 : \mathbb{Q}) \neq 0$ and the second $(2 : \mathbb{Q}) \neq 0$. In characteristic 3 the first fact fails, and so does the lemma's conclusion: there $x^3 - 2 = (x + 1)^3$.
:::

::: solution exr:sepn-higher-multiplicity
Write $f = (x - \alpha)^mg$ with $g(\alpha) \neq 0$. As in @thm:sepn-multiple-root,
$$ f' = (x - \alpha)^{m-1}\bigl(mg + (x - \alpha)g'\bigr) . $$
So the multiplicity is at least $m - 1$. If $p \nmid m$, the second factor is $m\,g(\alpha) \neq 0$ at $\alpha$, and the multiplicity is exactly $m - 1$. If $p \mid m$, then $mg = 0$ and $f' = (x - \alpha)^mg'$, so the multiplicity is at least $m$. For an example, take $f = x^p + x^{2p+1}$ over $\mathbb{F}_p$. The root 0 has multiplicity $p$, and $f' = (2p + 1)x^{2p} = x^{2p}$ has the root 0 with multiplicity $2p > p$.
:::

::: solution exr:sepn-normal-embeddings
Every minimal polynomial $m_\alpha$ with $\alpha \in L$ has the root $\alpha$ in $M$, so it splits over $M$, and $M$ is a field as in @sec:sepn-embeddings.

Suppose that $L/K$ is normal, and let $\sigma$ be a K-embedding. For $\alpha \in L$, $\sigma(\alpha)$ is a root of $m_\alpha$, and these roots lie in $L$. So $\sigma(L) \subseteq L$, and both have degree $[L : K]$, so $\sigma(L) = L$.

Suppose that every $\sigma$ has $\sigma(L) = L$. Let $\alpha \in L$ and let $\beta \in M$ be a root of $m_\alpha$. By @thm:splf-extension there is a K-embedding $K(\alpha) \to M$ with $\alpha \mapsto \beta$. It extends to some $\sigma \colon L \to M$, since in the proof of @thm:sepn-embeddings each step has at least one extension. Then $\beta = \sigma(\alpha) \in \sigma(L) = L$. So $m_\alpha$ splits over $L$, and $L/K$ is normal.
:::

::: solution exr:sepn-bad-c
Suppose $\omega^a\theta + c\omega^b = \omega^{a'}\theta + c\omega^{b'}$ with $(a, b) \neq (a', b')$. If $b = b'$, then $a \neq a'$ and $\theta(\omega^a - \omega^{a'}) = 0$, impossible. So $b \neq b'$, and $\omega^b - \omega^{b'} = \pm(\omega - \omega^2) = \pm i\sqrt 3$. Then
$$ c = \theta\,\frac{\omega^{a'} - \omega^a}{\omega^b - \omega^{b'}} . $$
For $a = a'$ this is $c = 0$. For $a \neq a'$, the numerator is one of $\pm(1 - \omega)$, $\pm(1 - \omega^2)$, $\pm(\omega - \omega^2)$, each of absolute value $\sqrt 3$. The quotients are the six sixth roots of unity; for instance $(1 - \omega)/(i\sqrt 3) = \omega^2$. So the bad values are $c = 0$ and $c = \zeta\theta$ with $\zeta^6 = 1$, seven in all. If $\zeta\theta$ were rational, then $\theta \in \mathbb{Q}(\omega)$, which has degree 2, while $\theta$ has degree 3. So $c = 0$ is the only rational bad value, and for nonzero $c \in \mathbb{Q}$ the six conjugates of $\theta + c\omega$ are distinct. As in @ex:sepn-cbrt2-omega-primitive, $\theta + c\omega$ is then a primitive element.
:::

::: solution exr:sepn-infinitely-many
Let $c \neq c'$ in $K$ and suppose $F = K(s + ct) = K(s + c't)$. Then $(c - c')t = (s + ct) - (s + c't) \in F$, so $t \in F$, and then $s \in F$. So $F = L$. But $[F : K] \leq p$ by the proof of @prop:sepn-no-primitive, while $[L : K] = p^2$. This contradiction shows that the fields $K(s + ct)$ are pairwise distinct. The field $K$ is infinite, since it contains $\mathbb{F}_p[s^p]$, so there are infinitely many of them, all between $K$ and $L$.
:::

::: solution exr:sepn-perfect-extension
For $\alpha \in L$, $m_\alpha$ is irreducible over the perfect field $K$, so it is separable, and $\alpha$ is separable.

Let $L/K$ be finite. In characteristic 0, $L$ is perfect by @thm:sepn-perfect-fields. In characteristic $p$, let $L^p = \{a^p : a \in L\}$. It is a subfield of $L$, the image of the Frobenius map, and it contains $K^p = K$. The Frobenius map is an isomorphism $L \to L^p$ that maps $K$ onto $K^p = K$. So a basis of $L$ over $K$ maps to a basis of $L^p$ over $K$, and $[L^p : K] = [L : K]$. Since $K \subseteq L^p \subseteq L$, the tower law gives $L^p = L$. So the Frobenius map of $L$ is onto, and $L$ is perfect by @thm:sepn-perfect-fields.
:::

::: solution exr:sepn-steinitz
If $L = K(\gamma)$, then by @exr:sepn-artin every intermediate field is generated by the coefficients of a monic divisor of $m_{\gamma, K}$ in $L[x]$. There are finitely many such divisors, so finitely many intermediate fields.

Suppose that $L/K$ has finitely many intermediate fields. If $K$ is finite, so is $L$, and $L^\times$ is cyclic (@prop:fab-field-cyclic), so $L$ is simple. Let $K$ be infinite. A finite extension is $K(\alpha_1, \dots, \alpha_n)$, so by induction it is enough to show that $K(\alpha, \beta)$ is simple. The fields $K(\alpha + c\beta)$ for $c \in K$ are intermediate fields, finitely many, while $K$ is infinite. So $K(\alpha + c\beta) = K(\alpha + c'\beta) = F$ for some $c \neq c'$. Then $(c - c')\beta \in F$, so $\beta \in F$ and $\alpha \in F$. Thus $K(\alpha, \beta) = F = K(\alpha + c\beta)$. Steinitz proved this in [@steinitz1910].
:::

::: solution exr:sepn-artin
The coefficients of $g$ lie in $E$, so $E_0 \subseteq E$. The polynomial $g$ lies in $E_0[x]$, has the root $\gamma$, and is irreducible over $E$, so it is irreducible over the smaller field $E_0$. So $g = m_{\gamma, E_0}$. Since $L = E_0(\gamma) = E(\gamma)$, @thm:fext-degree-minpoly gives $[L : E_0] = \deg g = [L : E]$. By the tower law $[E : E_0] = 1$, and $E = E_0$.

So $E \mapsto m_{\gamma, E}$ is one to one on intermediate fields, since $E$ is recovered from the coefficients. Each $m_{\gamma, E}$ divides $m_{\gamma, K}$ in $E[x]$, so it is a monic divisor of $m_{\gamma, K}$ in $L[x]$. Over a splitting field of $m_{\gamma, K}$ these are products of some of the linear factors, finitely many. Artin [@artin1944] uses this count, with Steinitz's converse, to prove the primitive element theorem.
:::
