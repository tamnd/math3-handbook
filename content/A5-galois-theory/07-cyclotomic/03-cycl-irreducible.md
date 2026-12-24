---
title: Irreducibility over the rationals
---

A4 proved that $\Phi_p$ is irreducible for a prime $p$, by Eisenstein's criterion after a shift (@prop:irrt-cyclotomic-prime). The same shift handles prime powers (@lem:rcc-prime-power). For $n = 15$ no shift $x \mapsto x + a$ gives a polynomial of Eisenstein type, and A4 promised another proof. Here it is. It reduces modulo many primes, one at a time, and uses the Frobenius map at each.

::: theorem thm:cycl-irreducible (Cyclotomic polynomials are irreducible)
For every $n \geq 1$ the polynomial $\Phi_n$ is irreducible over $\mathbb{Q}$. So $\Phi_n$ is the minimal polynomial of each primitive $n$-th root of unity, and $[\mathbb{Q}(\zeta_n) : \mathbb{Q}] = \varphi(n)$.
:::

::: lean thm:cycl-irreducible
:::

The proof has three steps. Let $\zeta$ be a primitive $n$-th root of unity and $f$ its minimal polynomial over $\mathbb{Q}$. The first step puts $f$ in $\mathbb{Z}[x]$. The second shows that $\zeta^p$ is a root of $f$ for every prime $p \nmid n$. The third reaches every primitive root by a chain of such $p$-th powers.

::: proof
*Step 1.* Since $\Phi_n(\zeta) = 0$, $f$ divides $\Phi_n$ in $\mathbb{Q}[x]$. Write $\Phi_n = fg$ with $g \in \mathbb{Q}[x]$ monic. By @thm:cycl-integer-coeffs and @prop:pring-irreducible-over-fraction-field, $\Phi_n = (af)(a^{-1}g)$ with both factors in $\mathbb{Z}[x]$, for some $a \in \mathbb{Q}$. The leading coefficients $a$ and $a^{-1}$ are integers, so $a = \pm 1$, and $f, g \in \mathbb{Z}[x]$.

*Step 2.* Let $p$ be a prime with $p \nmid n$. We show $f(\zeta^p) = 0$. Suppose not. The number $\zeta^p$ is a primitive $n$-th root, so it is a root of $\Phi_n = fg$, and $g(\zeta^p) = 0$. Then $\zeta$ is a root of $g(x^p)$, so $f$ divides $g(x^p)$. As $f$ is monic, the quotient lies in $\mathbb{Z}[x]$.

Reduce modulo $p$, and write $\bar h$ for the image of $h$ in $\mathbb{F}_p[x]$. For $\bar g = \sum c_i x^i$, the Frobenius map (@prop:idom-frobenius-hom) and $c_i^p = c_i$ (@cor:idom-fermat) give
$$ \bar g(x)^p = \sum c_i^p x^{ip} = \bar g(x^p) . $$
So $\bar f$ divides $\bar g^p$. Let $h$ be an irreducible factor of $\bar f$, which has degree $\deg f \geq 1$. Then $h$ divides $\bar g$, so $h^2$ divides $\bar f\bar g = \bar\Phi_n$, which divides $x^n - 1$ in $\mathbb{F}_p[x]$. By @lem:irrt-squarefree, $h$ divides the derivative $nx^{n-1}$. But $n \neq 0$ in $\mathbb{F}_p$, so the only irreducible factor of $nx^{n-1}$ is $x$, and $x$ does not divide $x^n - 1$. This is a contradiction.

*Step 3.* Let $\zeta^a$ be any primitive $n$-th root, with $\gcd(a, n) = 1$. Write $a = p_1 p_2 \cdots p_r$ as a product of primes, none of which divides $n$. By step 2, $\zeta^{p_1}$ is a root of $f$. It is a primitive $n$-th root with minimal polynomial $f$, so step 2 applies to it, and $\zeta^{p_1p_2}$ is a root of $f$. After $r$ steps, $\zeta^a$ is a root of $f$. So $f$ has all $\varphi(n)$ roots of $\Phi_n$, and $f = \Phi_n$.
:::

The proof never reduces $\Phi_n$ itself to an irreducible polynomial modulo $p$. It could not, since some $\Phi_n$ factor modulo every prime.

::: pitfall pit:cycl-mod-p-test (The test modulo p does not apply)
The test of @thm:irrt-mod-p proves a primitive $f \in \mathbb{Z}[x]$ irreducible over $\mathbb{Q}$ when $f$ is irreducible modulo some prime that does not divide its leading coefficient. For $\Phi_8 = x^4 + 1$ there is no such prime, since $x^4 + 1$ factors modulo every prime (@exr:ffld-x4-plus-1). The proof above uses a different fact about each prime: the Frobenius map sends $\zeta$ to $\zeta^p$.
:::

::: example ex:cycl-phi15 (The field of the fifteenth roots)
By the theorem, $\Phi_{15}$ is irreducible of degree $\varphi(15) = 8$, and $[\mathbb{Q}(\zeta_{15}) : \mathbb{Q}] = 8$. The field contains $\zeta_{15}^5 = \zeta_3$ and $\zeta_{15}^3 = \zeta_5$, so it contains $\mathbb{Q}(\zeta_3)$ of degree 2 and $\mathbb{Q}(\zeta_5)$ of degree 4. Conversely $2 \cdot 5 - 3 \cdot 3 = 1$, so $\zeta_{15} = \zeta_{15}^{10}\zeta_{15}^{-9} = \zeta_3^2\zeta_5^{-3}$. So $\mathbb{Q}(\zeta_{15})$ is the compositum $\mathbb{Q}(\zeta_3)\mathbb{Q}(\zeta_5)$, and its degree $8 = 2 \cdot 4$ is the product of the degrees.
:::

::: check chk:cycl-irreducible
1. What is the degree of $\zeta_{12}$ over $\mathbb{Q}$? Of $\zeta_{20}$?
2. In step 2, why does $\zeta^p$ have the same minimal polynomial as $\zeta$ once we know it is a root of $f$?
3. Where does the proof use $p \nmid n$?
:::
