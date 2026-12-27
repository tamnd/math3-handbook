---
title: Every curve over the complex numbers is a torus
---

Every pair $g_2, g_3$ with $g_2^3 - 27g_3^2 \neq 0$ comes from a lattice (@thm:ell-uniformization). N5 states this theorem, and G6, Section 10.6 proves it. This section applies it to any Weierstrass equation.

## The lattice form of a Weierstrass equation

Let $E$ be an elliptic curve over $\mathbb{C}$ with Weierstrass coefficients $[a_1, a_2, a_3, a_4, a_6]$ (@def:glaw-elliptic-curve). Completing the square with $\eta = 2y + a_1x + a_3$ gives $\eta^2 = 4x^3 + b_2x^2 + 2b_4x + b_6$ (@eq:glaw-square). Put $x = X - b_2/12$. In powers of $X$, the coefficient of $X^2$ is $-b_2 + b_2 = 0$, that of $X$ is $b_2^2/12 - b_2^2/6 + 2b_4 = -c_4/12$, and the constant is
$$ -\frac{4b_2^3}{1728} + \frac{b_2^3}{144} - \frac{b_2b_4}{6} + b_6 = \frac{b_2^3 - 36b_2b_4 + 216b_6}{216} = -\frac{c_6}{216} . $$
So the substitution
$$ X = x + \frac{b_2}{12} , \qquad Y = 2y + a_1x + a_3 $$ {#eq:ctor-to-lattice}
turns $E$ into the lattice form
$$ Y^2 = 4X^3 - g_2X - g_3 , \qquad g_2 = \frac{c_4}{12} , \quad g_3 = \frac{c_6}{216} . $$ {#eq:ctor-g2-g3}
Since $27 \cdot 1728 = 46656 = 216^2$, @eq:glaw-identities gives $g_2^3 - 27g_3^2 = (c_4^3 - c_6^2)/1728 = \Delta \neq 0$. For $y^2 + y = x^3 - x$, with coefficients $[0, 0, 1, -1, 0]$, we get $b_2 = 0$, $b_4 = -2$, $b_6 = 1$, $c_4 = 48$ and $c_6 = -216$. So $X = x$, $Y = 2y + 1$, and
$$ Y^2 = 4X^3 - 4X + 1 , \qquad g_2 = 4 , \quad g_3 = -1 , \quad \Delta = 64 - 27 = 37 . $$ {#eq:ctor-37a}

## Homothetic lattices and the two j-invariants

::: definition def:ctor-homothetic (Homothetic lattices)
Two lattices $\Lambda$ and $\Lambda'$ are **homothetic lattices** if $\Lambda' = c\Lambda$ for some $c \in \mathbb{C}^\times$.
:::

N5 calls such lattices *similar*, and $\Lambda_\tau = \mathbb{Z} + \mathbb{Z}\tau$ and $\Lambda_{\tau'}$ are similar exactly when $\tau' = g\tau$ with $g \in \mathrm{SL}_2(\mathbb{Z})$ (@prop:ell-similar-lattices). Multiplication by $c$ turns the lattice by $\arg c$ and stretches it by $|c|$ (@fig:ctor-homothety). By @eq:ell-scaling, $g_2(c\Lambda) = c^{-4}g_2(\Lambda)$ and $g_3(c\Lambda) = c^{-6}g_3(\Lambda)$, so $j(c\Lambda) = j(\Lambda)$.

::: figure fig:ctor-homothety {fig=t4-ctor-homothety width=0.9}
The square lattice $\Lambda = \varpi(\mathbb{Z} + \mathbb{Z}i)$, with $\varpi = \pi/M(\sqrt2, 1) \approx 2.622058$, of $y^2 = x^3 - x$ (open dots) and $u\Lambda$ with $u = (1 + i)/2$ (filled dots), the lattice of $y^2 = x^3 + 4x$. The map $z \mapsto uz$ turns the shaded square of $\Lambda$ by $45$ degrees and shrinks it by $|u| = 1/\sqrt2$.
:::

::: theorem thm:ctor-j-agree (The two j-invariants agree)
Let $E$ be an elliptic curve over $\mathbb{C}$ with a Weierstrass equation. Exactly one lattice $\Lambda$ has $g_2(\Lambda) = c_4/12$ and $g_3(\Lambda) = c_6/216$. The map
$$ \psi(z) = \Big( x, \ \frac{\wp'(z) - a_1x - a_3}{2} \Big) , \quad x = \wp(z) - \frac{b_2}{12} , \qquad \psi(0) = O , $$
is a bijection and a group isomorphism from $\mathbb{C}/\Lambda$ onto $E(\mathbb{C})$. Moreover $j(\Lambda) = j(E)$.
:::

::: proof
@thm:ell-uniformization gives a lattice with these invariants, since $\Delta \neq 0$. By @prop:ell-torus-curve and @eq:ell-group-law, $\Phi(z) = (\wp(z), \wp'(z))$ is a bijection and an isomorphism from $\mathbb{C}/\Lambda$ onto @eq:ctor-g2-g3, and $\psi$ is $\Phi$ followed by the inverse of @eq:ctor-to-lattice. That substitution is projective, fixes $O = [0 : 1 : 0]$ and maps lines to lines, so it respects the group law of @def:glaw-group. By @eq:ell-j, $j(\Lambda) = 1728g_2^3/\Delta = c_4^3/\Delta$, which is $j(E)$ by @eq:glaw-j.

Uniqueness. Let $\Lambda'$ have the same $g_2$, $g_3$. Writing $\Lambda = \omega_1\Lambda_\tau$ and $\Lambda' = \omega_1'\Lambda_{\tau'}$, we get $j(\tau) = j(\tau')$. So $\tau' = g\tau$ with $g \in \mathrm{SL}_2(\mathbb{Z})$ by @thm:ell-uniformization, and $\Lambda' = c\Lambda$ by @prop:ell-similar-lattices. Then $g_2 = c^{-4}g_2$ and $g_3 = c^{-6}g_3$. If $g_2g_3 \neq 0$, then $c^2 = 1$, and $-\Lambda = \Lambda$ gives $\Lambda' = \Lambda$. If $g_3 = 0$, then $c^4 = 1$. Here $i\Lambda_i = \Lambda_i$ gives $g_3(\Lambda_i) = -g_3(\Lambda_i) = 0$, so $j(\Lambda_i) = 1728 = j(\Lambda)$. As above $\Lambda$ is homothetic to $\Lambda_i$, so $i\Lambda = \Lambda$ and $c\Lambda = \Lambda$. If $g_2 = 0$, then $c^6 = 1$. With $\rho = e^{2\pi i/3}$ we have $\rho\Lambda_\rho = \Lambda_\rho$, so $g_2(\Lambda_\rho) = 0$, and $\Lambda$ is homothetic to $\Lambda_\rho$. The sixth roots of unity are the powers of $-\rho$, so again $c\Lambda = \Lambda$.
:::

We call $\Lambda$ the lattice of $E$, and pass freely between $P \in E(\mathbb{C})$ and $z$ with $\psi(z) = P$. For $y^2 + y = x^3 - x$, $\psi(z) = (\wp(z), (\wp'(z) - 1)/2)$.

## Isomorphic curves

::: proposition prop:ctor-homothetic-iso (Isomorphic curves come from homothetic lattices)
Let $E$ and $E'$ be elliptic curves over $\mathbb{C}$ with lattices $\Lambda$ and $\Lambda'$. The following are equivalent:

1. $E$ and $E'$ are isomorphic by an admissible change of variables;
2. $j(E) = j(E')$;
3. $\Lambda$ and $\Lambda'$ are homothetic.

If the change $[u, r, s, t]$ takes $E$ to $E'$, then $\Lambda' = u\Lambda$.
:::

::: proof
Statements 1 and 2 are equivalent by @thm:glaw-j-classifies, since $\mathbb{C}$ is algebraically closed of characteristic 0. By @thm:ctor-j-agree, $j(E) = j(\Lambda)$ and $j(E') = j(\Lambda')$. Homothetic lattices have the same $j$, and the uniqueness step above shows the converse. For the last claim, @prop:glaw-delta-scale gives $c_4' = u^{-4}c_4$ and $c_6' = u^{-6}c_6$, which are the invariants of $u\Lambda$ by @eq:ell-scaling. Uniqueness gives $\Lambda' = u\Lambda$.
:::

For example, $y^2 = x^3 - x$ and $y^2 = x^3 + 4x$ both have $j = 1728$. The change $x = u^2x'$, $y = u^3y'$ takes $y^2 = x^3 + ax$ to $y'^2 = x'^3 + (a/u^4)x'$. From $a = -1$ to $4$ we need $u^4 = -1/4$, and $u = (1 + i)/2$ works. So the curves are isomorphic over $\mathbb{Q}(i)$, with lattices differing by $u$ (@fig:ctor-homothety). They are not isomorphic over $\mathbb{R}$, since no real $u$ has $u^4 < 0$.

## Computing the invariants

@sec:ctor-periods finds the lattice of a curve. The way back is a sum. The Eisenstein sums converge slowly, but their expansions in $q = e^{2\pi i\tau}$ converge fast [@serre1973, Chapter VII]. For the lattice $\omega_1\Lambda_\tau$ they read
$$ g_2 = \frac{(2\pi/\omega_1)^4}{12}\Big(1 + 240\sum_{n \geq 1}\sigma_3(n)q^n\Big) , \qquad g_3 = \frac{(2\pi/\omega_1)^6}{216}\Big(1 - 504\sum_{n \geq 1}\sigma_5(n)q^n\Big) , $$ {#eq:ctor-q-series}
where $\sigma_k(n)$ is the sum of the $k$th powers of the divisors of $n$.

::: algorithm alg:ctor-invariants (The invariants of a curve and of a lattice)
Input: a Weierstrass equation $[a_1, a_2, a_3, a_4, a_6]$, or a basis $\omega_1, \omega_2$ of a lattice.
1. From the equation: $b_2, b_4, b_6 \gets a_1^2 + 4a_2, \ 2a_4 + a_1a_3, \ a_3^2 + 4a_6$
2. | $c_4 \gets b_2^2 - 24b_4$; $c_6 \gets -b_2^3 + 36b_2b_4 - 216b_6$; return $c_4/12$, $c_6/216$
3. From the lattice: reduce the basis until $|\tau| \geq 1$ and $|\operatorname{Re}\tau| \leq \tfrac12$, so $|q| \leq e^{-\pi\sqrt3} < 0.005$
4. | sum the series of @eq:ctor-q-series until $n^6|q|^n < 10^{-18}$
:::

A dozen terms reach the precision of a double. In the package `torus`, `Invariants` and `LatticeInvariants` carry out the two halves. Tests compare the series with the direct sums of N5, check $g_3 = 0$ for $\mathbb{Z} + \mathbb{Z}i$, and recover $g_2$, $g_3$ within $10^{-11}$ from the bases of @sec:ctor-periods for five curves.

::: check chk:ctor-uniformization
1. Find $g_2$, $g_3$, $\Delta$ and $j$ of $y^2 = x^3 - 2$ from its $c_4$ and $c_6$.
2. Are the lattices of $y^2 = x^3 + 1$ and $y^2 = x^3 - 2$ homothetic? Over which field are the curves isomorphic?
3. If $\Lambda' = 2i\Lambda$, express $g_2(\Lambda')$ and $g_3(\Lambda')$ through $g_2(\Lambda)$ and $g_3(\Lambda)$.
:::
