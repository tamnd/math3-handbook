---
title: Modular forms
---

Why should $L(E, s)$ continue beyond $\operatorname{Re} s > 3/2$? For $\zeta$ the answer in N5 was a theta function. For a curve it is a function on the upper half-plane $\mathbb{H}$ with a symmetry under a subgroup of the modular group (@def:ell-modular-group).

## The group Gamma_0(N)

Let $N \ge 1$. The matrices of $\mathrm{SL}_2(\mathbb{Z})$ that are congruent to $I$ modulo $N$ form the kernel $\Gamma(N)$ of the reduction map to $\mathrm{SL}_2(\mathbb{Z}/N\mathbb{Z})$. A subgroup of $\mathrm{SL}_2(\mathbb{Z})$ that contains $\Gamma(N)$ for some $N$ is a **congruence subgroup**. The one we need is
$$ \Gamma_0(N) = \Bigl\{ \begin{pmatrix} a & b \\ c & d \end{pmatrix} \in \mathrm{SL}_2(\mathbb{Z}) : N \mid c \Bigr\} . $$
It is a subgroup, since the lower left entry of a product is $ca' + dc'$, and it contains $\Gamma(N)$. It also contains $T$ and $-I$, but not $S$ when $N > 1$.

For a prime $p$ the index of $\Gamma_0(p)$ in $\mathrm{SL}_2(\mathbb{Z})$ is $p + 1$. To see this, send $\gamma = \begin{pmatrix} a & b \\ c & d \end{pmatrix}$ to the point $(c : d)$ of the projective line $\mathbb{P}^1(\mathbb{F}_p)$. The point is defined, since $ad - bc = 1$ makes $c$ and $d$ coprime. The inverse of $\gamma$ is $\begin{pmatrix} d & -b \\ -c & a \end{pmatrix}$, so the lower left entry of $\gamma'\gamma^{-1}$ is $c'd - d'c$. Hence $\gamma'\gamma^{-1} \in \Gamma_0(p)$ exactly when $(c' : d') = (c : d)$. So the right cosets $\Gamma_0(p)\gamma$ match the points that are hit. Every point is hit, since a coprime pair $(c, d)$ is the bottom row of a matrix of $\mathrm{SL}_2(\mathbb{Z})$. And $\mathbb{P}^1(\mathbb{F}_p)$ has $p + 1$ points.

For $p = 11$ the twelve points are $(0 : 1)$ and $(1 : j)$ for $-5 \le j \le 5$. The matrices
$$ I \quad \text{and} \quad ST^j = \begin{pmatrix} 0 & -1 \\ 1 & j \end{pmatrix} , \qquad ST^j\tau = \frac{-1}{\tau + j} , $$
have these bottom rows, so they represent the twelve cosets. Let $F$ be the fundamental domain of $\mathrm{SL}_2(\mathbb{Z})$ (@prop:ell-fundamental-domain). Every $\tau \in \mathbb{H}$ is $g\tau_0$ with $g \in \mathrm{SL}_2(\mathbb{Z})$ and $\tau_0 \in F$. Writing $g = h\gamma_i$ with $h \in \Gamma_0(11)$ and $\gamma_i$ one of the twelve representatives, $\tau$ is equivalent under $\Gamma_0(11)$ to $\gamma_i\tau_0$. So
$$ D = F \cup \bigcup_{j = -5}^{5} ST^jF $$
contains a point of every orbit of $\Gamma_0(11)$. Conversely, let $\tau_0, \tau_1$ be interior points of $F$ with $h\gamma_i\tau_0 = \gamma_k\tau_1$ for some $h \in \Gamma_0(11)$. By @prop:ell-fundamental-domain, $\tau_0 = \tau_1$, and an interior point of $F$ is fixed only by $\pm I$ [@diamond2005, Chapter 2]. So $\gamma_k^{-1}h\gamma_i = \pm I$, and $\gamma_i$, $\gamma_k$ lie in one coset. Then $i = k$, and the pieces of $D$ do not overlap. @fig:bsdm-upper-half-plane draws $D$. It meets the real line only at $0$, and with $\infty$ these are the cusps of $\Gamma_0(11)$.

::: figure fig:bsdm-upper-half-plane {fig=t4-bsdm-upper-half-plane width=0.9}
A fundamental domain of $\Gamma_0(11)$ in $\mathbb{H}$. It is the union of 12 pieces: the fundamental domain $F$ of $\mathrm{SL}_2(\mathbb{Z})$, shaded darker, and its 11 images $ST^jF$ for $-5 \le j \le 5$, which crowd toward the cusp $0$. The piece $F$ runs up to the cusp $\infty$ and is drawn up to $\operatorname{Im} \tau = 1.75$. The white disc at $0$ is the image of the part left out.
:::

## Modular forms and cusp forms

For $\gamma = \begin{pmatrix} a & b \\ c & d \end{pmatrix}$ and a function $f$ on $\mathbb{H}$ we write $j(\gamma, \tau) = c\tau + d$.

::: definition def:bsdm-modular-form (Modular form of weight 2)
Let $N \ge 1$. A **modular form** of weight 2 for $\Gamma_0(N)$ is a holomorphic function $f$ on $\mathbb{H}$ such that

(a) $f(\gamma\tau) = j(\gamma, \tau)^2 f(\tau)$ for all $\gamma \in \Gamma_0(N)$ and $\tau \in \mathbb{H}$;

(b) for every $\gamma \in \mathrm{SL}_2(\mathbb{Z})$, the function $j(\gamma, \tau)^{-2}f(\gamma\tau)$ is bounded on $\operatorname{Im}\tau \ge 1$.

They form a complex vector space $M_2(\Gamma_0(N))$.
:::

Condition (b) controls $f$ near every cusp: $\gamma$ moves $\infty$ to the cusp $\gamma\infty = a/c$, so $j(\gamma, \tau)^{-2}f(\gamma\tau)$ near $\infty$ describes $f$ near $a/c$. Since $T \in \Gamma_0(N)$ and $j(T, \tau) = 1$, condition (a) gives $f(\tau + 1) = f(\tau)$. Put $q = e^{2\pi i\tau}$, which maps $\mathbb{H}$ onto the punctured disc $0 < |q| < 1$ and identifies $\tau$ with $\tau + 1$. So $f(\tau) = \tilde{f}(q)$ for a holomorphic function $\tilde{f}$ on the punctured disc. By (b) with $\gamma = I$, $\tilde{f}$ is bounded near $q = 0$, and Riemann's theorem on removable singularities from N5 extends it across 0. Its Taylor series gives the $q$-expansion
$$ f(\tau) = \sum_{n \ge 0} b_n q^n , $$ {#eq:bsdm-q-expansion}
which converges for all $\tau \in \mathbb{H}$.

::: definition def:bsdm-cusp-form (Cusp form of weight 2)
A **cusp form** of weight 2 for $\Gamma_0(N)$ is a modular form $f$ for which $j(\gamma, \tau)^{-2}f(\gamma\tau) \to 0$ as $\operatorname{Im}\tau \to \infty$, for every $\gamma \in \mathrm{SL}_2(\mathbb{Z})$. They form a subspace $S_2(\Gamma_0(N))$ of $M_2(\Gamma_0(N))$.
:::

With $\gamma = I$ the condition says $b_0 = 0$, and the other $\gamma$ give the same condition at the other cusps. The spaces are finite dimensional, and we cite two facts [@diamond2005, Chapter 3]:
$$ S_2(\Gamma_0(N)) = 0 \quad \text{for } 1 \le N \le 10 , \qquad \dim S_2(\Gamma_0(11)) = 1 . $$ {#eq:bsdm-small-levels}
The dimension is the genus of a Riemann surface built from $\Gamma_0(N)$, as Section 12.5 recalls.

## The form of level 11

The space $S_2(\Gamma_0(11))$ is spanned by
$$ f_{11}(\tau) = q\prod_{n \ge 1}(1 - q^n)^2(1 - q^{11n})^2 = \sum_{n \ge 1} b_n q^n , $$ {#eq:bsdm-f11}
built from Dedekind's eta function at $\tau$ and $11\tau$ [@diamond2005, Chapter 3]. We cite this. Multiplying out the factors gives integer coefficients, and the first twenty are $1, -2, -1, 2, 1, 2, -2, 0, -2, -2, 1, -2, 4, 4, -1, -4, -2, 4, 0, 2$.

By hand, the coefficient of $q^2$ comes from $q \cdot (-2q)$, the term of $(1 - q)^2 = 1 - 2q + q^2$ of degree 1, so $b_2 = -2$. The coefficient of $q^3$ is the coefficient of $q^2$ in $(1 - q)^2(1 - q^2)^2$, which is $1 - 2 = -1$. Now count the points of 11a3, $y^2 + y = x^3 - x^2$. Modulo 2 the right side is $0$ at $x = 0$ and $x = 1$, and $y^2 + y = 0$ has the roots $0$ and $1$, so with $O$ there are 5 points and $a_2 = 3 - 5 = -2$. Modulo 3 the right side is $0$, $0$, $1$ at $x = 0, 1, 2$. The first two give two values of $y$ each, and $y^2 + y = 1$ has no root, since its discriminant $5 \equiv 2$ is not a square. So there are 5 points and $a_3 = 4 - 5 = -1$. The coefficients agree.

::: proposition prop:bsdm-level-11 (The curve of conductor 11 and the form of level 11)
Let $E$ be $y^2 + y = x^3 - x^2$, with coefficients $a_n$, and let $b_n$ be the coefficients of @eq:bsdm-f11. Then $b_n = a_n$ for $1 \le n < 100$.
:::

::: proof
This is a finite computation in integers. Multiply out @eq:bsdm-f11 modulo $q^{100}$, which needs the factors with $n \le 99$ only. Count the points of $E$ modulo each prime $p < 100$ to get $a_p$, with $a_{11} = 1$ from the split reduction of Section 12.2. Then build $a_n$ for $n < 100$ by @prop:bsdm-local-factor and multiplicativity. The test `TestLevelEleven` of `examples/T4/lseries` compares the two lists and finds them equal.
:::

@fig:bsdm-q-expansion shows the agreement at the primes. Equality for all $n$ is the case $N = 11$ of the modularity theorem of Section 12.5. It was known long before, from the Eichler-Shimura construction below.

::: figure fig:bsdm-q-expansion {fig=t4-bsdm-q-expansion width=0.9}
The coefficients $b_p$ of the cusp form of level 11 (bars) and the numbers $a_p = p + 1 - N_p$ of the curve $y^2 + y = x^3 - x^2$ (dots), for the 25 primes $p < 100$. They agree at every prime, $a_{11} = 1$ included. The gray curves are $\pm 2\sqrt{p}$.
:::

## From forms to curves and back

The coefficients of $f_{11}$ are multiplicative. Hecke defined operators $T_n$ on $S_2(\Gamma_0(N))$, and a common eigenvector with $b_1 = 1$ has multiplicative coefficients with the recursion of @prop:bsdm-local-factor. A *newform* is such an eigenform that does not come from a lower level. Eichler and Shimura proved that a newform $f \in S_2(\Gamma_0(N))$ with integer coefficients gives an elliptic curve $E_f$ over $\mathbb{Q}$ with $a_p(E_f) = b_p$ for every prime $p \nmid N$. That its conductor is $N$, and $a_p(E_f) = b_p$ for all $p$, is due to Igusa and Carayol [@diamond2005, Chapter 8]. It is a quotient of the Riemann surface of $\Gamma_0(N)$.

So forms give curves, and Section 12.5 goes the other way. A curve $E$ is *modular* if there is a newform $f$ of level $N$ with $a_n = b_n$ for all $n$, where $N$ is the conductor of $E$.

For a modular curve the functional equation comes from $\tau \mapsto -1/(N\tau)$, which normalizes $\Gamma_0(N)$. A newform satisfies
$$ f\Bigl(\frac{-1}{N\tau}\Bigr) = \varepsilon N\tau^2 f(\tau) $$ {#eq:bsdm-fricke}
with a sign $\varepsilon = \pm 1$ [@diamond2005, Chapter 5]. Put $\tau = it/\sqrt{N}$ with $t > 0$. Then $-1/(N\tau) = i/(t\sqrt{N})$ and $N\tau^2 = -t^2$. The function $f(it/\sqrt{N}) = \sum b_n e^{-2\pi nt/\sqrt{N}}$ is the theta series $g(t)$ of Section 12.2, and @eq:bsdm-fricke becomes $g(1/t) = -\varepsilon\,t^2 g(t)$. This is @eq:bsdm-theta-identity with $w = -\varepsilon$. By Hecke's argument of Section 12.2, @thm:bsdm-continuation follows from modularity. For 37a, $S_2(\Gamma_0(37))$ has dimension 2 and contains a newform with the $a_n$ of 37a [@cremona1997].

::: check chk:bsdm-modular
1. Is $\begin{pmatrix} 3 & 1 \\ 11 & 4 \end{pmatrix}$ in $\Gamma_0(11)$? Which coset representative $I$ or $ST^j$ shares its coset with $\begin{pmatrix} 2 & 1 \\ 3 & 2 \end{pmatrix}$?
2. What is the index of $\Gamma_0(37)$ in $\mathrm{SL}_2(\mathbb{Z})$?
3. Use the twenty coefficients above to check $b_4 = b_2^2 - 2$ and $b_6 = b_2b_3$.
:::
