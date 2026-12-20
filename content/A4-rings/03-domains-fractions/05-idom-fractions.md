---
title: Fields of fractions
---

The companion volume built the rationals from the integers. A rational number is a class of pairs $(a, b)$ of integers with $b \neq 0$, and two pairs $(a, b)$ and $(c, d)$ give the same rational when $ad = bc$ (@def:rat-pair). The construction uses only the rules of a commutative ring and cancellation. So it works for every integral domain, and it gives a field that contains the domain.

## The relation on pairs

Let $R$ be an integral domain, and let $R^{*} = R \setminus \{0\}$. On the set $R \times R^{*}$ of the pairs $(a, b)$ with $b \neq 0$, let
$$ (a, b) \sim (c, d) \quad \text{when} \quad ad = bc . $$

::: proposition prop:idom-pairs-relation (The relation is an equivalence)
The relation $\sim$ is an [[equivalence-relation|equivalence relation]] on $R \times R^{*}$.
:::

::: proof
It is reflexive, since $ab = ba$, and symmetric, since $ad = bc$ gives $cb = da$. For transitivity, let $ad = bc$ and $cf = de$. Multiply the first equation by $f$ and use the second: $adf = bcf = bde$. So $d(af - be) = 0$. Since $d \neq 0$ and $R$ is a domain, $af = be$, and $(a, b) \sim (e, f)$.
:::

::: lean prop:idom-pairs-relation
:::

This is the proof of the companion volume, word for word. Its only step beyond the ring rules is the cancellation of $d$. Without it the relation fails to be transitive. In $\mathbb{Z}/6$, allow all pairs with a nonzero second entry. Then $(1, 1) \sim (3, 3)$, since $1 \cdot 3 = 1 \cdot 3$, and $(3, 3) \sim (3, 1)$, since $3 \cdot 1 = 3 \cdot 3 = 3$. But $(1, 1) \not\sim (3, 1)$, since $1 \cdot 1 \neq 1 \cdot 3$. @fig:idom-pairs shows the pairs in both cases.

::: figure fig:idom-pairs {fig=a4-idom-pairs width=0.95}
Left: the pairs $(a, b)$ of integers with $b \neq 0$, drawn with $b$ across and $a$ up. The class of $\tfrac12$ is the set of the marked points $(1, 2)$, $(2, 4)$, $(3, 6)$ and their negatives, on a line through $0$. Right: the pairs $(a, b)$ of $\mathbb{Z}/6$ with $b \neq 0$. The shaded cells are the pairs related to $(3, 3)$. Two of them, $(1, 1)$ and $(3, 1)$, are ringed: they are not related to each other.
:::

We write $\frac{a}{b}$, or $a/b$, for the [[equivalence-class|equivalence class]] of $(a, b)$. So $a/b = c/d$ exactly when $ad = bc$. In particular, $a/b = ac/bc$ for every $c \neq 0$.

## The operations

On the classes we define the sum and the product of school:
$$ \frac{a}{b} + \frac{c}{d} = \frac{ad + bc}{bd}, \qquad \frac{a}{b} \cdot \frac{c}{d} = \frac{ac}{bd} . $$ {#eq:idom-frac-ops}
Here $bd \neq 0$ since $R$ is a domain, so the right sides are classes of pairs in $R \times R^{*}$. This is the second place where we need the domain.

The operations are well defined: the result does not depend on the pairs that we choose. Let $a/b = a'/b'$, so that $ab' = a'b$. For the product, $ac \cdot b'd = a'c \cdot bd$, since both sides equal $ab'cd$. For the sum,
$$ (ad + bc)b'd = ab'd^2 + bb'cd = a'bd^2 + bb'cd = (a'd + b'c)bd . $$
So the results for $(a, b)$ and for $(a', b')$ agree. The same argument applies to the second pair.

::: definition def:idom-field-of-fractions (Field of fractions)
Let $R$ be an integral domain. The **field of fractions** of $R$ is the set $\operatorname{Frac} R$ of the classes $a/b$ with $a, b \in R$ and $b \neq 0$, with the operations of @eq:idom-frac-ops.
:::

::: lean def:idom-field-of-fractions
:::

::: theorem thm:idom-fraction-field (The field of fractions is a field)
Let $R$ be an integral domain.

1. $\operatorname{Frac} R$ is a field, with zero $0/1$ and identity $1/1$.
2. The map $\iota : R \to \operatorname{Frac} R$, $\iota(a) = a/1$, is a one to one ring homomorphism.
3. Every element of $\operatorname{Frac} R$ is $\iota(a)\iota(b)^{-1}$ for some $a$ and $b \neq 0$ in $R$.
:::

::: proof
1. The rules of a commutative ring hold for the classes, because each one is an identity between expressions in $a, b, c, d, e, f$. For example, both sides of the distributive law reduce to $(acf + ade)/(bdf)$, after the factor $b$ is cancelled with $a/b = ac/bc$. The checks are those of @prop:rat-pair-field-ops, with $R$ in place of $\mathbb{Z}$. Next, $1/1 \neq 0/1$, since $1 \cdot 1 \neq 0 \cdot 1$. Let $a/b \neq 0/1$. Then $a \neq 0$, so $b/a$ is a class, and $(a/b)(b/a) = ab/ba = 1/1$. So $\operatorname{Frac} R$ is a field.
2. By @eq:idom-frac-ops, $a/1 + c/1 = (a + c)/1$ and $(a/1)(c/1) = ac/1$, and $\iota(1) = 1/1$. If $a/1 = 0/1$, then $a \cdot 1 = 0 \cdot 1$, so $a = 0$. So the kernel of $\iota$ is $0$.
3. $a/b = (a/1)(1/b)$, and $1/b$ is the inverse of $b/1$.
:::

::: lean thm:idom-fraction-field
:::

As for the rationals, we identify $a$ with $a/1$. Then $R$ is a subring of $\operatorname{Frac} R$, and $a/b = ab^{-1}$ is a quotient in this field.

## Examples

::: example ex:idom-fraction-fields (Fields of fractions)
1. $\operatorname{Frac} \mathbb{Z} = \mathbb{Q}$. This is the construction of the companion volume.
2. If $F$ is a field, then $\operatorname{Frac} F = F$. Indeed each class $a/b$ equals $(ab^{-1})/1$, since $a \cdot 1 = b \cdot ab^{-1}$.
3. For a field $F$, $\operatorname{Frac} F[x]$ is the field $F(x)$ of the quotients $f/g$ of polynomials with $g \neq 0$. For $F = \mathbb{R}$, these are the rational functions of school, as formal quotients. A2 met $\mathbb{Q}(x)$ and $\mathbb{F}_p(x)$.
4. $\operatorname{Frac} \mathbb{Z}[x] = \mathbb{Q}(x)$ too, since $f/g = (mf)/(mg)$, and a common denominator $m$ clears all fractions in the coefficients.
:::

For a quadratic integer ring the field of fractions has a concrete form. Let $x$ and $y \neq 0$ lie in $\mathbb{Z}[\sqrt d]$. Then $x/y = x\bar y/N(y)$, as in @sec:idom-quadratic, and $N(y)$ is a nonzero integer. So every quotient has the form $r + s\sqrt d$ with rational $r$ and $s$.

::: example ex:idom-gaussian-fractions (The field Q(i))
Let $\mathbb{Q}(i)$ be the set of the complex numbers $r + si$ with $r, s \in \mathbb{Q}$. It is a subfield of $\mathbb{C}$: it is closed under products, and $(r + si)^{-1} = (r - si)/(r^2 + s^2)$. Every quotient of two Gaussian integers lies in it. For example,
$$ \frac{1 + 2i}{3 - i} = \frac{(1 + 2i)(3 + i)}{(3 - i)(3 + i)} = \frac{1 + 7i}{10} = \frac{1}{10} + \frac{7}{10}i . $$
Conversely, $r + si = (a + bi)/m$ for a common denominator $m$ of $r$ and $s$. So $\mathbb{Q}(i)$ is the set of the quotients $x/y$ with $x$, $y$ in $\mathbb{Z}[i]$, and $\operatorname{Frac} \mathbb{Z}[i]$ is a copy of $\mathbb{Q}(i)$. @sec:idom-universal makes this precise, and @exr:idom-frac-gaussian proves it. In the same way, $\operatorname{Frac} \mathbb{Z}[\sqrt 2]$ is a copy of the field $\mathbb{Q}(\sqrt 2)$ of the real numbers $r + s\sqrt 2$ with rational $r$ and $s$.
:::

@fig:idom-tower in @sec:idom-localization draws three of these pairs of rings: $\mathbb{Z}$ in $\mathbb{Q}$, $\mathbb{Z}[i]$ in $\mathbb{Q}(i)$ and $F[x]$ in $F(x)$.

::: pitfall pit:idom-frac-needs-domain (Only domains have a field of fractions)
A ring with zero divisors cannot lie in a field, since a subring of a field is a domain. So the construction must fail for $\mathbb{Z}/6$, and it fails in two places: the relation is not transitive, and the product $bd$ of two denominators can be $0$. @sec:idom-localization keeps only some denominators, which avoids both problems.
:::

::: check chk:idom-fractions
1. In $\operatorname{Frac} \mathbb{Z}$, which of the pairs $(2, 6)$, $(-1, -3)$, $(5, 15)$ and $(3, 1)$ are related to $(1, 3)$?
2. In $\mathbb{Q}(x)$, compute $\dfrac{1}{x} + \dfrac{1}{x + 1}$ and $\dfrac{x}{x + 1} \cdot \dfrac{x + 1}{x^2}$.
3. Write $\dfrac{2 + i}{1 + i}$ and $\dfrac{1}{1 + \sqrt 2}$ in the forms $r + si$ and $r + s\sqrt 2$.
:::
