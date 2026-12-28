---
title: Several line bundles
---

## A polynomial in two variables

Let $X = \mathbb{P}^1_k \times_k \mathbb{P}^1_k$. By part 3 of @prop:sfin-euler the line bundles $\mathcal{O}(a, b)$ on $X$ have
$$ \chi(\mathcal{O}(a, b)) = (a + 1)(b + 1) = ab + a + b + 1 . $$ {#eq:hpol-quadric}
This is a polynomial in the two exponents of $\mathcal{O}(1, 0)$ and $\mathcal{O}(0, 1)$ (@fig:hpol-snapper). Its degree is $2$, the dimension of $X$. The coefficient of $ab$ is $1$. A line of the first ruling and a line of the second ruling meet in one point, and we will see that this is the same number.

::: figure fig:hpol-snapper {fig=g14-hpol-snapper width=0.75}
The values $\chi(\mathcal{O}(a, b)) = (a + 1)(b + 1)$ on $\mathbb{P}^1 \times \mathbb{P}^1$ at the points $(a, b)$ of the lattice. They are $0$ on the lines $a = -1$ and $b = -1$, positive in two of the four regions and negative in the other two.
:::

::: theorem thm:hpol-snapper (Snapper) {lean="none: Mathlib has no Euler characteristic of a coherent sheaf"}
Let $X$ be a proper scheme over a field $k$, let $\mathcal{F}$ be a coherent sheaf on $X$, and let $\mathcal{L}_1, \dots, \mathcal{L}_r$ be invertible sheaves on $X$, $r \geq 1$. There is exactly one polynomial $P \in \mathbb{Q}[z_1, \dots, z_r]$ with
$$ P(m_1, \dots, m_r) = \chi(X, \mathcal{F} \otimes \mathcal{L}_1^{m_1} \otimes \dots \otimes \mathcal{L}_r^{m_r}) \qquad \text{for all } m \in \mathbb{Z}^r . $$ {#eq:hpol-snapper}
It is a numerical polynomial, and its total degree is at most $\dim\operatorname{Supp}\mathcal{F}$.
:::

We call $P$ the **Snapper polynomial** of $\mathcal{F}$ and $\mathcal{L}_1, \dots, \mathcal{L}_r$. Here $X$ need not be projective, and the $\mathcal{L}_i$ have no positivity. So there may be no section that cuts $X$. The proof replaces the hyperplane by two ideals.

::: proof
A polynomial that is $0$ on $\mathbb{Z}^r$ is $0$, so there is at most one. For $m \in \mathbb{Z}^r$ let $\mathcal{L}^m = \mathcal{L}_1^{m_1} \otimes \dots \otimes \mathcal{L}_r^{m_r}$. We fix $r$. For an integer $d \geq -1$ let $E(d)$ be the following claim. Let $Y$ be a proper $k$-scheme of dimension at most $d$, let $\mathcal{G}$ be coherent on $Y$, and let $\mathcal{L}_1, \dots, \mathcal{L}_r$ be invertible on $Y$. Then the function $m \mapsto \chi(Y, \mathcal{G} \otimes \mathcal{L}^m)$ is a polynomial of degree at most $d$. For $d = -1$ the scheme $Y$ is empty, and the function is $0$. Let $d \geq 0$ and assume $E(d - 1)$.

*Reduction to integral schemes.* Fix $Y$ and the $\mathcal{L}_i$. Let $\mathcal{C}$ be the class of the coherent $\mathcal{G}$ on $Y$ for which the function is a polynomial of degree at most $d$. We use dévissage (@lem:sfin-devissage). Twists by $\mathcal{L}^m$ keep sequences exact and $\chi$ is additive, so $\mathcal{C}$ satisfies condition (a). For condition (b) let $Z \subseteq Y$ be an integral closed subscheme. We show that $\mathcal{O}_Z$ is in $\mathcal{C}$. By @prop:cech-projection and part 4 of @prop:sfin-euler we may compute on $Z$, with the restrictions of the $\mathcal{L}_i$. If $\dim Z < d$, then $E(d - 1)$ applies to $Z$. Let $\dim Z = d$.

*Two ideals.* Let $\mathcal{M}$ be one of the sheaves $\mathcal{L}_j|_Z$, and let $K$ be the function field of $Z$. The stalk of $\mathcal{M}$ at the generic point is a $K$-vector space of dimension $1$. We choose a basis, and then $\mathcal{M}$ is a subsheaf of the constant sheaf $K$ on $Z$. On a small affine open set $\operatorname{Spec} A$ we have $\mathcal{M} = A \cdot \frac{g}{h}$ with $g, h \in A$ not $0$. Let
$$ \mathcal{I} = \{ f \in \mathcal{O}_Z : f\mathcal{M} \subseteq \mathcal{O}_Z \} . $$
On $\operatorname{Spec} A$ this is the ideal of all $f \in A$ with $fg \in hA$. It is a coherent ideal, and it contains $h \neq 0$. The product $\mathcal{J} = \mathcal{I}\mathcal{M} \cong \mathcal{I} \otimes \mathcal{M}$ inside $K$ is also a nonzero coherent ideal of $\mathcal{O}_Z$. We twist two exact sequences by $\mathcal{L}^m$ and get
$$ \begin{gathered} 0 \to \mathcal{I} \otimes \mathcal{M} \otimes \mathcal{L}^m \to \mathcal{M} \otimes \mathcal{L}^m \to \mathcal{O}_Z/\mathcal{I} \otimes \mathcal{M} \otimes \mathcal{L}^m \to 0 , \\ 0 \to \mathcal{J} \otimes \mathcal{L}^m \to \mathcal{L}^m|_Z \to \mathcal{O}_Z/\mathcal{J} \otimes \mathcal{L}^m \to 0 . \end{gathered} $$
The left terms are isomorphic. So for $f(m) = \chi(Z, \mathcal{L}^m|_Z)$ we get
$$ f(m + e_j) - f(m) = \chi(\mathcal{O}_Z/\mathcal{I} \otimes \mathcal{L}^{m + e_j}) - \chi(\mathcal{O}_Z/\mathcal{J} \otimes \mathcal{L}^m) . $$ {#eq:hpol-two-ideals}
The closed subschemes of $\mathcal{I}$ and $\mathcal{J}$ are not all of $Z$, so their dimension is at most $d - 1$. By $E(d - 1)$ the right side is a polynomial of degree at most $d - 1$. This holds for every $j$. By @lem:hpol-numerical $f$ is a numerical polynomial of degree at most $d$. So $\mathcal{O}_Z$ is in $\mathcal{C}$, and $E(d)$ follows.

*End.* For $\mathcal{F} = 0$ the polynomial is $0$. Let $\mathcal{F} \neq 0$. The annihilator of $\mathcal{F}$ defines a closed subscheme $j : Y \to X$ with the points of $\operatorname{Supp}\mathcal{F}$, and $\mathcal{F} = j_\ast j^\ast\mathcal{F}$. We apply $E(\dim Y)$ to $j^\ast\mathcal{F}$ and the $j^\ast\mathcal{L}_i$, with @prop:cech-projection as before.
:::

For $r = 1$ and $\mathcal{L}$ very ample this is @thm:hpol-polynomial again, but there the degree is exact. In general it can be smaller: for $\mathcal{L} = \mathcal{O}_X$ the polynomial is constant.

## Intersection numbers

::: definition def:hpol-intersection (Intersection number) {lean="none: Mathlib has no Euler characteristic of a coherent sheaf"}
Let $X$ be a proper scheme over a field $k$, $\mathcal{F}$ a coherent sheaf on $X$ and $n \geq 0$ an integer with $n \geq \dim\operatorname{Supp}\mathcal{F}$. The **intersection number of line bundles** $\mathcal{L}_1, \dots, \mathcal{L}_n$ on $\mathcal{F}$ is the coefficient of $z_1z_2 \cdots z_n$ in the Snapper polynomial of $\mathcal{F}$ and $\mathcal{L}_1, \dots, \mathcal{L}_n$. We write it $(\mathcal{L}_1 \cdots \mathcal{L}_n \cdot \mathcal{F})$. For $n = 0$ it is $\chi(\mathcal{F})$. For a closed subscheme $Z$ we write $(\mathcal{L}_1 \cdots \mathcal{L}_n \cdot Z)$ in place of $(\mathcal{L}_1 \cdots \mathcal{L}_n \cdot \mathcal{O}_Z)$, and $(\mathcal{L}_1 \cdots \mathcal{L}_n)$ for $Z = X$. If all $\mathcal{L}_i$ are equal to $\mathcal{L}$, we write $(\mathcal{L}^n \cdot \mathcal{F})$.
:::

In @eq:hpol-quadric we read off $(\mathcal{O}(1, 0) \cdot \mathcal{O}(0, 1)) = 1$. The next formula shows that the numbers are integers.

::: proposition prop:hpol-intersection (Rules for intersection numbers) {lean="none: Mathlib has no Euler characteristic of a coherent sheaf"}
Let $X$, $\mathcal{F}$, $n$ and $\mathcal{L}_1, \dots, \mathcal{L}_n$ be as in the definition, with $n \geq 1$.

1. We have
$$ (\mathcal{L}_1 \cdots \mathcal{L}_n \cdot \mathcal{F}) = \sum_{I \subseteq \{1, \dots, n\}}(-1)^{\lvert I\rvert}\chi\Bigl(\mathcal{F} \otimes \bigotimes_{i \in I}\mathcal{L}_i^{-1}\Bigr) . $$ {#eq:hpol-alternating}
In particular it is an integer.

2. The number does not depend on the order of the $\mathcal{L}_i$. It is additive in each of them: for an invertible sheaf $\mathcal{L}_1'$ we have $((\mathcal{L}_1 \otimes \mathcal{L}_1')\,\mathcal{L}_2 \cdots \mathcal{L}_n \cdot \mathcal{F}) = (\mathcal{L}_1\mathcal{L}_2 \cdots \mathcal{L}_n \cdot \mathcal{F}) + (\mathcal{L}_1'\mathcal{L}_2 \cdots \mathcal{L}_n \cdot \mathcal{F})$.
3. If $n > \dim\operatorname{Supp}\mathcal{F}$, then the number is $0$. For an exact sequence $0 \to \mathcal{F}' \to \mathcal{F} \to \mathcal{F}'' \to 0$ of coherent sheaves the number of $\mathcal{F}$ is the sum of the numbers of $\mathcal{F}'$ and $\mathcal{F}''$.
4. Let $\dim X \leq n$, and let $D$ be an effective Cartier divisor on $X$. Then $\dim D \leq n - 1$ and
$$ (\mathcal{L}_1 \cdots \mathcal{L}_{n-1} \cdot \mathcal{O}_X(D)) = (\mathcal{L}_1|_D \cdots \mathcal{L}_{n-1}|_D) , $$ {#eq:hpol-cut-divisor}
where the right side is a number on $D$.

5. For an invertible sheaf $\mathcal{L}$ on $X$ the coefficient of $z^n$ in the polynomial $\chi(\mathcal{F} \otimes \mathcal{L}^z)$ is $(\mathcal{L}^n \cdot \mathcal{F})/n!$. If $\mathcal{L}$ is very ample and $n = \dim\operatorname{Supp}\mathcal{F}$, then $(\mathcal{L}^n \cdot \mathcal{F})$ is the degree of $\mathcal{F}$, and it is positive.
6. If $X$ is a curve in the sense of Chapter 6 (nonempty and projective, with all irreducible components of dimension $1$), then $(\mathcal{L}) = \deg\mathcal{L}$. On a surface in the sense of Chapter 7 the number $(\mathcal{L}\mathcal{M})$ is the intersection number $\mathcal{L} \cdot \mathcal{M}$ of @def:rrsf-intersection.
:::

::: proof

1. For a polynomial $g$ let $(\nabla_ig)(z) = g(z) - g(z - e_i)$. The operator $\nabla_i$ sends a monomial without $z_i$ to $0$. A monomial of degree at most $n$ that contains all of $z_1, \dots, z_n$ is $z_1 \cdots z_n$. So $\nabla_1 \cdots \nabla_n$ sends a polynomial of degree at most $n$ to the constant that is its coefficient of $z_1 \cdots z_n$. For the Snapper polynomial $P$ the value of $\nabla_1 \cdots \nabla_nP$ at $0$ is the right side.

2. The first claim follows from the definition. For the second one let $P(u, v, z_2, \dots, z_n)$ be the Snapper polynomial of $\mathcal{F}$ and the $n + 1$ sheaves $\mathcal{L}_1, \mathcal{L}_1', \mathcal{L}_2, \dots, \mathcal{L}_n$. Its degree is at most $n$. For $v = 0$ and for $u = 0$ we get the polynomials of the two numbers on the right. For $u = v = z_1$ we get the polynomial of the left side. There the monomial $z_1z_2 \cdots z_n$ comes only from $uz_2 \cdots z_n$ and from $vz_2 \cdots z_n$. So its coefficient is the sum of these two coefficients.

3. In the first case the degree of the Snapper polynomial is less than $n$. The second claim follows from part 1, since $\chi$ is additive.

4. At a point $x \in D$ the divisor is given by an equation in $\mathcal{O}_{X,x}$ that is no zero divisor. So $\dim\mathcal{O}_{D,x} = \dim\mathcal{O}_{X,x} - 1$ by @prop:hsam-hypersurface, and $\dim D \leq n - 1$. For $I \subseteq \{1, \dots, n - 1\}$ let $\mathcal{N}_I = \bigotimes_{i \in I}\mathcal{L}_i^{-1}$. The ideal sheaf of $D$ is $\mathcal{O}_X(D)^{-1}$. We tensor $0 \to \mathcal{O}_X(D)^{-1} \to \mathcal{O}_X \to \mathcal{O}_D \to 0$ with $\mathcal{N}_I$. In the sum of part 1 the terms for $I$ and for $I \cup \{n\}$ give together
$$ (-1)^{\lvert I\rvert}\bigl(\chi(\mathcal{N}_I) - \chi(\mathcal{N}_I \otimes \mathcal{O}_X(D)^{-1})\bigr) = (-1)^{\lvert I\rvert}\chi(\mathcal{N}_I|_D) . $$
The sum over all $I$ is the number on $D$.

5. Let $cz^n$ be the term of degree $n$ of $\chi(\mathcal{F} \otimes \mathcal{L}^z)$. The Snapper polynomial for $n$ copies of $\mathcal{L}$ is this polynomial at $z = z_1 + \dots + z_n$. The coefficient of $z_1 \cdots z_n$ in $c(z_1 + \dots + z_n)^n$ is $n!\,c$, and the terms of lower degree give nothing. The second claim is @thm:hpol-polynomial.

6. For $n = 1$ part 1 gives $(\mathcal{L}) = \chi(\mathcal{O}_X) - \chi(\mathcal{L}^{-1}) = -\deg\mathcal{L}^{-1} = \deg\mathcal{L}$ by @def:rrcv-degree and @thm:rrcv-degree. For $n = 2$ part 1 is the formula @eq:rrsf-intersection.
:::

Part 4 has no condition on the position of $D$. For example $D$ may be a component of the divisors of the other $\mathcal{L}_i$. If all $\mathcal{L}_i = \mathcal{O}_X(D_i)$ and the divisors $D_i$ meet well, part 4 cuts $X$ down to a finite scheme, and the number is the dimension over $k$ of its ring.

::: example ex:hpol-products (Projective spaces and the quadric)

1. On $\mathbb{P}^n_k$ let $\mathcal{L}_i = \mathcal{O}(d_i)$. The Snapper polynomial is $\binom{d_1z_1 + \dots + d_nz_n + n}{n}$. Its part of degree $n$ is $\frac{1}{n!}(d_1z_1 + \dots + d_nz_n)^n$. So $(\mathcal{O}(d_1) \cdots \mathcal{O}(d_n)) = d_1d_2 \cdots d_n$, the number in Bézout's theorem.
2. On $\mathbb{P}^1_k \times_k \mathbb{P}^1_k$ take $\mathcal{L}_1 = \mathcal{O}(a, b)$ and $\mathcal{L}_2 = \mathcal{O}(c, d)$. The polynomial is $(az_1 + cz_2 + 1)(bz_1 + dz_2 + 1)$, and $(\mathcal{O}(a, b) \cdot \mathcal{O}(c, d)) = ad + bc$. So $\mathcal{O}(1, 0)$ has the self-intersection number $0$, and $(\mathcal{O}(a, b)^2) = 2ab$. For $\mathcal{O}(1, 1)$ this is $2$, the degree of the quadric.
:::

::: example ex:hpol-bundle (The degree of a projective bundle)
Let $C$ be a smooth projective curve over $k$, let $\mathcal{L}$ and $\mathcal{M}$ be invertible sheaves on $C$ of degrees $l$ and $l'$, and $\mathcal{E} = \mathcal{L} \oplus \mathcal{M}$. Let $\pi : X = \mathbb{P}(\mathcal{E}) \to C$ and $m \geq 0$. By @thm:cpsp-projective-bundle $\pi_\ast\mathcal{O}(m)$ is $\operatorname{Sym}^m\mathcal{E} = \bigoplus_{i=0}^m\mathcal{L}^i \otimes \mathcal{M}^{m-i}$, and the higher direct images are $0$. So by @cor:shfc-leray
$$ \chi(X, \mathcal{O}(m)) = \sum_{i=0}^m\bigl(il + (m - i)l' + \chi(\mathcal{O}_C)\bigr) = \frac{m(m + 1)}{2}(l + l') + (m + 1)\chi(\mathcal{O}_C) . $$
The coefficient of $m^2$ is $\frac{1}{2}(l + l')$. Hence $(\mathcal{O}(1)^2) = l + l' = \deg\mathcal{E}$ by part 5. If $\mathcal{O}(1)$ is very ample, then $X$ has the degree $\deg\mathcal{E}$ in this embedding. For $C = \mathbb{P}^1$ and $\mathcal{E} = \mathcal{O}(1) \oplus \mathcal{O}(1)$ this is again the quadric of degree $2$. If $k$ is algebraically closed and $C$ is connected, @prop:rrsf-ruled gives $(\mathcal{O}(1)^2) = \deg\mathcal{E}$ for every $\mathcal{E}$ of rank $2$.
:::

## A numerical test for ampleness

If $\mathcal{L}$ is ample on $X$, then $(\mathcal{L}^d \cdot Z) > 0$ for each integral closed subscheme $Z$ of dimension $d \geq 1$ (@exr:hpol-ample). The exercise has $X$ projective, and this is no restriction: a proper scheme over a field with an ample invertible sheaf is projective (@thm:lbd-ample, @prop:prj-quasi-proper). The converse also holds.

::: theorem thm:hpol-nakai (Nakai's criterion) {lean="none: Mathlib has no ample sheaves"}
Let $X$ be a proper scheme over an algebraically closed field, and $\mathcal{L}$ an invertible sheaf on $X$. Then $\mathcal{L}$ is ample if and only if $(\mathcal{L}^{\dim Z} \cdot Z) > 0$ for each integral closed subscheme $Z \subseteq X$ of positive dimension.
:::

We do not prove this theorem here, and no proof in this chapter uses it. Fujino and Miyamoto prove it, even for line bundles with real coefficients [@fujinomiyamoto2022, Theorem 1.3]. For the details of the criterion for line bundles they refer to Kleiman [@kleiman1966]. The case of surfaces is @thm:rrsf-nakai-moishezon, with a proof. The condition on all $Z$ is needed, and not only the one for $Z = X$: on the quadric $\mathcal{O}(-1, -1)$ has the number $2$.

::: check chk:hpol-snapper

1. What is the Snapper polynomial of $\mathcal{O}_X$ and $\mathcal{O}_X(1)$, $\mathcal{O}_X(1)$ for a plane cubic $X$? Which part of it is an intersection number?
2. What is $(\mathcal{O}(1, 2) \cdot \mathcal{O}(3, 1))$ on $\mathbb{P}^1 \times \mathbb{P}^1$?
3. Why does part 2 of the proposition give $(\mathcal{L}_1^{-1}\mathcal{L}_2 \cdots \mathcal{L}_n \cdot \mathcal{F}) = -(\mathcal{L}_1\mathcal{L}_2 \cdots \mathcal{L}_n \cdot \mathcal{F})$?
:::
