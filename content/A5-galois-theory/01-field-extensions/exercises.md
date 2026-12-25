---
title: Exercises
---

::: exercise exr:fext-sqrt5-i {level=1}
Find $[\mathbb{Q}(\sqrt 5, i) : \mathbb{Q}]$ and a basis of $\mathbb{Q}(\sqrt 5, i)$ over $\mathbb{Q}$. List three intermediate fields of degree 2.
:::

::: exercise exr:fext-minpoly-1-sqrt3 {level=1}
Find the minimal polynomials over $\mathbb{Q}$ of $1 + \sqrt 3$ and of $(1 + \sqrt 3)/2$. What is the minimal polynomial of $1 + \sqrt 3$ over $\mathbb{Q}(\sqrt 3)$?
:::

::: exercise exr:fext-inverse-2-sqrt3 {level=1}
Write $1/(2 + \sqrt 3)$ and $1/(1 - 2\sqrt 3)$ in the form $a + b\sqrt 3$ with rational $a$ and $b$. Check both answers with the norm of @ex:fext-norms.
:::

::: exercise exr:fext-sqrt6-sqrt3 {level=1}
Show that $\sqrt 2 \notin \mathbb{Q}(\sqrt 6)$ and $\sqrt 2 \notin \mathbb{Q}(\sqrt 3)$. Deduce that the three fields $\mathbb{Q}(\sqrt 2)$, $\mathbb{Q}(\sqrt 3)$ and $\mathbb{Q}(\sqrt 6)$ of @fig:fext-sqrt2-sqrt3-lattice are different.
:::

::: exercise exr:fext-pi-ring {level=1}
Let $\pi$ be transcendental over $\mathbb{Q}$, as Lindemann proved. Show that $1/\pi$ is not of the form $f(\pi)$ with $f \in \mathbb{Q}[x]$. Deduce that $\mathbb{Q}[\pi] \neq \mathbb{Q}(\pi)$.
:::

::: exercise exr:fext-sqrt23-minpoly {level=2}
Show that $x^4 - 10x^2 + 1$ is the minimal polynomial of $\sqrt 2 + \sqrt 3$ over $\mathbb{Q}$ in two ways.

1. Use @prop:fext-sqrt2-sqrt3 and @thm:fext-degree-minpoly.
2. Show directly that the polynomial has no rational root and is not the product of two rational quadratics. (Hint: by Gauss's lemma the quadratics may be taken in $\mathbb{Z}[x]$.)

Then show that it factors over $\mathbb{Q}(\sqrt 2)$, and give the factors.
:::

::: exercise exr:fext-sqrt2-sqrt3-not-iso {level=2}
Show that there is no ring homomorphism $\mathbb{Q}(\sqrt 2) \to \mathbb{Q}(\sqrt 3)$. (Hint: where can $\sqrt 2$ go?) So the two fields are not isomorphic, though both have degree 2 over $\mathbb{Q}$.
:::

::: exercise exr:fext-cbrt2-sqrt2 {level=2}
Show that $[\mathbb{Q}(\sqrt[3]{2}, \sqrt 2) : \mathbb{Q}] = 6$, and that $\mathbb{Q}(\sqrt[3]{2}, \sqrt 2) = \mathbb{Q}(\sqrt[6]{2})$. What is the minimal polynomial of $\sqrt[6]{2}$?
:::

::: exercise exr:fext-norm-cubic {level=2}
Let $\theta = \sqrt[3]{2}$. Write the matrix of multiplication by $\beta = a + b\theta + c\theta^2$ on the basis $1, \theta, \theta^2$, and show that
$$ N(\beta) = a^3 + 2b^3 + 4c^3 - 6abc , \qquad \operatorname{Tr}(\beta) = 3a . $$
Use the formula to check that $N(1 + \theta) = 3$ and $N(1 + \theta + \theta^2) = 1$, and explain the second value with @eq:fext-cbrt-inverse and @prop:fext-norm-multiplicative.
:::

::: exercise exr:fext-norm-conjugates {level=2}
1. Show that $x^4 - 10x^2 + 1 = \prod (x - (\pm\sqrt 2 \pm \sqrt 3))$, the product over the four choices of signs.
2. Let $L = K(\alpha)$ have degree $n$ over $K \subseteq \mathbb{C}$, and let $\alpha_1, \dots, \alpha_n$ be the complex roots of $m_\alpha$, with multiplicity. Show that $N(\alpha) = \alpha_1 \cdots \alpha_n$ and $\operatorname{Tr}(\alpha) = \alpha_1 + \dots + \alpha_n$.
3. Deduce that the norm of $1 + \sqrt 2 + \sqrt 3$ from $\mathbb{Q}(\sqrt 2, \sqrt 3)$ to $\mathbb{Q}$ is the product of the four numbers $1 \pm \sqrt 2 \pm \sqrt 3$, and that it is $-8$.
:::

::: exercise exr:fext-sqrt2-cbrt3-minpoly {level=2 compute=true}
Let $\gamma = \sqrt 2 + \sqrt[3]{3}$. Write the powers $\gamma^0, \dots, \gamma^6$ in the basis $\sqrt 2^{\,i}\sqrt[3]{3}^{\,j}$ ($0 \le i \le 1$, $0 \le j \le 2$) of $\mathbb{Q}(\sqrt 2, \sqrt[3]{3})$, by hand or with the package `examples/A5/numfield`. Solve for the linear dependence, and check that
$$ m_\gamma = x^6 - 6x^4 - 6x^3 + 12x^2 - 36x + 1 . $$
Then compute $N(\gamma)$ and $\operatorname{Tr}(\gamma)$ from $m_\gamma$, and check them with `Norm` and `Trace`.
:::

::: exercise exr:fext-lean-tower {level=2 lean=true}
In Mathlib an extension $L/K$ is a pair of fields with an instance `Algebra K L`, and the degree $[L : K]$ is `Module.finrank K L`. A tower $F \subseteq K \subseteq L$ is three such instances with `IsScalarTower F K L`, and the tower law is the theorem `Module.finrank_mul_finrank`. Complete the proof.

```lean
example (F K L : Type*) [Field F] [Field K] [Field L] [Algebra F K] [Algebra K L] [Algebra F L]
    [IsScalarTower F K L] (h1 : Module.finrank F K = 2) (h2 : Module.finrank K L = 3) :
    Module.finrank F L = 6 := by
  sorry
```

Which example of the chapter does this statement cover?
:::

::: lean exr:fext-lean-tower
:::

::: exercise exr:fext-simple-structure-direct {level=3}
Prove parts of @thm:fext-simple-structure without quotient rings. Let $\alpha$ be algebraic over $K$ with minimal polynomial $m$ of degree $n$, and let $K[\alpha]$ be the set of the $f(\alpha)$ with $f \in K[x]$.

1. Use division by $m$ to show that $1, \alpha, \dots, \alpha^{n-1}$ span $K[\alpha]$, and the minimality of $m$ to show that they are independent.
2. Use the extended Euclidean algorithm to show that every nonzero element of $K[\alpha]$ has an inverse in $K[\alpha]$.
3. Deduce that $K[\alpha] = K(\alpha)$ and $[K(\alpha) : K] = n$.
:::

::: exercise exr:fext-sum-module {level=3}
This exercise gives a second proof that a sum of algebraic elements is algebraic, as Dedekind gave it. Let $\alpha$ and $\beta$ be algebraic over $K$ of degrees $d$ and $e$, and let $V$ be the $K$-span of the $de$ products $\alpha^i\beta^j$ with $0 \le i < d$ and $0 \le j < e$.

1. Show that $\alpha V \subseteq V$ and $\beta V \subseteq V$.
2. Deduce that multiplication by $\gamma = \alpha + \beta$ is a linear map of $V$, and that its characteristic polynomial $\chi$ has degree at most $de$.
3. Use the theorem of Cayley and Hamilton and $1 \in V$ to show that $\chi(\gamma) = 0$.
4. Run the argument for $\alpha = \sqrt 2$ and $\beta = \sqrt 3$, and compare $\chi$ with @exr:fext-sqrt23-minpoly.
:::

::: exercise exr:fext-prime-degree {level=3}
Let $L/K$ be an extension of prime degree $p$.

1. Show that the only intermediate fields are $K$ and $L$.
2. Show that $L = K(\alpha)$ for every $\alpha \in L \setminus K$.
3. Show that $x^3 - 2$ has no root in any field $E \subseteq \mathbb{C}$ of degree 2 over $\mathbb{Q}$.
:::

::: exercise exr:fext-norm-tower {level=3}
Let $K \subseteq E \subseteq L$ be finite extensions, with $r = [L : E]$, and let $\beta \in E$.

1. Take a basis $e_1, \dots, e_s$ of $E$ over $K$ and a basis $\ell_1, \dots, \ell_r$ of $L$ over $E$. Show that on the basis of products $e_i\ell_j$ the matrix of multiplication by $\beta$ on $L$ is block diagonal, with $r$ copies of the matrix of $\beta$ on $E$.
2. Deduce that $N_{L/K}(\beta) = N_{E/K}(\beta)^r$ and $\operatorname{Tr}_{L/K}(\beta) = r\operatorname{Tr}_{E/K}(\beta)$.
3. Check the three values of @pit:fext-norm-depends.
:::

::: exercise exr:fext-quadratic {level=3}
Let $K$ be a field with $1 + 1 \neq 0$, and let $L/K$ be an extension of degree 2.

1. Show that $L = K(\alpha)$ for some $\alpha$ with $\alpha^2 = d \in K$, where $d$ is not a square in $K$. (Hint: complete the square in $m_\beta$ for some $\beta \notin K$.)
2. Show that $K(\sqrt d) = K(\sqrt{d'})$ for nonsquares $d$ and $d'$ exactly when $d/d'$ is a square in $K$.
3. Over $\mathbb{F}_2$, show that $\mathbb{F}_4 = \mathbb{F}_2(\alpha)$ with $\alpha^2 + \alpha + 1 = 0$ is not of the form $\mathbb{F}_2(\sqrt d)$.
:::

::: exercise exr:fext-kronecker {level=4 source=kronecker1887}
Kronecker computed with a root of an irreducible $m$ as with the class of $x$ in $K[x]/(m)$, and he never chose which complex number the root was. Let $L_0 = \mathbb{Q}[x]/(x^3 - 2)$, and let $t$ be the class of $x$.

1. Show that $t \mapsto \sqrt[3]{2}$, $t \mapsto \omega\sqrt[3]{2}$ and $t \mapsto \omega^2\sqrt[3]{2}$ define three injective homomorphisms $L_0 \to \mathbb{C}$, and that they are the only ones.
2. Deduce that the three fields $\mathbb{Q}(\omega^k\sqrt[3]{2})$ are isomorphic, though only one of them lies in $\mathbb{R}$.
3. Show that $x^2 + x + 1$ has no root in $L_0$, using only degrees. Kronecker's way to reach a field where $x^3 - 2$ has all its roots is to adjoin a root of $x^2 + x + 1$ to $L_0$ in the same way. Show that the result has degree 6 over $\mathbb{Q}$.
:::

::: exercise exr:fext-steinitz {level=4 source=steinitz1910}
Steinitz proved that a finite extension is simple exactly when it has only finitely many intermediate fields. This exercise proves one direction for an infinite field $K$.

1. Let $L = K(\alpha, \beta)$ have finitely many intermediate fields. Consider the fields $K(\alpha + c\beta)$ for $c \in K$. Show that two different values $c \neq c'$ give the same field, and deduce that $\beta$ and $\alpha$ lie in it. So $L = K(\alpha + c\beta)$.
2. Deduce by induction that $L = K(\theta)$ whenever $L/K$ is finite with finitely many intermediate fields.
3. Find a $c \in \mathbb{Q}$ for which $\mathbb{Q}(\sqrt[3]{2}, \omega) = \mathbb{Q}(\sqrt[3]{2} + c\,\omega)$, and check it with `MinPoly`.
:::
