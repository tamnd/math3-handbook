---
title: Hasse's bound
---

The plan of the proof is short. The count $\#E(\mathbb{F}_q)$ is the size of the kernel of $\varphi - 1$. That size equals the degree of $\varphi - 1$, a number attached to each endomorphism. The degree behaves like the square of a length, so a Cauchy-Schwarz inequality bounds $\deg(\varphi - 1)$ in terms of $\deg \varphi = q$ and $\deg 1 = 1$.

## The degree of an endomorphism

Let $\psi \neq 0$ be an endomorphism of $E$. Since $\psi(-P) = -\psi(P)$, and $P$ and $-P$ are the only points with first coordinate $x(P)$, the value $x(\psi(P))$ depends only on $x(P)$. Chapter 9 shows that it is a rational function of $x(P)$.

::: definition def:ecff-degree (Degree and separability)
Let $\psi \neq 0$ be an endomorphism of $E$, and let $r = u/v$, with $u, v \in \overline{\mathbb{F}}_q[x]$ coprime, be the rational function with $x(\psi(P)) = r(x(P))$ whenever $P$ and $\psi(P)$ differ from $O$. The *degree* of $\psi$ is $\deg \psi = \max(\deg u, \deg v)$. The endomorphism $\psi$ is *separable* when the derivative $r'$ is not zero. We put $\deg 0 = 0$. These agree with the degree $[\overline{\mathbb{F}}_q(E) : \psi^*\overline{\mathbb{F}}_q(E)]$ and the separability of that extension used in [@silverman2009, Section III.4].
:::

For $\varphi$ the function is $r = x^q$, so $\deg \varphi = q$, and $r' = qx^{q-1} = 0$: Frobenius is not separable. For $y^2 = x^3 + ax + b$ the duplication formula of @prop:glaw-formulas gives
$$ x(2P) = \frac{x^4 - 2ax^2 - 8bx + a^2}{4(x^3 + ax + b)} , $$
so $\deg 2 = 4$ when $p \ge 5$. We take the following facts on credit.

::: proposition prop:ecff-degree (The degree facts)
Let $E$ be an elliptic curve over $\mathbb{F}_q$ and $\psi$, $\chi$ endomorphisms of $E$.

(a) $\deg(\psi\chi) = \deg \psi \cdot \deg \chi$, $\deg m = m^2$ for $m \in \mathbb{Z}$, $\deg \varphi = q$, and $\deg \psi \ge 1$ when $\psi \neq 0$.

(b) If $\psi \neq 0$, its kernel has at most $\deg \psi$ points, with equality when $\psi$ is separable. For integers $r$ and $s$ with $p \nmid r$, the endomorphism $r + s\varphi$ is separable.

(c) There is an endomorphism $\hat{\psi}$, the dual of $\psi$, with $\hat{\psi}\psi = \psi\hat{\psi} = \deg \psi$. Moreover $\widehat{\psi + \chi} = \hat{\psi} + \hat{\chi}$, $\widehat{\psi\chi} = \hat{\chi}\hat{\psi}$ and $\hat{m} = m$ for $m \in \mathbb{Z}$.

(d) If $p \nmid n$, then $E[n] \cong \mathbb{Z}/n \times \mathbb{Z}/n$. The group $E[p]$ is trivial or cyclic of order $p$.
:::

::: proof
Chapter 9 proves these facts from three cited results: the dual of an inseparable isogeny, the sum rule $\widehat{\psi + \chi} = \hat{\psi} + \hat{\chi}$, and the effect of a sum on the invariant differential. See [@silverman2009, Sections III.4 to III.6] for (a), (c) and (d), and [@silverman2009, Section III.5] for the separability of $r + s\varphi$ in (b).
:::

## Degree as a quadratic form

::: lemma lem:ecff-quadratic (Degree is a positive definite quadratic form)
For endomorphisms $\psi$ and $\chi$ put $B(\psi, \chi) = \deg(\psi + \chi) - \deg \psi - \deg \chi$. Then $B(\psi, \chi) = \hat{\psi}\chi + \hat{\chi}\psi$ as an integer, $B$ is symmetric and bilinear, and
$$ B(\psi, \chi)^2 \le 4 \deg \psi \deg \chi . $$ {#eq:ecff-cauchy-schwarz}
:::

::: proof
By @prop:ecff-degree (c),
$$ \deg(\psi + \chi) = (\hat{\psi} + \hat{\chi})(\psi + \chi) = \hat{\psi}\psi + \hat{\psi}\chi + \hat{\chi}\psi + \hat{\chi}\chi = \deg \psi + \hat{\psi}\chi + \hat{\chi}\psi + \deg \chi . $$
The middle step uses that composition distributes over addition: $\alpha(\beta + \gamma) = \alpha\beta + \alpha\gamma$ since $\alpha$ is a homomorphism, and $(\beta + \gamma)\alpha = \beta\alpha + \gamma\alpha$ by the definition of a sum. So $B(\psi, \chi) = \hat{\psi}\chi + \hat{\chi}\psi$. The three other terms are integers, so this endomorphism is an integer too. The formula is symmetric in $\psi$ and $\chi$, and linear in $\chi$, since $\widehat{\chi_1 + \chi_2} = \hat{\chi}_1 + \hat{\chi}_2$. Hence $B$ is bilinear.

For integers $r$ and $s$, bilinearity and $B(\psi, \psi) = \deg(2\psi) - 2\deg \psi = 2\deg \psi$ give
$$ 0 \le \deg(r\psi - s\chi) = r^2 \deg \psi - rs\,B(\psi, \chi) + s^2 \deg \chi . $$
The quadratic form $g(r, s)$ on the right is nonnegative on $\mathbb{Z}^2$. Since $g(r/t, s/t) = g(r, s)/t^2$, it is nonnegative on $\mathbb{Q}^2$, and by continuity on $\mathbb{R}^2$. If $\deg \psi = 0$, then $\psi = 0$ and both sides of @eq:ecff-cauchy-schwarz vanish. Otherwise put $s = 1$: the polynomial $g(r, 1)$ in $r$ has no two distinct real roots, so its discriminant $B(\psi, \chi)^2 - 4\deg \psi \deg \chi$ is at most 0.
:::

## The bound

::: theorem thm:ecff-hasse (Hasse's bound)
Let $E$ be an elliptic curve over $\mathbb{F}_q$. Then
$$ |q + 1 - \#E(\mathbb{F}_q)| \le 2\sqrt{q} . $$
:::

::: proof
By @prop:ecff-frobenius-hom (c), $E(\mathbb{F}_q)$ is the kernel of $\varphi - 1$. Since $\varphi \neq 1$ (it moves points outside $E(\mathbb{F}_q)$), @prop:ecff-degree (b) with $r = -1$ and $s = 1$ shows that the endomorphism $\varphi - 1$ is separable. So $\#E(\mathbb{F}_q) = \deg(\varphi - 1)$. By the definition of $B$, bilinearity and @prop:ecff-degree (a),
$$ \deg(\varphi - 1) = \deg \varphi + \deg(-1) + B(\varphi, -1) = q + 1 - B(\varphi, 1) . $$
Hence $a = q + 1 - \#E(\mathbb{F}_q) = B(\varphi, 1)$. Now @eq:ecff-cauchy-schwarz with $\psi = \varphi$ and $\chi = 1$ gives $a^2 \le 4q \cdot 1$.
:::

This is **Hasse's bound**. For a prime $q = p$ the inequality is strict, since $a^2 = 4p$ would make $4p$ a square. For $q = p^2$ equality can occur. The curve $y^2 = x^3 - x$ has 16 points over $\mathbb{F}_9$, so $a = 10 - 16 = -6 = -2\sqrt{9}$.

The proof also shows what $a$ is. Since $a = B(\varphi, 1)$, the formula of @lem:ecff-quadratic gives the next lemma.

::: lemma lem:ecff-char-poly (The polynomial of Frobenius)
Let $E$ be an elliptic curve over $\mathbb{F}_q$ with trace $a$. Then $\varphi + \hat{\varphi} = a$ and
$$ \varphi^2 - a\varphi + q = 0 $$ {#eq:ecff-char-poly}
as endomorphisms. For integers $r$ and $s$, $\deg(r + s\varphi) = r^2 + ars + qs^2$.
:::

::: proof
By @lem:ecff-quadratic, $a = B(\varphi, 1) = \hat{\varphi} \cdot 1 + \hat{1} \cdot \varphi = \hat{\varphi} + \varphi$. Multiply $\hat{\varphi} = a - \varphi$ on the right by $\varphi$. Since $\hat{\varphi}\varphi = \deg \varphi = q$, this gives $q = a\varphi - \varphi^2$. For the last claim, bilinearity gives $\deg(r + s\varphi) = r^2 \deg 1 + rs\,B(1, \varphi) + s^2 \deg \varphi = r^2 + ars + qs^2$.
:::

For $y^2 = x^3 + x + 1$ over $\mathbb{F}_5$ this reads $\varphi^2 + 3\varphi + 5 = 0$. On the point $(0, 1)$: $\varphi(0, 1) = (0, 1)$, so the left side is $(1 + 3 + 5)(0, 1) = 9(0, 1) = O$, as the group has order 9.

## The distribution of the errors

Hasse's bound puts $a_p/(2\sqrt{p})$ in $[-1, 1]$, so $a_p = 2\sqrt{p}\cos\theta_p$ for an angle $\theta_p \in [0, \pi]$. Mikio Sato and John Tate conjectured around 1963 how these angles are spread. For a curve over $\mathbb{Q}$ without complex multiplication, the values $\cos\theta_p$ should have the density $\tfrac{2}{\pi}\sqrt{1 - t^2}$ on $[-1, 1]$. This is the Sato-Tate theorem. Its proof was completed in 2011 by Barnet-Lamb, Geraghty, Harris and Taylor, after work of Clozel, Harris, Shepherd-Barron and Taylor. The curve $y^2 + y = x^3 - x$ has no complex multiplication, and @fig:ecff-sato-tate compares its values with the semicircle.

::: figure fig:ecff-sato-tate {fig=t4-ecff-sato-tate width=0.85}
A histogram of the 1228 values $a_p/(2\sqrt{p})$ of @fig:ecff-counts in ten bins of width $0.2$, scaled to area 1, beside the semicircle density $\tfrac{2}{\pi}\sqrt{1 - t^2}$.
:::

::: check chk:ecff-hasse
1. Which integers can be $\#E(\mathbb{F}_7)$ by Hasse's bound?
2. Compute $\deg(1 + \varphi)$ for a curve over $\mathbb{F}_q$ with trace $a$, and compare it with $\#E(\mathbb{F}_q)$.
3. For $y^2 = x^3 - x$ over $\mathbb{F}_7$, write the relation @eq:ecff-char-poly.
:::
