---
title: Solutions
---

## Check yourself

::: answer chk:fext-examples
1. Multiply by $1 + \sqrt 2$: $1/(1 - \sqrt 2) = (1 + \sqrt 2)/(1 - 2) = -1 - \sqrt 2$.
2. $(\sqrt 2 + \sqrt 3)^2 = 5 + 2\sqrt 6$, and $(\sqrt 2 + \sqrt 6)\sqrt 3 = \sqrt 6 + \sqrt{18} = 3\sqrt 2 + \sqrt 6$.
3. $(1 + \theta)^3 = 1 + 3\theta + 3\theta^2 + \theta^3 = 3 + 3\theta + 3\theta^2$.
4. $(\alpha + 1)^2 = \alpha^2 + 1 = \alpha$, since $1 + 1 = 0$ and $\alpha^2 = \alpha + 1$. And $\alpha(\alpha + 1) = \alpha^2 + \alpha = 1$, so $\alpha^{-1} = \alpha + 1$.
:::

::: answer chk:fext-extensions
1. No, since $i$ is not real. Yes: it is a subset of $\mathbb{C}$ closed under the field operations.
2. Both are 1, with the basis $1$.
3. $\mathbb{F}_4/\mathbb{F}_2$.
4. The intersection $E$ is a field between $\mathbb{Q}$ and $\mathbb{Q}(\sqrt 2)$, so it is a subspace of dimension 1 or 2 of $\mathbb{Q}(\sqrt 2)$. Dimension 2 would give $E = \mathbb{Q}(\sqrt 2)$ and $\sqrt 2 \in \mathbb{Q}(\sqrt 3)$, which @exr:fext-sqrt6-sqrt3 rules out. So $E$ has dimension 1, and $E = \mathbb{Q}$.
:::

::: answer chk:fext-adjoin
1. $\sqrt 6 = \sqrt 2 \cdot \sqrt 3$ lies in the left side, and $\sqrt 3 = \sqrt 6/\sqrt 2$ lies in the right side. So each field contains the generators of the other.
2. Yes. The proof of @prop:fext-sqrt2-sqrt3 works with $\sqrt 3$ replaced by $-\sqrt 3$, since $\mathbb{Q}(\sqrt 2, -\sqrt 3) = \mathbb{Q}(\sqrt 2, \sqrt 3)$.
3. $\mathbb{R}(i) = \mathbb{C}$, since every $a + bi$ is built from $a$, $b$ and $i$.
:::

::: answer chk:fext-algebraic
1. Over $\mathbb{Q}$ it is $x^2 - 5$, which has no rational root. Over $\mathbb{Q}(\sqrt 5)$ it is $x - \sqrt 5$.
2. 5, since $x^5 - 3$ is irreducible by Eisenstein's criterion at 3.
3. Yes: $\sqrt 2$ is a root of $x^2 - 2$. Yes: $\pi$ is a root of $x^2 - \pi^2$, a polynomial with coefficients in $\mathbb{Q}(\pi^2)$.
4. $x^4 - 2$ is irreducible by Eisenstein at 2, so the degree is 4, with the basis $1$, $\sqrt[4]{2}$, $\sqrt 2$, $\sqrt[4]{8}$.
:::

::: answer chk:fext-compute
1. $(1 + \theta)^2 = 1 + 2\theta + \theta^2$, and $\theta^4 = \theta \cdot \theta^3 = 2\theta$.
2. $N(\theta^2) = N(\theta)^2 = 4$. On the basis $1, \theta, \theta^2$ the images under $\theta^2$ are $\theta^2$, $2$ and $2\theta$, so the diagonal of the matrix is zero and $\operatorname{Tr}(\theta^2) = 0$. Also $\theta^2$ has minimal polynomial $x^3 - 4$.
3. $N(3 + 4i) = 9 + 16 = 25$. The element $\beta = 2 + i$ has $\beta^2 = 4 + 4i - 1 = 3 + 4i$, and $N(\beta)^2 = 5^2 = 25$.
:::

::: answer chk:fext-tower
1. No. Its degree divides 6 by @cor:fext-degree-divides, and 4 does not divide 6.
2. $\mathbb{Q}(\sqrt[4]{2})$ has degree 4, and it is real, so $i \notin \mathbb{Q}(\sqrt[4]{2})$ and $x^2 + 1$ is irreducible over it. The degree is $4 \cdot 2 = 8$.
3. $\sqrt 8 = 2\sqrt 2$, so $\mathbb{Q}(\sqrt 8) = \mathbb{Q}(\sqrt 2)$, and the compositum is $\mathbb{Q}(\sqrt 2)$, of degree 2.
:::

::: answer chk:fext-finite-algebraic
1. The degrees of $\sqrt 3$ and $\sqrt[4]{5}$ are 2 and 4, so the degree is at most 8 by @thm:fext-algebraic-subfield.
2. Yes. If $\alpha^3 = 2 + \sqrt 5$, then $(\alpha^3 - 2)^2 = 5$, so $\alpha$ is a root of $x^6 - 4x^3 - 1$.
3. Yes: it is $\overline{\mathbb{Q}} \cap \mathbb{R}$, an intersection of two subfields of $\mathbb{C}$. It is not finite over $\mathbb{Q}$, since it contains $\sqrt[n]{2}$ of degree $n$ for every $n$, as in @pit:fext-algebraic-not-finite.
:::

## Exercises

::: solution exr:fext-sqrt5-i
$\mathbb{Q}(\sqrt 5)$ has degree 2 and is real, so $i \notin \mathbb{Q}(\sqrt 5)$ and $x^2 + 1$ is irreducible over it. The tower law gives degree 4, with the basis $1, \sqrt 5, i, i\sqrt 5$. Three intermediate fields of degree 2 are $\mathbb{Q}(\sqrt 5)$, $\mathbb{Q}(i)$ and $\mathbb{Q}(i\sqrt 5) = \mathbb{Q}(\sqrt{-5})$.
:::

::: solution exr:fext-minpoly-1-sqrt3
With $\alpha = 1 + \sqrt 3$, $(\alpha - 1)^2 = 3$ gives $\alpha^2 - 2\alpha - 2 = 0$. The polynomial $x^2 - 2x - 2$ has no rational root, since $\alpha$ is irrational, so it is the minimal polynomial. With $\beta = (1 + \sqrt 3)/2$, $(2\beta - 1)^2 = 3$ gives $\beta^2 - \beta - \tfrac12 = 0$, so $m_\beta = x^2 - x - \tfrac12$. Over $\mathbb{Q}(\sqrt 3)$, the element $1 + \sqrt 3$ lies in the field, so its minimal polynomial is $x - 1 - \sqrt 3$.
:::

::: solution exr:fext-inverse-2-sqrt3
$1/(2 + \sqrt 3) = (2 - \sqrt 3)/(4 - 3) = 2 - \sqrt 3$, and $1/(1 - 2\sqrt 3) = (1 + 2\sqrt 3)/(1 - 12) = -\tfrac{1}{11} - \tfrac{2}{11}\sqrt 3$. The denominators $1$ and $-11$ are the norms $N(2 + \sqrt 3) = 4 - 3$ and $N(1 - 2\sqrt 3) = 1 - 12$.
:::

::: solution exr:fext-sqrt6-sqrt3
Suppose that $(a + b\sqrt 6)^2 = 2$ with rational $a$ and $b$. Then $a^2 + 6b^2 + 2ab\sqrt 6 = 2$, so $ab = 0$, since $\sqrt 6$ is irrational. If $b = 0$, then $a^2 = 2$; if $a = 0$, then $6b^2 = 2$ and $(3b)^2 = 3$. Both are impossible. The same computation with $\sqrt 3$ gives $a^2 = 2$ or $3b^2 = 2$, that is $(3b)^2 = 6$, again impossible. So $\mathbb{Q}(\sqrt 2)$ differs from the two others. If $\mathbb{Q}(\sqrt 3) = \mathbb{Q}(\sqrt 6)$, then $\sqrt 2 = \sqrt 6/\sqrt 3$ would lie in it, which the first step excluded.
:::

::: solution exr:fext-pi-ring
Suppose that $1/\pi = f(\pi)$. Then $\pi f(\pi) - 1 = 0$, so $\pi$ is a root of $xf(x) - 1$. This polynomial is nonzero, since its constant term is $-1$. That contradicts the transcendence of $\pi$. So $1/\pi \in \mathbb{Q}(\pi)$ is not in $\mathbb{Q}[\pi]$.
:::

::: solution exr:fext-sqrt23-minpoly
1. By @prop:fext-sqrt2-sqrt3, $\mathbb{Q}(\sqrt 2 + \sqrt 3) = \mathbb{Q}(\sqrt 2, \sqrt 3)$, which has degree 4. By @thm:fext-degree-minpoly the minimal polynomial has degree 4. The monic polynomial $x^4 - 10x^2 + 1$ has the root $\sqrt 2 + \sqrt 3$ and degree 4, so it is the minimal polynomial.
2. A rational root would be an integer dividing 1, and $f(\pm 1) = -8 \neq 0$. Suppose that $f = (x^2 + ax + b)(x^2 + cx + d)$ in $\mathbb{Z}[x]$. The coefficient of $x^3$ gives $c = -a$, and $bd = 1$ gives $b = d = \pm 1$. The coefficient of $x$ is $a(d - b) = 0$, and the coefficient of $x^2$ is $b + d - a^2 = -10$. So $a^2 = 10 \pm 2$, that is 12 or 8, and neither is a square.

Over $\mathbb{Q}(\sqrt 2)$, $f = (x^2 - 1)^2 - 8x^2 = (x^2 - 2\sqrt 2x - 1)(x^2 + 2\sqrt 2x - 1)$.
:::

::: solution exr:fext-sqrt2-sqrt3-not-iso
A ring homomorphism $\varphi$ fixes $1$, so it fixes each rational number. Then $\varphi(\sqrt 2)^2 = \varphi(2) = 2$, so $\varphi(\sqrt 2)$ is a square root of 2 in $\mathbb{Q}(\sqrt 3)$. By @exr:fext-sqrt6-sqrt3 there is none.
:::

::: solution exr:fext-cbrt2-sqrt2
The field contains $\mathbb{Q}(\sqrt[3]{2})$ and $\mathbb{Q}(\sqrt 2)$, of degrees 3 and 2, so its degree is 6 by @prop:fext-compositum-degree. Let $\rho = \sqrt[6]{2}$. Then $\rho^2 = \sqrt[3]{2}$ and $\rho^3 = \sqrt 2$, and conversely $\rho = \sqrt 2/\sqrt[3]{2}$. So the two fields are equal. The minimal polynomial of $\rho$ is $x^6 - 2$, irreducible by Eisenstein at 2, as its degree 6 confirms.
:::

::: solution exr:fext-norm-cubic
The images are $\beta \cdot 1 = a + b\theta + c\theta^2$, $\beta\theta = 2c + a\theta + b\theta^2$ and $\beta\theta^2 = 2b + 2c\theta + a\theta^2$. So
$$ \mu_\beta = \begin{pmatrix} a & 2c & 2b \\ b & a & 2c \\ c & b & a \end{pmatrix}, $$
with trace $3a$. Expanding along the first row gives
$$ a(a^2 - 2bc) - 2c(ab - 2c^2) + 2b(b^2 - ac) = a^3 + 2b^3 + 4c^3 - 6abc . $$
For $1 + \theta$ this is $1 + 2 = 3$, and for $1 + \theta + \theta^2$ it is $1 + 2 + 4 - 6 = 1$. By @eq:fext-cbrt-inverse, $(1 + \theta + \theta^2)(\theta - 1) = 1$, so the two norms multiply to $N(1) = 1$; and $N(\theta - 1) = -1 + 2 = 1$.
:::

::: solution exr:fext-norm-conjugates
1. Pair the factors: $(x - \sqrt 2 - \sqrt 3)(x + \sqrt 2 + \sqrt 3) = x^2 - 5 - 2\sqrt 6$, and $(x - \sqrt 2 + \sqrt 3)(x + \sqrt 2 - \sqrt 3) = x^2 - 5 + 2\sqrt 6$. Their product is $(x^2 - 5)^2 - 24 = x^4 - 10x^2 + 1$.
2. Over $\mathbb{C}$, $m_\alpha = \prod (x - \alpha_i)$. Its constant term is $(-1)^n\alpha_1 \cdots \alpha_n$, and its coefficient of $x^{n-1}$ is $-(\alpha_1 + \dots + \alpha_n)$. Rule 4 of @prop:fext-norm-multiplicative gives both formulas.
3. The element $1 + \theta$ with $\theta = \sqrt 2 + \sqrt 3$ generates $\mathbb{Q}(\sqrt 2, \sqrt 3)$, and its minimal polynomial is $m_\theta(x - 1)$, with the roots $1 \pm \sqrt 2 \pm \sqrt 3$. By 2 its norm is their product, and that product is $m_\theta(-1) = 1 - 10 + 1 = -8$.
:::

::: solution exr:fext-sqrt2-cbrt3-minpoly
Write $r = \sqrt 2$ and $c = \sqrt[3]{3}$, so $r^2 = 2$ and $c^3 = 3$. In the basis $1, c, c^2, r, rc, rc^2$ the powers of $\gamma = r + c$ are

| power | $1$ | $c$ | $c^2$ | $r$ | $rc$ | $rc^2$ |
|---|---|---|---|---|---|---|
| $\gamma^0$ | 1 | 0 | 0 | 0 | 0 | 0 |
| $\gamma^1$ | 0 | 1 | 0 | 1 | 0 | 0 |
| $\gamma^2$ | 2 | 0 | 1 | 0 | 2 | 0 |
| $\gamma^3$ | 3 | 6 | 0 | 2 | 0 | 3 |
| $\gamma^4$ | 4 | 3 | 12 | 12 | 8 | 0 |
| $\gamma^5$ | 60 | 20 | 3 | 4 | 15 | 20 |
| $\gamma^6$ | 17 | 90 | 60 | 120 | 24 | 18 |

The first six rows are independent, since $\gamma$ has degree 6 (@ex:fext-sqrt2-cbrt3). The last row is $6\gamma^4 + 6\gamma^3 - 12\gamma^2 + 36\gamma - 1$: in the first column, $24 + 18 - 24 - 1 = 17$, and the other columns check in the same way. So $m_\gamma = x^6 - 6x^4 - 6x^3 + 12x^2 - 36x + 1$. Then $N(\gamma) = m_\gamma(0) = 1$, and $\operatorname{Tr}(\gamma) = 0$, since $m_\gamma$ has no term in $x^5$. The test `TestSqrt2PlusCbrt3` of the package checks the polynomial.
:::

::: solution exr:fext-lean-tower
Rewrite the goal with the tower law, read from right to left, and then with the two hypotheses:

```lean
example (F K L : Type*) [Field F] [Field K] [Field L] [Algebra F K] [Algebra K L] [Algebra F L]
    [IsScalarTower F K L] (h1 : Module.finrank F K = 2) (h2 : Module.finrank K L = 3) :
    Module.finrank F L = 6 := by
  rw [← Module.finrank_mul_finrank F K L, h1, h2]
```

The goal becomes `2 * 3 = 6`, which `rw` closes by evaluation. The statement covers @ex:fext-sqrt2-cbrt3, with $K = \mathbb{Q}(\sqrt 2)$, and the tower through $\mathbb{Q}(\omega)$ of @ex:fext-cbrt2-omega. In Mathlib, `finrank` is 0 for a space of infinite dimension, so the hypotheses also say that the steps are finite.
:::

::: solution exr:fext-simple-structure-direct
1. Each $f(\alpha)$ equals $r(\alpha)$, where $r$ is the remainder of $f$ on division by $m$, of degree less than $n$. So the $\alpha^i$ with $i < n$ span. A dependence $\sum_{i<n} c_i\alpha^i = 0$ is a polynomial of degree less than $n$ with the root $\alpha$, so it is zero by the minimality of $m$.
2. Let $f(\alpha) \neq 0$. Then $m \nmid f$, and since $m$ is irreducible, $\gcd(m, f) = 1$. So $sm + tf = 1$ for some $s, t \in K[x]$, and $t(\alpha)f(\alpha) = 1$.
3. By 2, $K[\alpha]$ is a field that contains $K$ and $\alpha$, so $K(\alpha) \subseteq K[\alpha]$. The other inclusion holds since a field that contains $K$ and $\alpha$ contains every $f(\alpha)$. By 1, $[K(\alpha) : K] = n$.
:::

::: solution exr:fext-sum-module
1. $\alpha \cdot \alpha^i\beta^j = \alpha^{i+1}\beta^j$. For $i + 1 < d$ this is a product of the list. For $i + 1 = d$, write $\alpha^d$ as a combination of $1, \dots, \alpha^{d-1}$ by $m_\alpha(\alpha) = 0$. The same works for $\beta$.
2. $\gamma V = (\alpha + \beta)V \subseteq \alpha V + \beta V \subseteq V$. So $v \mapsto \gamma v$ is a linear map of $V$, which has dimension at most $de$.
3. By Cayley and Hamilton, $\chi(\mu_\gamma) = 0$ on $V$. Now $\chi(\mu_\gamma) = \mu_{\chi(\gamma)}$, and applied to $1 \in V$ it gives $\chi(\gamma) = 0$. The polynomial $\chi$ is monic, so it is nonzero.
4. Here $V = \mathbb{Q}(\sqrt 2, \sqrt 3)$ with the basis $1, \sqrt 2, \sqrt 3, \sqrt 6$. By @prop:fext-operator-minpoly, $\chi$ is the characteristic polynomial of $\mu_\gamma$ on $\mathbb{Q}(\gamma)$, which is $m_\gamma = x^4 - 10x^2 + 1$.
:::

::: solution exr:fext-prime-degree
1. If $E$ is intermediate, then $[E : K]$ divides $p$, so it is 1 or $p$. In the first case $E = K$. In the second, $[L : E] = 1$ and $E = L$.
2. $K(\alpha)$ is intermediate and different from $K$, so it is $L$.
3. A root $\alpha$ of $x^3 - 2$ in $E$ would have degree 3 over $\mathbb{Q}$, since $x^3 - 2$ is irreducible. Then 3 would divide $[E : \mathbb{Q}] = 2$.
:::

::: solution exr:fext-norm-tower
1. Order the basis as $e_1\ell_1, \dots, e_s\ell_1, e_1\ell_2, \dots, e_s\ell_r$. If $\beta e_i = \sum_k a_{ki}e_k$ with $a_{ki} \in K$, then $\beta e_i\ell_j = \sum_k a_{ki}e_k\ell_j$. So the vectors of the block $j$ go to combinations of the same block, with the matrix $A = (a_{ki})$ of $\beta$ on $E$.
2. The matrix is block diagonal with $r$ copies of $A$. Its determinant is $(\det A)^r$ and its trace is $r\operatorname{tr} A$.
3. $N_{\mathbb{Q}(\sqrt 2)/\mathbb{Q}}(\sqrt 2) = 0^2 - 2 \cdot 1^2 = -2$, and by 2 with $r = 2$, $N_{\mathbb{Q}(\sqrt 2, \sqrt 3)/\mathbb{Q}}(\sqrt 2) = (-2)^2 = 4$. From $\mathbb{Q}(\sqrt 2)$ to itself, the matrix of $\sqrt 2$ is the $1 \times 1$ matrix $(\sqrt 2)$.
:::

::: solution exr:fext-quadratic
1. Take $\beta \in L \setminus K$. Then $L = K(\beta)$, and $m_\beta = x^2 + bx + c$. Put $\alpha = \beta + b/2$, which needs $2 \neq 0$. Then $\alpha^2 = b^2/4 - c = d \in K$, and $L = K(\alpha)$. If $d = e^2$ with $e \in K$, then $\alpha = \pm e \in K$, which is false.
2. If $d/d' = e^2$, then $\sqrt d = \pm e\sqrt{d'}$, and the fields agree. Conversely, let $\sqrt d = u + v\sqrt{d'}$. Squaring gives $d = u^2 + v^2d' + 2uv\sqrt{d'}$, so $uv = 0$. If $v = 0$, then $d = u^2$ is a square, which is false. So $u = 0$ and $d/d' = v^2$.
3. In a field of characteristic 2, $(a + b)^2 = a^2 + b^2$, so $x \mapsto x^2$ is injective on $\mathbb{F}_4$. The squares of $0$ and $1$ are $0$ and $1$, so no element of $\mathbb{F}_4 \setminus \mathbb{F}_2$ has its square in $\mathbb{F}_2$.
:::

::: solution exr:fext-kronecker
1. By @thm:fext-simple-structure, $\mathbb{Q}[x]/(x^3 - 2) \cong \mathbb{Q}(\rho)$ for each root $\rho$ of $x^3 - 2$, by the map $t \mapsto \rho$. A homomorphism $L_0 \to \mathbb{C}$ fixes $\mathbb{Q}$, so it is determined by the image of $t$, and that image is a root of $x^3 - 2$. There are three roots.
2. Each field $\mathbb{Q}(\omega^k\sqrt[3]{2})$ is the image of one of the maps of 1, so it is isomorphic to $L_0$. Only $\sqrt[3]{2}$ is real, and $\mathbb{Q}(\omega\sqrt[3]{2})$ is not in $\mathbb{R}$.
3. A root in $L_0$ would generate a field of degree 2 inside $L_0$, and 2 does not divide 3. So $x^2 + x + 1$ is irreducible over $L_0$, and $L_0[y]/(y^2 + y + 1)$ is a field of degree 2 over $L_0$, so of degree 6 over $\mathbb{Q}$. In it, with $s$ the class of $y$, the three classes $t$, $st$ and $s^2t$ are roots of $x^3 - 2$.
:::

::: solution exr:fext-steinitz
1. $K$ is infinite and there are finitely many intermediate fields, so $K(\alpha + c\beta) = K(\alpha + c'\beta) = E$ for some $c \neq c'$. Then $E$ contains $(\alpha + c\beta) - (\alpha + c'\beta) = (c - c')\beta$, hence $\beta$, and then $\alpha = (\alpha + c\beta) - c\beta$. So $E = L$.
2. A finite $L/K$ is $K(\alpha_1, \dots, \alpha_r)$ with a basis. Each $K(\alpha_1, \dots, \alpha_i)$ is intermediate, so it has finitely many intermediate fields too. By induction $K(\alpha_1, \dots, \alpha_{r-1}) = K(\theta')$, and 1 applied to $K(\theta', \alpha_r)$ gives $\theta$.
3. $c = 1$ works. The test `TestOmega` of the package finds that $\sqrt[3]{2} + \omega$ has a minimal polynomial of degree 6, so $\mathbb{Q}(\sqrt[3]{2} + \omega)$ has degree 6 and is the whole field.
:::
