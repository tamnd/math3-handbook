---
title: The module of Carlitz
---

The field $\mathbb{Q}(\zeta_p)$ has a group that we know completely. It is $(\mathbb{Z}/p)^\times$, and $b$ acts by $\zeta \mapsto \zeta^b$. Behind this is an action of the ring $\mathbb{Z}$ on the group $\bar{\mathbb{Q}}^\times$, where $n$ acts by $x \mapsto x^n$. The roots of unity of order $p$ are the elements that $p$ sends to $1$. In characteristic $p$ this action does not help us, because $x^p = 1$ has only the solution $1$. Can the ring $A$ act in a similar way?

Carlitz found such an action in 1935. The group is now the additive group of $\bar F$, the algebraic closure of $F = \mathbb{F}_q(t)$. A constant acts by multiplication, and it remains to say what $t$ does.

## The polynomials

We set $C_t(x) = tx + x^q$. For $a = a_0 + a_1t + \dots + a_nt^n$ in $A$ let
$$ C_a(x) = a_0x + a_1C_t(x) + a_2C_t(C_t(x)) + \dots + a_n\underbrace{C_t(\cdots C_t}_{n}(x)\cdots) . $$ {#eq:lpos-carlitz-definition}

::: lemma lem:lpos-carlitz (Rules for $C_a$) {lean="none: Mathlib has no Carlitz module"}
Let $a, b \in A$ and $c \in \mathbb{F}_q$.

1. $C_{a + b} = C_a + C_b$, $C_{ab}(x) = C_a(C_b(x))$ and $C_c(x) = cx$.
2. Let $a$ have the degree $n \geq 1$ and the leading coefficient $a_n$. Then $C_a(x) = ax + g_1x^q + \dots + g_{n - 1}x^{q^{n - 1}} + a_nx^{q^n}$ with $g_1, \dots, g_{n - 1} \in A$.
3. Let $P$ be monic and irreducible of degree $d$. Then $C_P(x) \equiv x^{q^d} \pmod P$.
:::

::: proof
*Part 1.* The map $x \mapsto x^q$ on $\bar F$ is additive, and $(cx)^q = cx^q$ for $c \in \mathbb{F}_q$. So $C_t$ is a linear map over $\mathbb{F}_q$. The linear maps of $\bar F$ over $\mathbb{F}_q$ form a ring with composition as product, and the constants commute with $C_t$. So we may put $C_t$ in the place of $t$ in polynomials over $\mathbb{F}_q$. This gives a homomorphism of rings, and the image of $a$ is $C_a$. The field $\bar F$ is infinite. So equal maps belong to equal polynomials.

*Part 2.* For $a = t^n$ we use induction on $n$. If $C_{t^n}(x)$ has the form of part 2, then so has $C_{t^{n + 1}}(x) = t\,C_{t^n}(x) + C_{t^n}(x)^q$. The coefficient of $x$ is $t \cdot t^n$, and the last term is $(x^{q^n})^q$. The general case is a sum of such terms.

*Part 3.* Let $k = A/(P)$, a field with $q^d$ elements, and let $\bar C_a(x) \in k[x]$ be $C_a(x)$ modulo $P$. The rules of part 1 hold for $\bar C_a$ too. Let $W$ be the set of zeros of $\bar C_P(x)$ in an algebraic closure of $k$. By part 1 it is a module over $A$ with $a \cdot x = \bar C_a(x)$, because $\bar C_P(\bar C_a(x)) = \bar C_a(\bar C_P(x)) = 0$. The element $P$ acts as $0$. So $W$ is a vector space over $A/(P)$, and the number of its elements is $1$ or at least $q^d$.

By part 2 the coefficient of $x$ in $\bar C_P(x)$ is the class of $P$, so it is $0$. All other exponents are divisible by $q$. So the derivative of $\bar C_P(x)$ is $0$, and each zero is a multiple zero. The degree is $q^d$. Hence $W$ has fewer than $q^d$ elements, and $W = \{0\}$. The polynomial $\bar C_P(x)$ is monic with the only zero $0$, and so it is $x^{q^d}$.
:::

The field $\bar F$ with the action $a \cdot x = C_a(x)$ of $A$ is called the **Carlitz module**. Part 3 is the analog of $(x - 1)^p \equiv x^p - 1 \pmod p$. It says that $P$ acts modulo $P$ like the map $x \mapsto x^{\lvert P \rvert}$.

::: example ex:lpos-carlitz (A polynomial for $q = 2$)
Let $q = 2$ and $P = t^2 + t + 1$. Then $C_t(x) = tx + x^2$ and
$$ C_{t^2}(x) = t(tx + x^2) + (tx + x^2)^2 = t^2x + (t^2 + t)x^2 + x^4 . $$
So $C_P(x) = C_{t^2}(x) + C_t(x) + x = Px + Px^2 + x^4$. The two inner coefficients are divisible by $P$, as part 3 says. The zeros other than $0$ are the roots of
$$ x^3 + Px + P = 0 . $$ {#eq:lpos-carlitz-cubic}
If $\lambda$ is one of them, then $C_t(\lambda) = t\lambda + \lambda^2$ and $C_{t + 1}(\lambda) = (t + 1)\lambda + \lambda^2$ are the others. Their sum is $0$, because $1 + t + (t + 1) = 0$. In @fig:lpos-carlitz we see the four zeros and the action.
:::

::: figure fig:lpos-carlitz {fig=t5-lpos-carlitz width=0.85}
The zeros of $C_P(x)$ for $q = 2$ and $P = t^2 + t + 1$. The element $t$ fixes $0$ and moves the other three around a circle. The points form a line over the field $A/(P)$ with four elements.
:::

## The field of the zeros

::: theorem thm:lpos-carlitz (The extensions of Carlitz) {lean="none: Mathlib has no Carlitz module"}
Let $P$ be monic and irreducible of degree $d$, and let $\Lambda_P \subseteq \bar F$ be the set of the zeros of $C_P(x)$.

1. $\Lambda_P$ is a vector space of dimension $1$ over the field $A/(P)$.
2. Let $\lambda \in \Lambda_P$ with $\lambda \neq 0$. Then $F(\lambda)$ contains $\Lambda_P$ and is a Galois extension of $F$ of degree $q^d - 1$. For each $b \in (A/P)^\times$ there is exactly one automorphism $\sigma_b$ with
$$ \sigma_b(\lambda) = C_b(\lambda) , $$ {#eq:lpos-carlitz-group}
and $b \mapsto \sigma_b$ is an isomorphism $(A/P)^\times \to \operatorname{Gal}(F(\lambda)/F)$.
3. The place $P$ is totally ramified in $F(\lambda)$. Each other monic irreducible polynomial $Q$ is unramified.
:::

::: proof
*Part 1.* The derivative of $C_P(x)$ is the constant $P \neq 0$. So $C_P(x)$ has $q^d$ different zeros. As in the proof of the lemma they form a vector space over $A/(P)$. This field has $q^d$ elements, and so the dimension is $1$.

*Part 2.* By part 1 the elements of $\Lambda_P$ are the $C_b(\lambda)$ with $b \in A$. They lie in $F(\lambda)$. So this field is the splitting field of a separable polynomial, and it is Galois over $F$. By the lemma
$$ \frac{C_P(x)}x = P + g_1x^{q - 1} + \dots + g_{d - 1}x^{q^{d - 1} - 1} + x^{q^d - 1} \qquad \text{with } P \mid g_i . $$ {#eq:lpos-carlitz-eisenstein}
This is an Eisenstein polynomial over the completion $F_P$. By @thm:lunr-eisenstein it is irreducible over $F_P$, so also over $F$, and the degree is $q^d - 1$.

Let $\sigma$ be an automorphism. Then $\sigma(\lambda) \in \Lambda_P$ is not $0$, so $\sigma(\lambda) = C_b(\lambda)$ with exactly one $b \in (A/P)^\times$. If $\tau(\lambda) = C_{b'}(\lambda)$, then
$$ \tau(\sigma(\lambda)) = \tau(C_b(\lambda)) = C_b(\tau(\lambda)) = C_{bb'}(\lambda) , $$
because $C_b(x)$ has its coefficients in $F$. So $\sigma \mapsto b$ is a homomorphism. It is injective, because $\sigma(\lambda)$ determines $\sigma$. Both groups have $q^d - 1$ elements. So it is an isomorphism, and $b \mapsto \sigma_b$ is the inverse.

*Part 3.* We saw that $F_P(\lambda)/F_P$ is totally ramified of degree $q^d - 1$. So there is one place over $P$, and $e = q^d - 1$. Let $Q \neq P$. Modulo $Q$ the derivative of $C_P(x)$ is the class of $P$, and this is not $0$. So $C_P(x)$ modulo $Q$ has $q^d$ different zeros in a finite extension $\ell$ of $A/(Q)$. Let $L$ be the unramified extension of $F_Q$ with the residue field $\ell$ (@thm:lunr-unramified). By Hensel's lemma each of these zeros lifts to a zero of $C_P(x)$ in $L$. So $L$ contains $q^d$ zeros, and these are all. Hence the completions of $F(\lambda)$ over $Q$ are contained in $L$ up to isomorphism, and they are unramified.
:::

The theorem and its proof are close to those for the cyclotomic field. Here are both side by side.

| Property | The field $\mathbb{Q}(\zeta_p)$ | The field $F(\Lambda_P)$ |
| --- | --- | --- |
| action | $n$ sends $x$ to $x^n$ | $a$ sends $x$ to $C_a(x)$ |
| Eisenstein polynomial | $\frac{(x + 1)^p - 1}x$ | $\frac{C_P(x)}x$ |
| group | $(\mathbb{Z}/p)^\times$, order $p - 1$ | $(A/P)^\times$, order $\lvert P \rvert - 1$ |
| Frobenius at another prime | $\zeta \mapsto \zeta^\ell$ | $\lambda \mapsto C_Q(\lambda)$ (@exr:lpos-frobenius) |
| infinity | the group $\{\pm1\}$ | the group $\mathbb{F}_q^\times$ (@exr:lpos-carlitz-infinity for $P = t$) |
| quadratic subfield | $\mathbb{Q}(\sqrt{\pm p})$ | $F(\sqrt{\pm P})$ for odd $q$ (@exr:lpos-reciprocity-again) |

In the last row the sign is $(-1)^{\frac{p - 1}2}$ on the left and $(-1)^{\deg P}$ on the right.

Each abelian extension of $\mathbb{Q}$ lies in a field of roots of unity. This is the theorem of Kronecker and Weber. Are the fields of Carlitz enough for $F$? In them $\infty$ is tamely ramified with the residue degree $1$, which we do not prove. So the answer is no: the extensions $\mathbb{F}_{q^n}(t)$ are unramified everywhere, and the extension by $y^p - y = t$ is wildly ramified at $\infty$. Hayes showed in 1974 that the fields of the zeros of all $C_a(x)$, the constants, and the same construction with $\frac1t$ in the place of $t$ together give all abelian extensions [@hayes1974]. The book [@rosen2002, Chapter 12] treats the fields of the zeros in detail.

::: check chk:lpos-carlitz
1. Let $q = 3$. Compute $C_{t^2 + 1}(x)$, and check part 3 of @lem:lpos-carlitz.
2. Let $P = t - c$ with $c \in \mathbb{F}_q$. Find $\Lambda_P$ and $F(\Lambda_P)$. Which kind of extension from A5 is it?
3. Multiply the three roots $\lambda$, $t\lambda + \lambda^2$ and $(t + 1)\lambda + \lambda^2$ of @eq:lpos-carlitz-cubic, and show that the product is $P$.
:::
