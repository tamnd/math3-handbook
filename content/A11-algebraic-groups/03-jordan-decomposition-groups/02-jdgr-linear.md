---
title: Locally finite operators
---

An element $g$ of an algebraic group $G$ acts on $k[G]$ by the right translation $\rho_g$. To split $g$ into two parts, we split the operator $\rho_g$. The space $k[G]$ has infinite dimension unless $G$ is finite, but each of its vectors lies in a finite-dimensional subspace that $\rho_g$ keeps. This section extends the Jordan-Chevalley decomposition of A2 to such operators, and it shows that the parts of an algebra automorphism are algebra automorphisms.

## Two facts in finite dimension

Let $V$ be a finite-dimensional space and $T \in \operatorname{End}(V)$. By @thm:minp-jordan-chevalley there are unique commuting operators $T_s$ and $T_n$ with $T = T_s + T_n$, $T_s$ semisimple and $T_n$ nilpotent, and both are polynomials in $T$. For $\lambda \in k$ let $V_\lambda = \ker (T - \lambda)^{\dim V}$ be the generalized eigenspace. Since $k$ is algebraically closed, $V = \bigoplus_\lambda V_\lambda$.

First, $T_s = \lambda$ on $V_\lambda$. Indeed, $T_s$ is a polynomial in $T$, so it keeps $V_\lambda$, and on $V_\lambda$ we have $T_s - \lambda = (T - \lambda) - T_n$. This is the difference of two commuting nilpotent operators, so it is nilpotent. It is also semisimple, since the restriction of a diagonalizable operator to a stable subspace is diagonalizable (its minimal polynomial divides that of $T_s$). A nilpotent and semisimple operator is $0$.

Second, let $T'$ be an operator on a finite-dimensional space $V'$, and let $\psi \colon V \to V'$ be a linear map with $\psi T = T'\psi$. Then $(T' - \lambda)^m\psi = \psi(T - \lambda)^m$ for all $m$, so $\psi(V_\lambda) \subseteq V'_\lambda$. On $V_\lambda$ both $T'_s\psi$ and $\psi T_s$ are $\lambda\psi$. Hence $\psi T_s = T'_s\psi$ and $\psi T_n = T'_n\psi$.

When $T$ is invertible, its eigenvalues are nonzero, so $T_s$ is invertible. Then $T_u = T_s^{-1}T = 1 + T_s^{-1}T_n$ is unipotent, and $T = T_sT_u = T_uT_s$ is the decomposition of @lem:tnag-jordan.

## Locally finite operators

Let $A$ be a vector space over $k$, of any dimension, and let $\sigma \in \operatorname{End}(A)$. We say that $\sigma$ is *locally finite* when each $a \in A$ lies in a finite-dimensional subspace $W$ with $\sigma(W) \subseteq W$. The span of $a, \sigma a, \sigma^2a, \dots$ is then the least such subspace. A sum of finitely many $\sigma$-stable subspaces is $\sigma$-stable, so each finite-dimensional subspace of $A$ lies in a finite-dimensional $\sigma$-stable subspace. For $\lambda \in k$ we put

$$A_\lambda = \{ a \in A : (\sigma - \lambda)^m a = 0 \text{ for some } m \ge 0 \}.$$

A locally finite operator $s$ is *semisimple* when $A$ is spanned by eigenvectors of $s$. An operator $n$ is *locally nilpotent* when for each $a \in A$ there is an $m$ with $n^ma = 0$. An invertible operator $u$ is *locally unipotent* when $u - 1$ is locally nilpotent. For finite-dimensional $A$ these are the semisimple, nilpotent and unipotent operators of A2 and F14.

::: lemma lem:jdgr-locally-finite (Jordan decomposition of a locally finite operator) {lean="none: Mathlib has the Jordan-Chevalley decomposition only on finite-dimensional spaces"}
Let $\sigma$ be a locally finite operator on $A$.

1. $A = \bigoplus_\lambda A_\lambda$. Let $\sigma_s$ be $\lambda$ on $A_\lambda$, and let $\sigma_n = \sigma - \sigma_s$. Then $\sigma_s$ is semisimple, $\sigma_n$ is locally nilpotent, both are locally finite, and $\sigma_s\sigma_n = \sigma_n\sigma_s$. They are the only pair $(s, n)$ of commuting operators on $A$ with $\sigma = s + n$, $s$ semisimple and $n$ locally nilpotent.
2. Let $\tau$ be a locally finite operator on a space $B$, and let $\psi \colon A \to B$ be linear with $\psi\sigma = \tau\psi$. Then $\psi\sigma_s = \tau_s\psi$ and $\psi\sigma_n = \tau_n\psi$.
3. Let $W \subseteq A$ be a $\sigma$-stable subspace. Then $W$ is stable under $\sigma_s$ and $\sigma_n$, and their restrictions to $W$ are the parts of $\sigma|_W$. When $W$ has finite dimension, these are the parts of @thm:minp-jordan-chevalley.
4. Let $\sigma$ be bijective. Then $A_0 = 0$, and $\sigma_s$ is bijective. The operator $\sigma_u = \sigma_s^{-1}\sigma$ is locally unipotent, and $\sigma = \sigma_s\sigma_u = \sigma_u\sigma_s$. This is the only such product of a bijective semisimple operator and a locally unipotent operator that commute. Parts 2 and 3 hold for $\sigma_u$ in the place of $\sigma_n$, when $\tau$ is also bijective, and for finite-dimensional $W$ they give the parts of @lem:tnag-jordan.
:::

::: proof
1. Let $a \in A$, and let $W$ be a finite-dimensional $\sigma$-stable subspace that contains $a$. The generalized eigenspaces $W_\lambda$ of $\sigma|_W$ lie in $A_\lambda$, and $W = \bigoplus_\lambda W_\lambda$. So $A = \sum_\lambda A_\lambda$. Let $a_1 + \dots + a_r = 0$ with $a_i \in A_{\lambda_i}$ and $\lambda_1, \dots, \lambda_r$ pairwise different. Take $W$ finite-dimensional and $\sigma$-stable with $a_1, \dots, a_r \in W$. A power of $\sigma - \lambda_i$ kills $a_i$, so $a_i \in W_{\lambda_i}$. The sum of the $W_\lambda$ is direct, so each $a_i = 0$. Hence the sum of the $A_\lambda$ is direct.

   The operator $\sigma$ commutes with $(\sigma - \lambda)^m$, so it keeps each $A_\lambda$. On $A_\lambda$ the operator $\sigma_s$ is the scalar $\lambda$, so $\sigma_s$ commutes with $\sigma$, and then with $\sigma_n$. The eigenvectors of $\sigma_s$ span $A$, so $\sigma_s$ is semisimple. On $A_\lambda$ we have $\sigma_n = \sigma - \lambda$, so a power of $\sigma_n$ kills each element of $A_\lambda$, and then each element of $A$, since an element is a finite sum of elements of the $A_\lambda$. A finite-dimensional $\sigma$-stable $W$ is the sum of the $W_\lambda = W \cap A_\lambda$, so $\sigma_s(W) \subseteq W$. Hence $\sigma_s$ and $\sigma_n$ are locally finite.

   For uniqueness, let $(s, n)$ be a second pair. The operator $s$ commutes with $\sigma = s + n$, so it commutes with $(\sigma - \lambda)^m$ and keeps $A_\lambda$. Let $a \in A_\lambda$. Write $a = b_1 + \dots + b_r$ with $sb_j = \mu_jb_j$, and let $W$ be the span of all $n^ib_j$ with $i \ge 0$. It has finite dimension, since $n$ is locally nilpotent. Each $n^ib_j$ is an eigenvector of $s$ for $\mu_j$, since $n$ commutes with $s$. So $W$ is stable under $s$ and $n$, and then under $\sigma$. On $W$ the operator $s$ is semisimple, $n$ is nilpotent, and they commute. By the uniqueness in @thm:minp-jordan-chevalley, $s|_W$ is the semisimple part of $\sigma|_W$. This part is $\lambda$ on $W_\lambda$, and $a \in W \cap A_\lambda = W_\lambda$. So $sa = \lambda a = \sigma_sa$. Hence $s = \sigma_s$ and $n = \sigma - s = \sigma_n$.
2. For all $m$ we have $(\tau - \lambda)^m\psi = \psi(\sigma - \lambda)^m$, so $\psi(A_\lambda) \subseteq B_\lambda$. On $A_\lambda$ both $\tau_s\psi$ and $\psi\sigma_s$ equal $\lambda\psi$. Since $A = \bigoplus_\lambda A_\lambda$, we get $\psi\sigma_s = \tau_s\psi$. Subtract this from $\psi\sigma = \tau\psi$ to get $\psi\sigma_n = \tau_n\psi$.
3. The restriction $\sigma|_W$ is locally finite. Apply part 2 to the inclusion $\psi \colon W \to A$: we get $\sigma_s(w) = (\sigma|_W)_s(w) \in W$ for $w \in W$, and the same for the nilpotent parts. For finite-dimensional $W$, the operator $(\sigma|_W)_s$ is $\lambda$ on $W_\lambda$, and so is the semisimple part of A2, by the first fact of this section.
4. Let $a \in A_0$, and let $W$ be a finite-dimensional $\sigma$-stable subspace that contains $a$. The map $\sigma|_W$ is injective, so it is bijective, and $0$ is not an eigenvalue of $\sigma|_W$. Since a power of $\sigma$ kills $a$, we get $a = 0$. So $\sigma_s$ is the scalar $\lambda \neq 0$ on each $A_\lambda$, and it is bijective, with the inverse $\lambda^{-1}$ on $A_\lambda$. On $A_\lambda$ we have $\sigma_u - 1 = \lambda^{-1}(\sigma - \lambda)$, so $\sigma_u - 1$ is locally nilpotent, and $\sigma_u$ commutes with $\sigma_s$. Let $\sigma = su$ be a second such product, and put $n = s(u - 1) = \sigma - s$. Then $n$ commutes with $s$, and $n^m = s^m(u - 1)^m$, so $n$ is locally nilpotent. By part 1, $s = \sigma_s$, so $u = s^{-1}\sigma = \sigma_u$. If $\psi\sigma_s = \tau_s\psi$, then $\tau_s^{-1}\psi = \psi\sigma_s^{-1}$, so $\psi\sigma_u = \tau_u\psi$. This gives part 2 for $\sigma_u$. A $\sigma$-stable $W$ has $\sigma(W) = W$, since $\sigma$ is bijective on each finite-dimensional $\sigma$-stable subspace, so part 3 for $\sigma_u$ follows from part 2 as before. For finite-dimensional $W$ the semisimple part is the $T_s$ of @lem:tnag-jordan, so the unipotent part is its $T_u = T_s^{-1}T$.
:::

We call $\sigma_s$, $\sigma_n$ and $\sigma_u$ the *semisimple*, the *nilpotent* and the *unipotent part* of $\sigma$. By part 3, we can compute them on any finite-dimensional stable subspace with the methods of A2.

::: example ex:jdgr-polynomials (Translations and dilations of polynomials)
Let $A = k[x]$. The polynomials of degree at most $d$ form a finite-dimensional subspace $A_{\le d}$, and the three operators below keep it.

- Let $\sigma f(x) = f(x + 1)$. Then $\sigma - 1$ lowers the degree, so $(\sigma - 1)^{d + 1} = 0$ on $A_{\le d}$. Hence $A = A_1$, $\sigma_s = 1$ and $\sigma_u = \sigma$: the operator $\sigma$ is locally unipotent. In characteristic $p > 1$ we have $\sigma^pf(x) = f(x + p) = f(x)$, so $\sigma^p = 1$ although $\sigma \neq 1$.
- Let $\operatorname{char} k \neq 2$ and $\tau f(x) = f(2x)$. Then $\tau x^d = 2^dx^d$, so the monomials are eigenvectors, and $\tau$ is semisimple: $\tau_s = \tau$ and $\tau_u = 1$.
- Multiplication by $x$ is not locally finite: a stable subspace that contains $1$ contains all $x^i$, so it is $k[x]$.

The first two operators are right translations. For $\mathbb{G}_a$ we have $k[\mathbb{G}_a] = k[x]$ and $(\rho_tf)(x) = f(x + t)$, so $\sigma = \rho_1$. For $\mathbb{G}_m$ the polynomials form a $\rho$-stable subspace of $k[x, x^{-1}]$, and $\tau$ is the restriction of $\rho_2$.
:::

## Products of generalized eigenvectors

::: lemma lem:jdgr-algebra-auto (Parts of automorphisms and derivations) {lean="none: Mathlib has the Jordan-Chevalley decomposition only on finite-dimensional spaces"}
Let $A$ be a $k$-algebra, with a bilinear product $(x, y) \mapsto xy$.

1. Let $\sigma$ be a locally finite algebra automorphism of $A$. Then $A_\lambda A_\mu \subseteq A_{\lambda\mu}$ for all $\lambda, \mu$, and $\sigma_s$ and $\sigma_u$ are algebra automorphisms of $A$.
2. Let $\delta$ be a locally finite derivation of $A$, that is, $\delta(xy) = \delta(x)y + x\delta(y)$. Then $A_\lambda A_\mu \subseteq A_{\lambda + \mu}$ for all $\lambda, \mu$, where $A_\lambda$ is formed with $\delta$, and $\delta_s$ and $\delta_n$ are derivations.
:::

::: proof
1. For $x \in A_\lambda$ let $e(x)$ be the least $m \ge 0$ with $(\sigma - \lambda)^mx = 0$. For $x \in A_\lambda$ and $y \in A_\mu$ we have

   $$(\sigma - \lambda\mu)(xy) = (\sigma x - \lambda x)\,\sigma y + \lambda x\,(\sigma y - \mu y),$$

   since the right side is $\sigma x\,\sigma y - \lambda x\,\sigma y + \lambda x\,\sigma y - \lambda\mu\,xy$. Here $\sigma x - \lambda x \in A_\lambda$ with $e(\sigma x - \lambda x) = e(x) - 1$ when $x \neq 0$. Also $\sigma y \in A_\mu$ with $e(\sigma y) \le e(y)$, since $\sigma$ commutes with $\sigma - \mu$, and $e(\sigma y - \mu y) = e(y) - 1$ when $y \neq 0$. We prove $xy \in A_{\lambda\mu}$ by induction on $e(x) + e(y)$. If $e(x) = 0$ or $e(y) = 0$, then $x = 0$ or $y = 0$, and $xy = 0$. Otherwise the two products on the right side have a smaller sum of the numbers $e$, so they lie in $A_{\lambda\mu}$ by the induction hypothesis. So a power of $\sigma - \lambda\mu$ kills $(\sigma - \lambda\mu)(xy)$, and $xy \in A_{\lambda\mu}$.

   For $x \in A_\lambda$ and $y \in A_\mu$ we now get $\sigma_s(xy) = \lambda\mu\,xy = \sigma_s(x)\sigma_s(y)$. Both sides are bilinear in $(x, y)$, and $A = \bigoplus_\lambda A_\lambda$, so $\sigma_s(xy) = \sigma_s(x)\sigma_s(y)$ for all $x, y$. By @lem:jdgr-locally-finite, $\sigma_s$ is bijective, so it is an algebra automorphism, and so is $\sigma_u = \sigma_s^{-1}\sigma$. If $A$ has a unit, then $\sigma(1) = 1$, so $1 \in A_1$ and $\sigma_s(1) = 1$.
2. The proof is the same, with the identity

   $$(\delta - \lambda - \mu)(xy) = (\delta x - \lambda x)\,y + x\,(\delta y - \mu y).$$

   It gives $A_\lambda A_\mu \subseteq A_{\lambda + \mu}$. Then $\delta_s(xy) = (\lambda + \mu)xy = \delta_s(x)y + x\delta_s(y)$ for $x \in A_\lambda$ and $y \in A_\mu$, so $\delta_s$ is a derivation, and so is $\delta_n = \delta - \delta_s$.
:::

So the decomposition $A = \bigoplus_\lambda A_\lambda$ of an algebra under an automorphism is a grading by the group $k^\times$: products of generalized eigenvectors are generalized eigenvectors, and the eigenvalues multiply (@fig:jdgr-eigenspaces). For a derivation the grading is by the additive group $k$.

::: figure fig:jdgr-eigenspaces {fig=a11-jdgr-eigenspaces width=0.9}
The algebra $A = k[x, x^{-1}]$ with $\sigma f(x) = f(2x)$, in characteristic $0$. The generalized eigenspaces are the lines $A_{2^d} = kx^d$. The product of $x \in A_2$ and $x^2 \in A_4$ is $x^3 \in A_8$, as @lem:jdgr-algebra-auto says.
:::

::: example ex:jdgr-algebra-auto (An automorphism with two parts)
Let $\operatorname{char} k \neq 2$, and let $\sigma$ be the automorphism of $k[x, y]$ with $\sigma(x) = 2x$ and $\sigma(y) = x + 2y$. It keeps the space of homogeneous polynomials of each degree $d$, so it is locally finite. On the linear forms it has the eigenvalue $2$ only, so by the lemma each homogeneous polynomial of degree $d$ lies in $A_{2^d}$. Hence $\sigma_s(f) = 2^df$ for $f$ homogeneous of degree $d$. The unipotent part $\sigma_u = \sigma_s^{-1}\sigma$ is the automorphism with $\sigma_u(x) = x$ and $\sigma_u(y) = y + \frac{1}{2}x$, so $\sigma_u f(x, y) = f(x, y + \frac{x}{2})$. Check: $\sigma_s\sigma_u(y) = \sigma_s(y) + \frac{1}{2}\sigma_s(x) = 2y + x$.
:::

::: check chk:jdgr-linear
1. Show that $f(x) \mapsto f(x + 1)$ on $k[x]$ is locally finite, and that its semisimple part is $1$.
2. Let $\operatorname{char} k \neq 2$, and let $\sigma f(x) = f(2x + 1)$ on $k[x]$. Show that $\sigma$ is semisimple, and find a basis of eigenvectors.
3. Show that multiplication by $x$ on $k[x]$ is not locally finite.
:::
