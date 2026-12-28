---
title: Residues and the trace on a curve
---

## H¹ by principal parts

The trace $H^n(X, \omega^\circ_X) \to k$ came from a choice inside a proof. For curves we can write it down. In this section $k$ is an algebraically closed field of any characteristic, and $C$ is an integral smooth projective curve over $k$ with the function field $K$ and the generic point $\eta$. The letter $P$ always denotes a closed point of $C$. We write $\Omega = \Omega_C = \omega_C$, and $\Omega_K$ for its stalk at $\eta$, the rational forms.

Let $\mathcal{E}$ be a locally free sheaf of finite rank on $C$. The stalk $\mathcal{E}_\eta$ is a vector space over $K$, and each $\mathcal{E}_P$ is a subgroup of it. The *principal part* of $e \in \mathcal{E}_\eta$ at $P$ is its class in $\mathcal{E}_\eta/\mathcal{E}_P$. For $\mathcal{E} = \mathcal{O}_C$ it records the polar terms of a function at $P$.

::: proposition prop:sdua-repartitions (Cohomology by principal parts) {lean="none: not in Mathlib at the pinned version"}
Let $C$ be an integral smooth projective curve over an algebraically closed field, and $\mathcal{E}$ a locally free sheaf of finite rank on $C$. There is an exact sequence
$$ 0 \to H^0(C, \mathcal{E}) \to \mathcal{E}_\eta \to \bigoplus_{P \in C} \mathcal{E}_\eta/\mathcal{E}_P \xrightarrow{\ \delta\ } H^1(C, \mathcal{E}) \to 0 . $$ {#eq:sdua-repartitions}
It is natural in $\mathcal{E}$.
:::

::: proof
Let $\mathcal{E}_\eta$ also denote the constant sheaf. The sheaf $\mathcal{Q} = \mathcal{E}_\eta/\mathcal{E}$ has the stalk $\mathcal{E}_\eta/\mathcal{E}_P$ at $P$ and the stalk $0$ at $\eta$. A section of $\mathcal{E}_\eta$ lies in $\mathcal{E}_P$ for all but finitely many $P$. So the sections of $\mathcal{Q}$ on an open set $U$ are the elements of $\bigoplus_{P \in U} \mathcal{E}_\eta/\mathcal{E}_P$. This shows that $\mathcal{Q}$ is flasque. The constant sheaf is flasque, because $C$ is irreducible. So $0 \to \mathcal{E} \to \mathcal{E}_\eta \to \mathcal{Q} \to 0$ is a flasque resolution, and its global sections compute $H^\bullet(C, \mathcal{E})$ by @thm:drvf-flasque. $\square$
:::

So $H^1(C, \mathcal{E})$ is the obstacle to the problem of Mittag-Leffler: we prescribe principal parts at finitely many points and ask for a global section with these parts (@fig:sdua-repartition). For $\mathcal{E} = \mathcal{O}_C(D)$ the group is the quotient $\mathcal{R}/(\mathcal{R}(D) + K)$ of the [[repartition|repartitions]] of G7 (@def:cdiv-repartition).

::: figure fig:sdua-repartition {fig=g14-sdua-repartition width=0.95}
Principal parts at three points of a curve. They are an element of $\bigoplus_P K/\mathcal{O}_{C, P}$. The global functions give some of these elements, and the others give the classes in $H^1(C, \mathcal{O}_C)$.
:::

## Residues in every characteristic

Let $t$ be a local parameter at $P$. Then $\Omega_{C, P} = \mathcal{O}_{C, P}dt$ and $\Omega_K = K dt$. The completion of $\mathcal{O}_{C, P}$ is $k[[t]]$, so $K \subset k((t))$. For $\omega = h \, dt$ and $h = \sum_i a_it^i$ the [[residue-of-differential|residue]] is
$$ \operatorname{Res}_P\omega = a_{-1} . $$ {#eq:sdua-residue}
It is $0$ for $\omega \in \Omega_{C, P}$, so it depends only on the principal part of $\omega$.

The residue does not depend on $t$. Let $s$ be another parameter, $t = c_1s + c_2s^2 + \cdots$ with $c_1 \neq 0$. Write $\frac{dt}{ds} = c_1 + 2c_2s + \cdots$ for the derivative of the series. Then $dt = \frac{dt}{ds}ds$ in $\Omega_K$. Indeed, for each $n$ the difference of $t$ and $c_1s + \cdots + c_ns^n$ lies in $s^{n+1}\mathcal{O}_{C, P}$, so its differential lies in $s^n\Omega_{C, P}$. So the two sides agree up to every power of $s$.

Let $h = \sum_i a_it^i$ as before. The terms with $i \geq 0$ add up to a power series in $s$, and they give nothing. Only finitely many terms are left. So by linearity we need the coefficient of $s^{-1}$ in $t^i\frac{dt}{ds}$ for $i < 0$. For $i = -1$ write $t = sv$ with $v(0) \neq 0$. Then $\frac{1}{t}\frac{dt}{ds} = \frac{1}{s} + \frac{1}{v}\frac{dv}{ds}$, and the coefficient is $1$. For $i \leq -2$ it must be $0$. It is a polynomial with integer coefficients in $c_1^{-1}, c_1, c_2, \dots$, the same one over every field. So we compute it over the ring $\mathbb{Z}[c_1^{\pm 1}, c_2, \dots]$ with variables $c_j$. There $(i + 1)t^i\frac{dt}{ds} = \frac{d}{ds}t^{i+1}$, and a derivative has no term $s^{-1}$. The ring has no zero divisors and $i + 1 \neq 0$, so the coefficient is $0$. In characteristic $p$ we could not divide by $i + 1$ directly. The detour over $\mathbb{Z}$ makes this possible.

::: example ex:sdua-residues (One form, three characteristics)
Let $\omega = \frac{dz}{z^3 - z}$ on $\mathbb{P}^1_k$. If $\operatorname{char} k \neq 2$, it has simple poles at $0$, $1$ and $-1$. At $a$ the residue is $\frac{1}{3a^2 - 1}$. At $\infty$ with $u = 1/z$ we get $\omega = -\frac{u\,du}{1 - u^2}$, and there is no pole.

| characteristic | $\operatorname{Res}_0$ | $\operatorname{Res}_1$ | $\operatorname{Res}_{-1}$ | sum |
| --- | --- | --- | --- | --- |
| $0$ | $-1$ | $\frac{1}{2}$ | $\frac{1}{2}$ | $0$ |
| $3$ | $-1$ | $-1$ | $-1$ | $-3 = 0$ |
| $5$ | $-1$ | $3$ | $3$ | $5 = 0$ |

In characteristic $2$ the points $1$ and $-1$ are one point with a pole of order $2$. The residues are $1$ at $0$ and $1$ at the double pole, with the sum $2 = 0$.
:::

On $\mathbb{P}^1$ the sum of the residues is always $0$. By partial fractions each form is a linear combination of $z^j\,dz$ with $j \geq 0$ and $\frac{dz}{(z - a)^j}$ with $j \geq 1$. The first form has a pole only at $\infty$, where it is $-u^{-j-2}du$ with the residue $0$. For $j \geq 2$ the second form has a pole only at $a$, with the residue $0$. For $j = 1$ the residues are $1$ at $a$ and $-1$ at $\infty$.

## The trace of a form

To carry this to $C$, we take a map to $\mathbb{P}^1$ and add up over its fibres. Let $K/F$ be a finite separable extension of function fields of curves. By @prop:smo-fields we have $\Omega_K = K \otimes_F \Omega_F$. The **trace of differentials** is the map
$$ \operatorname{Tr} : \Omega_K \to \Omega_F , \qquad \operatorname{Tr}(h\theta) = \operatorname{Tr}_{K/F}(h)\,\theta \quad \text{for } h \in K, \ \theta \in \Omega_F . $$ {#eq:sdua-trace}

::: lemma lem:sdua-trace-residue (Trace and residue) {lean="none: not in Mathlib at the pinned version"}
Let $f : C \to \mathbb{P}^1_k$ be a nonconstant morphism such that $K$ is separable over $F = k(\mathbb{P}^1)$. Then for each closed point $Q \in \mathbb{P}^1$ and each $\omega \in \Omega_K$
$$ \sum_{f(P) = Q} \operatorname{Res}_P\omega = \operatorname{Res}_Q\operatorname{Tr}(\omega) . $$ {#eq:sdua-trace-residue}
:::

::: proof
*The points over $Q$.* Let $A = \mathcal{O}_{\mathbb{P}^1, Q}$ with a parameter $u$, and let $B$ be the integral closure of $A$ in $K$. By @prop:dede-closure $B$ is a Dedekind domain and a finitely generated $A$-module, so it is free of rank $[K : F]$. The points $P$ over $Q$ correspond to the maximal ideals $\mathfrak{m}$ of $B$, with $\mathcal{O}_{C, P} = B_\mathfrak{m}$. Indeed, for such a $P$ the ring $\mathcal{O}_{C, P}$ contains $A$ and is integrally closed, so it contains $B$, and it contains $B_\mathfrak{m}$ for some $\mathfrak{m}$. Both are discrete valuation rings of $K$, so they are equal. Conversely, let $\mathfrak{m}$ be given. By @thm:vlc-proper the morphism $\operatorname{Spec} K \to C$ extends to $\operatorname{Spec} B_\mathfrak{m}$. Let $P$ be the image of the closed point. Then $\mathcal{O}_{C, P} \subseteq B_\mathfrak{m}$ is a local homomorphism, so $P \neq \eta$ and the rings are equal. The two morphisms $\operatorname{Spec} B_\mathfrak{m} \to \mathbb{P}^1$, through $C$ and through $\operatorname{Spec} A$, agree at the generic point, so they are equal. This gives $f(P) = Q$.

*Completion.* Let $\hat{A} = k[[u]]$ and $u B = \prod_P \mathfrak{m}_P^{e_P}$. By the Chinese remainder theorem $B/u^mB = \prod_P \mathcal{O}_{C, P}/\mathfrak{m}_P^{me_P}$. In the limit $B \otimes_A \hat{A} = \prod_P k[[t_P]]$ with parameters $t_P$ (@prop:acmp-tensor). So $K \otimes_F k((u)) = \prod_P k((t_P))$, and $\operatorname{Tr}_{K/F}(h)$ is the sum of the traces of $h$ from $k((t_P))$ to $k((u))$. Therefore it is enough to show for one point, with $t = t_P$ and $e = e_P$, that
$$ \operatorname{Res}_t(h \, du) = \operatorname{Res}_u(\operatorname{Tr}(h)\,du) \qquad \text{for all } h \in k((t)) . $$ {#eq:sdua-local-trace}
Here $u = c_et^e + c_{e+1}t^{e+1} + \cdots$ with $c_e \neq 0$, and $du = \frac{du}{dt}dt$ with the derivative of this series, by the argument for $dt$ above. The powers $1, t, \dots, t^{e-1}$ are a basis of $k[[t]]$ over $k[[u]]$ and of $k((t))$ over $k((u))$.

*The local claim.* For $h \in k[[t]]$ both sides are $0$, because then $\operatorname{Tr}(h) \in k[[u]]$. By linearity we may take $h = t^i$ with $i < 0$. Again both sides are given by polynomials with integer coefficients in $c_e^{-1}, c_e, c_{e+1}, \dots$. For the right side this holds because over $R = \mathbb{Z}[c_e^{\pm 1}, c_{e+1}, \dots]$ the powers $1, t, \dots, t^{e-1}$ are a basis of $R((t))$ over $R((u))$ too. So it is enough to prove the claim over a field $L$ of characteristic $0$ that contains $R$ and an $e$-th root of $c_e$. Over $L$ there is a parameter $\tau = c_e^{1/e}t(1 + \cdots)$ with $\tau^e = u$, by the binomial series. The residue does not depend on the parameter. Both sides vanish on $L[[\tau]]$, so let $h = \tau^j$ with $j < 0$. In the basis $1, \tau, \dots, \tau^{e-1}$ we see that $\operatorname{Tr}(\tau^j) = eu^{j/e}$ if $e$ divides $j$, and $\operatorname{Tr}(\tau^j) = 0$ otherwise. So $\operatorname{Res}_u(\operatorname{Tr}(\tau^j)du)$ is $e$ for $j = -e$, and it is $0$ for the other $j$. And $\tau^jdu = e\tau^{j+e-1}d\tau$ has the same residue. $\square$
:::

::: example ex:sdua-trace (Two traces)
Let $f : \mathbb{P}^1 \to \mathbb{P}^1$ be given by $u = z^2$, with $\operatorname{char} k \neq 2$, and $\omega = \frac{3z + 1}{z^2 - 1}dz$. The residues at $1$ and $-1$ are $2$ and $1$. We have $dz = \frac{du}{2z}$, and the trace of a function adds its values at $z$ and $-z$. So
$$ \operatorname{Tr}(\omega) = \Bigl(\frac{3z + 1}{2z(z^2 - 1)} + \frac{-3z + 1}{-2z(z^2 - 1)}\Bigr)du = \frac{3\,du}{u - 1} , $$
with the residue $3 = 2 + 1$ at $u = 1$ (@fig:sdua-residues).

Now let $u = z^2 + z^3$ and $\omega = z^{-3}du = (2z^{-2} + 3z^{-1})dz$. Over $u = 0$ lie the points $z = 0$ and $z = -1$, with the residues $3$ and $0$. The element $w = 1/z$ satisfies $w^3 - \frac{1}{u}w - \frac{1}{u} = 0$. So $\operatorname{Tr}(w) = 0$, and $\operatorname{Tr}(w^3) = \frac{1}{u}\operatorname{Tr}(w) + \frac{3}{u} = \frac{3}{u}$, with the residue $3$. This is true in characteristic $2$ as well. There the ramification at $z = 0$ is wild: $u$ is not a square of a parameter.
:::

::: figure fig:sdua-residues {fig=g14-sdua-residues width=0.95}
The map $z \mapsto z^2$ and the two points over $Q = 1$. The residues of $\omega = \frac{3z + 1}{z^2 - 1}dz$ at the points over $Q$ add up to the residue of $\operatorname{Tr}(\omega)$ at $Q$.
:::

## The residue theorem

::: theorem thm:sdua-residues (Residues and the trace) {lean="none: not in Mathlib at the pinned version"}
Let $C$ be an integral smooth projective curve over an algebraically closed field $k$, with the function field $K$.

1. For each rational form $\omega \in \Omega_K$ we have $\sum_{P \in C}\operatorname{Res}_P\omega = 0$.
2. The map $\operatorname{res} : H^1(C, \Omega_C) \to k$ that sends the class of the principal parts $(\omega_P)_P$ to $\sum_P\operatorname{Res}_P\omega_P$ is a well-defined isomorphism.
3. The sheaf $\Omega_C$ with the trace $\operatorname{res}$ is a dualizing sheaf of $C$. For each locally free sheaf $\mathcal{E}$ of finite rank the pairing
$$ H^0(C, \mathcal{E}^\vee \otimes \Omega_C) \times H^1(C, \mathcal{E}) \to k , \qquad \bigl(\varphi, (e_P)_P\bigr) \mapsto \sum_P\operatorname{Res}_P\varphi(e_P) , $$ {#eq:sdua-residue-pairing}
is perfect.
:::

::: proof

1. The space $\Omega_K$ has dimension $1$ over $K$, and it is generated by differentials. So there is a $z \in K$ with $dz \neq 0$. Then $\Omega_{K/k(z)} = 0$, and $K/k(z)$ is finite and separable by @prop:smo-fields. By @thm:vlc-extend $z$ defines a morphism $f : C \to \mathbb{P}^1$. By @lem:sdua-trace-residue the sum of the residues of $\omega$ is the sum of the residues of $\operatorname{Tr}(\omega)$ on $\mathbb{P}^1$, and this is $0$.
2. We use @eq:sdua-repartitions for $\mathcal{E} = \Omega_C$. The sum of the residues is defined on $\bigoplus_P \Omega_K/\Omega_{C, P}$, and by part 1 it is $0$ on the image of $\Omega_K$. So $\operatorname{res}$ is well defined. It is not $0$: take the principal part $\frac{dt}{t}$ at one point. By @cor:sdua-smooth the space $H^1(C, \Omega_C)$ is dual to $H^0(C, \mathcal{O}_C)$, which is $k$ by @cor:sfin-functions. So $\operatorname{res}$ is an isomorphism.
3. By @cor:sdua-smooth $\Omega_C$ has a trace $\operatorname{tr}$ that makes it a dualizing sheaf. This is a nonzero linear form on the space $H^1(C, \Omega_C)$ of dimension $1$. So $\operatorname{res} = c \cdot \operatorname{tr}$ with $c \in k^\times$, and $\operatorname{res}$ gives perfect pairings too. For $\mathcal{F} = \mathcal{E}$ the pairing sends $(\varphi, \beta)$ to $\operatorname{res}(\varphi_\ast(\beta))$. Since @eq:sdua-repartitions is natural, this is the stated formula. $\square$
:::

So a family of principal parts $(e_P)$ of $\mathcal{E}$ comes from a rational section if and only if $\sum_P\operatorname{Res}_P\varphi(e_P) = 0$ for all global $\varphi : \mathcal{E} \to \Omega_C$. For $\mathcal{E} = \mathcal{O}_C(D)$ this says that $h^1(\mathcal{O}_C(D)) = h^0(\Omega_C(-D))$, the duality inside the theorem of Riemann and Roch (@thm:cdiv-riemann-roch). G7 proved part 1 in characteristic $0$ (@prop:cdiv-residues).

::: example ex:sdua-elliptic (A class with one entry)
Let $\operatorname{char} k \neq 2$, let $C$ be the elliptic curve $y^2 = x^3 - x$ with its point $O$ at infinity, and $\omega = \frac{dx}{y}$. From $2y\,dy = (3x^2 - 1)dx$ we see that also $\omega = \frac{2\,dy}{3x^2 - 1}$. Away from $O$ the sheaf $\Omega_C$ is generated by $dx$ where $y \neq 0$, and by $dy$ where $3x^2 - 1 \neq 0$. One of the two holds at each point, because $x^3 - x$ has no double root. So $\omega$ has no zeros and no poles away from $O$.

A parameter at $O$ is $w = x/y$. From the equation $x = w^{-2} + \cdots$ and $y = w^{-3} + \cdots$, where the dots stand for higher powers of $w$. So $\omega = (-2 + \cdots)dw$ has no zero and no pole at $O$ either, and $\Omega_C = \mathcal{O}_C\omega$.

Take the family with the one principal part $w^{-1}\omega$ at $O$ and $0$ elsewhere. Its residue is $-2 \neq 0$, so its class generates $H^1(C, \Omega_C)$. Now $\omega$ is an isomorphism $\mathcal{O}_C \to \Omega_C$. So the principal part $w^{-1}$ at $O$ generates $H^1(C, \mathcal{O}_C) \cong k$. In other words, no function on $C$ has a simple pole at $O$ and no other pole. The functions $x$ and $y$ have poles of order $2$ and $3$.
:::

::: example ex:sdua-canonical-extension (One extension on each curve)
On the curve $C$ of this section we have $\operatorname{Ext}^1(\mathcal{O}_C, \Omega_C) = H^1(C, \Omega_C) \cong k$, by the residue. So up to a factor in $k^\times$ there is one extension
$$ 0 \to \Omega_C \to \mathcal{V} \to \mathcal{O}_C \to 0 $$ {#eq:sdua-canonical-extension}
that does not split. For $C = \mathbb{P}^1$ it is $\mathcal{V} = \mathcal{O}(-1)^2$, from @ex:sdua-ext-extension. To build it from residues, choose a point $P$ and a parameter $t$. The sections of $\mathcal{V}$ on $U$ are the pairs $(\theta, a)$ of a rational form and a function $a \in \mathcal{O}_C(U)$ such that $\theta$ is regular on $U \setminus \{P\}$ and, if $P \in U$, $\theta - a\frac{dt}{t}$ is regular at $P$. A lift of the section $1$ would be a form with one simple pole and no other pole. By part 1 of @thm:sdua-residues there is none.
:::

::: check chk:sdua-residues

1. Find a rational form on $\mathbb{P}^1$ with simple poles at $0$, $1$, $\infty$ and the residues $1$, $1$, $-2$ there.
2. For $u = z^2$ in characteristic $\neq 2$ compute $\operatorname{Tr}(\frac{dz}{z})$, and check @eq:sdua-trace-residue at $u = 0$.
3. Let $C$ be the elliptic curve of @ex:sdua-elliptic and $P \neq O$ a point with the parameter $t$. For which $a \in k$ is there a function on $C$ with the principal parts $w^{-1}$ at $O$ and $at^{-1}$ at $P$ and no other poles?
:::
