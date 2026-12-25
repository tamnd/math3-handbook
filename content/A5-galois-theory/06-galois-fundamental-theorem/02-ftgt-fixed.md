---
title: Fixed fields
---

The Galois group goes from fields to groups: a field $E$ between $K$ and $L$ gives the group $\operatorname{Gal}(L/E)$ of the automorphisms that fix it. This section builds the map in the other direction, from a group of automorphisms to the field of the elements it fixes, and measures the size of that field.

## The field of fixed elements

::: definition def:ftgt-fixed-field (Fixed field)
Let $L$ be a field and $H$ a set of automorphisms of $L$. The **fixed field** of $H$ is
$$ L^H = \{ a \in L : h(a) = a \text{ for every } h \in H \} . $$
:::

::: lean def:ftgt-fixed-field
:::

$L^H$ is a subfield of $L$. It contains 0 and 1, and if $h(a) = a$ and $h(b) = b$, then $h(a - b) = a - b$, $h(ab) = ab$ and $h(a^{-1}) = a^{-1}$ for $a \neq 0$. If $H \subseteq \operatorname{Gal}(L/K)$, then $K \subseteq L^H$, so $L^H$ is an intermediate field of $L/K$. The fixed field of a set is the fixed field of the subgroup it generates, so we may take $H$ to be a subgroup.

Fixing elements is the same idea as the fixed points of a group action (A3, @def:act-fixed-points). The group $H$ acts on the set $L$, and $L^H$ is the set of points fixed by all of $H$. What is new is that the set of fixed points is a field.

We now have two maps between the subgroups $H$ of $G = \operatorname{Gal}(L/K)$ and the intermediate fields $E$ of $L/K$:
$$ H \longmapsto L^H, \qquad E \longmapsto \operatorname{Gal}(L/E) . $$
Both reverse inclusion: a larger group fixes fewer elements, and a larger field is fixed by fewer automorphisms. Going there and back gives
$$ H \subseteq \operatorname{Gal}(L/L^H), \qquad E \subseteq L^{\operatorname{Gal}(L/E)} , $$
since every $h \in H$ fixes $L^H$, and every element of $E$ is fixed by $\operatorname{Gal}(L/E)$. The fundamental theorem says that both inclusions are equalities when $L/K$ is Galois. The first is Artin's theorem below. The second needs the extension to be normal and separable, and @sec:ftgt-galois proves it.

## Two first examples

::: example ex:ftgt-fixed-sqrt (Fixed fields in Q(√2, √3))
Let $L = \mathbb{Q}(\sqrt 2, \sqrt 3)$ with $\sigma \colon \sqrt 2 \mapsto -\sqrt 2$ and $\tau \colon \sqrt 3 \mapsto -\sqrt 3$, as in @ex:ftgt-four-groups. Every element of $L$ is $a = c_0 + c_1\sqrt 2 + c_2\sqrt 3 + c_3\sqrt 6$ with $c_i \in \mathbb{Q}$, and
$$ \sigma(a) = c_0 - c_1\sqrt 2 + c_2\sqrt 3 - c_3\sqrt 6 . $$
So $\sigma(a) = a$ exactly when $c_1 = c_3 = 0$, and $L^{\langle\sigma\rangle} = \mathbb{Q}(\sqrt 3)$. In the same way $L^{\langle\tau\rangle} = \mathbb{Q}(\sqrt 2)$ and $L^{\langle\sigma\tau\rangle} = \mathbb{Q}(\sqrt 6)$. The whole group fixes only $c_0$, so $L^{V_4} = \mathbb{Q}$.
:::

For a larger field the coordinates are harder to write. An element fixed by a subgroup can be built without them, by adding up an orbit.

::: example ex:ftgt-period (A sum over an orbit in Q(ζ₇))
Let $\zeta = e^{2\pi i/7}$ and $H = \langle\sigma_2\rangle$, where $\sigma_2(\zeta) = \zeta^2$ as in @ex:ftgt-zeta7. The powers of 2 modulo 7 are $2, 4, 1$, so $H = \{1, \sigma_2, \sigma_4\}$ has order 3. It moves $\zeta \mapsto \zeta^2 \mapsto \zeta^4 \mapsto \zeta$ (@fig:ftgt-fixed-field). The sum
$$ \eta = \zeta + \zeta^2 + \zeta^4 $$
is fixed by $\sigma_2$, since $\sigma_2$ permutes its three terms. So $\eta \in L^H$. The other three roots give $\eta' = \zeta^3 + \zeta^5 + \zeta^6$. Then $\eta + \eta' = -1$, the sum of all six nontrivial roots. Multiplying out, $\eta\eta' = 3 + (\zeta + \dots + \zeta^6) = 2$, so $\eta$ and $\eta'$ are the roots of $x^2 + x + 2$, and
$$ \eta = \frac{-1 + \sqrt{-7}}{2} . $$
So $\mathbb{Q}(\sqrt{-7}) \subseteq L^H$. Gauss called sums like $\eta$ periods.
:::

::: figure fig:ftgt-fixed-field {fig=a5-ftgt-fixed-field width=0.55}
The seventh roots of unity on the unit circle. The automorphism $\sigma_2 \colon \zeta \mapsto \zeta^2$ moves $\zeta \to \zeta^2 \to \zeta^4 \to \zeta$ (arrows). The sum $\eta$ of this orbit is fixed by $\sigma_2$. It is the point $(-1 + i\sqrt 7)/2$, and the sum $\eta'$ of the other three roots is its complex conjugate.
:::

Is $L^H$ larger than $\mathbb{Q}(\sqrt{-7})$? Its degree over $\mathbb{Q}$ is not yet known. Artin's theorem gives it: $[L : L^H] = \lvert H\rvert = 3$, so $[L^H : \mathbb{Q}] = 2$, and $L^H = \mathbb{Q}(\sqrt{-7})$.

## Dedekind's theorem

The proof of Artin's theorem uses linear algebra over $L$, and it starts from a statement about maps from a group to a field.

::: definition def:ftgt-character (Character)
Let $G$ be a group and $L$ a field. A **character of a group** $G$ into $L$ is a group homomorphism $\chi \colon G \to L^\times$ to the multiplicative group of $L$.
:::

::: lean def:ftgt-character
:::

Every field homomorphism $\sigma \colon L \to M$ restricts to a character $L^\times \to M^\times$, since $\sigma(ab) = \sigma(a)\sigma(b)$ and $\sigma(a) \neq 0$ for $a \neq 0$. Characters with values in $L$ can be added and multiplied by elements of $L$, as functions $G \to L$. A relation among characters is an equation $c_1\chi_1 + \dots + c_n\chi_n = 0$ with $c_i \in L$, which means $\sum c_i\chi_i(g) = 0$ for every $g \in G$. The next theorem, the **independence of characters**, says that there is no relation but the trivial one.

::: theorem thm:ftgt-dedekind (Dedekind's theorem on the independence of characters)
Let $\chi_1, \dots, \chi_n$ be distinct characters of a group $G$ into a field $L$. If $c_1, \dots, c_n \in L$ and
$$ c_1\chi_1(g) + \dots + c_n\chi_n(g) = 0 \quad \text{for every } g \in G , $$
then $c_1 = \dots = c_n = 0$.
:::

::: proof
Suppose not, and choose a relation with the fewest nonzero coefficients. Drop the characters whose coefficient is 0 and renumber, so that $c_1, \dots, c_m$ are all nonzero. Then $m \geq 2$, since $c_1\chi_1(g) = 0$ forces $c_1 = 0$, as $\chi_1(g) \neq 0$.

Since $\chi_1 \neq \chi_m$, there is $h \in G$ with $\chi_1(h) \neq \chi_m(h)$. Apply the relation to $hg$, and use $\chi_i(hg) = \chi_i(h)\chi_i(g)$:
$$ \sum_{i=1}^m c_i\chi_i(h)\chi_i(g) = 0 \quad \text{for every } g . $$
Multiply the original relation by $\chi_m(h)$ and subtract:
$$ \sum_{i=1}^{m-1} c_i\bigl(\chi_i(h) - \chi_m(h)\bigr)\chi_i(g) = 0 \quad \text{for every } g . $$
The term with $i = m$ has dropped out, and the coefficient of $\chi_1$ is $c_1(\chi_1(h) - \chi_m(h)) \neq 0$. This is a nontrivial relation with fewer than $m$ nonzero coefficients, a contradiction.
:::

::: lean thm:ftgt-dedekind
:::

For automorphisms the theorem says this. If $\sigma_1, \dots, \sigma_n$ are distinct automorphisms of $L$ and $\sum c_i\sigma_i(a) = 0$ for every $a \in L$, then every $c_i$ is 0. Apply the theorem with $G = L^\times$. The case $a = 0$ adds nothing.

::: example ex:ftgt-dedekind-matrix (Four automorphisms on a basis)
For $L = \mathbb{Q}(\sqrt 2, \sqrt 3)$, write the four automorphisms $1, \sigma, \tau, \sigma\tau$ against the basis $1, \sqrt 2, \sqrt 3, \sqrt 6$. The matrix of values $\chi(w)$ has rows
$$ (1, \sqrt 2, \sqrt 3, \sqrt 6), \quad (1, -\sqrt 2, \sqrt 3, -\sqrt 6), \quad (1, \sqrt 2, -\sqrt 3, -\sqrt 6), \quad (1, -\sqrt 2, -\sqrt 3, \sqrt 6) . $$
Take the factors $\sqrt 2$, $\sqrt 3$ and $\sqrt 6$ out of the last three columns. What is left is a matrix of signs whose four rows are orthogonal, each of length 2, and its determinant is 16. So the determinant of the matrix of values is $16\sqrt 2\sqrt 3\sqrt 6 = 96 \neq 0$. A relation $\sum c_i\sigma_i = 0$ with $c \neq 0$ would make the rows dependent. So here Dedekind's theorem is the statement that a matrix is invertible.
:::

## Artin's theorem

::: theorem thm:ftgt-artin (Artin's theorem)
Let $H$ be a finite group of automorphisms of a field $L$, and $F = L^H$. Then

1. $[L : F] = \lvert H\rvert$;
2. $\operatorname{Gal}(L/F) = H$.
:::

::: proof
Let $H = \{\sigma_1, \dots, \sigma_n\}$ with $\sigma_1 = 1$.

First, $[L : F] \geq n$. Suppose that $L$ has a basis $w_1, \dots, w_m$ over $F$ with $m < n$. The $m$ linear equations
$$ \sum_{i=1}^n \sigma_i(w_j)\,x_i = 0, \qquad j = 1, \dots, m , $$
in the $n$ unknowns $x_i$ have a solution $x \in L^n$ with $x \neq 0$. Each $a \in L$ is $a = \sum_j b_jw_j$ with $b_j \in F$, and $\sigma_i(b_j) = b_j$. So
$$ \sum_i x_i\sigma_i(a) = \sum_j b_j \sum_i x_i\sigma_i(w_j) = 0 $$
for every $a \in L$. This is a nontrivial relation among the $\sigma_i$, which @thm:ftgt-dedekind rules out.

Next, $[L : F] \leq n$. Let $w_1, \dots, w_{n+1} \in L$; we show that they are linearly dependent over $F$. The $n$ equations
$$ \sum_{j=1}^{n+1} \sigma_i(w_j)\,x_j = 0, \qquad i = 1, \dots, n , $$
in $n + 1$ unknowns have a solution $x \neq 0$ in $L^{n+1}$ (@fig:ftgt-artin). Choose one with the fewest nonzero entries. Renumber so that $x_1 \neq 0$, and divide by $x_1$, so that $x_1 = 1$.

Let $\tau \in H$. Applying $\tau$ to the equation of row $i$ gives $\sum_j \tau\sigma_i(w_j)\tau(x_j) = 0$. As $i$ runs over $1, \dots, n$, the products $\tau\sigma_i$ run over all of $H$ once each. So $\tau(x) = (\tau(x_1), \dots, \tau(x_{n+1}))$ is a solution too, and so is $x - \tau(x)$. Its first entry is $1 - \tau(1) = 0$, and it is 0 wherever $x$ is 0. So it has fewer nonzero entries than $x$, and by the choice of $x$ it is 0. So $\tau(x_j) = x_j$ for every $j$ and every $\tau \in H$, that is $x_j \in F$.

Now look at the row with $\sigma_1 = 1$: $\sum_j w_jx_j = 0$, with $x_j \in F$ and $x_1 = 1$. So $w_1, \dots, w_{n+1}$ are dependent over $F$. Hence $[L : F] \le n$, and part 1 is proved.

For part 2, every element of $H$ fixes $F$, so $H \subseteq \operatorname{Gal}(L/F)$. By @prop:sepn-aut-equality, $\lvert\operatorname{Gal}(L/F)\rvert \le [L : F] = n = \lvert H\rvert$. So the two groups are equal.
:::

::: lean thm:ftgt-artin
:::

::: figure fig:ftgt-artin {fig=a5-ftgt-artin width=0.8}
The linear system in the second half of the proof, for $n = 3$. Row $i$ holds the values $\sigma_i(w_1), \dots, \sigma_i(w_4)$. Three equations in four unknowns always have a solution $x \neq 0$, and the shortest such solution turns out to have its entries in the fixed field.
:::

The theorem needs no base field: any finite group of automorphisms of any field will do. The base field comes out of the group as $L^H$. This is the reverse of Chapter 2, where we started from $K$ and $f$ and found the group.

::: example ex:ftgt-fixed-kappa (The fixed field of a transposition)
In $L = \mathbb{Q}(\theta, \omega)$ with $\theta = \sqrt[3]{2}$, complex conjugation $\kappa$ fixes $\theta$, so $\mathbb{Q}(\theta) \subseteq L^{\langle\kappa\rangle}$. By @thm:ftgt-artin, $[L : L^{\langle\kappa\rangle}] = 2$, so $[L^{\langle\kappa\rangle} : \mathbb{Q}] = 3 = [\mathbb{Q}(\theta) : \mathbb{Q}]$. Hence $L^{\langle\kappa\rangle} = \mathbb{Q}(\theta)$. The same count finishes @ex:ftgt-period: $L^{\langle\sigma_2\rangle} = \mathbb{Q}(\sqrt{-7})$.
:::

The pattern of the example is the one to use. Find some elements fixed by $H$, compute the degree of the field they generate, and compare with $[L : K]/\lvert H\rvert$. If the degrees agree, the fixed field has been found.

::: check chk:ftgt-fixed
1. Find the fixed field of $\sigma\tau$ in $\mathbb{Q}(\sqrt 2, \sqrt 3)$ directly from the coordinates, as in @ex:ftgt-fixed-sqrt.
2. Let $H = \{1, \sigma_6\}$ in $\operatorname{Gal}(\mathbb{Q}(\zeta)/\mathbb{Q})$ with $\zeta = e^{2\pi i/7}$. Which real number is $\zeta + \sigma_6(\zeta)$? What is $[L^H : \mathbb{Q}]$?
3. Let $\chi_1, \chi_2 \colon \mathbb{Z} \to \mathbb{C}^\times$ be $\chi_1(k) = 2^k$ and $\chi_2(k) = 3^k$. Show directly that $c_12^k + c_23^k = 0$ for all $k$ forces $c_1 = c_2 = 0$.
:::
