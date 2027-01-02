---
title: Posner's theorem
---

A prime algebra with an identity becomes a central simple algebra when we invert its nonzero central elements. The dimension of this algebra over its center measures the algebra.

## The theorem

Let $R$ be a prime $k$-algebra with $1$ and center $Z$. A nonzero $z \in Z$ is not a zero divisor in $R$: if $zr = 0$, then $z R r = R z r = 0$, so $r = 0$ because $R$ is prime. So $Z \setminus \{0\}$ is a multiplicative set. It is a left denominator set (@def:oreq-denominator-set): the Ore condition holds with $s' = s$ and $r' = r$, since $s$ is central, and left reversibility holds since $s$ is not a zero divisor.

::: theorem thm:cpol-posner (Posner) {lean="none: Mathlib has OreLocalization but no polynomial identities"}
Let $k$ be a field, and $R$ a prime $k$-algebra with $1$ that satisfies a polynomial identity of degree $d$. Let $Z$ be the center of $R$.

1. $Z$ is a commutative domain, and $zr \neq 0$ for all nonzero $z \in Z$ and $r \in R$.
2. Let $Q = (Z \setminus \{0\})^{-1} R$ and $F = (Z \setminus \{0\})^{-1} Z$. Then $F$ is a field isomorphic to the field of fractions of $Z$, and $F$ is the center of $Q$. The ring $Q$ is simple, and $\dim_F Q = n^2$ for an integer $n$ with $2n \leq d$.
3. Every regular element of $R$ is a unit of $Q$. The set $\mathcal{C}$ of regular elements of $R$ is a left denominator set, and $\mathcal{C}^{-1} R \cong Q$. The ring $R$ is left and right Goldie.
4. $R$ satisfies $s_{2n}$, and $R$ satisfies no polynomial identity of degree less than $2n$.
:::

We call @thm:cpol-posner **Posner's theorem**. Brešar reports a theorem of Posner from 1960 [@posner1960]. It says that a prime PI-ring has a two-sided classical ring of quotients that is a finite-dimensional central simple algebra [@bresar2010, Section 1]. After central polynomials were found, it was noticed by different authors that this ring is the algebra of central quotients [@bresar2010, Section 1]. Part 2 is this later form. Brešar lists the ingredients of the standard proof of this form. Among them are Kaplansky's theorem, Amitsur's theorem on the radical of the polynomial ring, the absence of nonzero nil ideals in semiprime PI-rings, and central polynomials [@bresar2010, Section 1]. Our proof uses these ingredients. @fig:cpol-posner shows the four rings.

::: figure fig:cpol-posner {fig=a18-cpol-posner width=0.8}
The rings of @thm:cpol-posner as a square, with the example of @ex:cpol-posner-b in brackets. The ring $R$ contains its center $Z$. Inverting the nonzero elements of $Z$ turns $Z$ into the field $F$ and $R$ into the central simple algebra $Q$ of dimension $n^2$ over $F$. For the example, $R = B$, $Z = k[s]$, $Q = M_2(k(s))$, $F = k(s)$ and $n = 2$.
:::

::: proof
We write $\varphi : R \to Q$ for the map of @def:oreq-left-fractions and $s^{-1} r$ for $\varphi(s)^{-1} \varphi(r)$.

1. The ring $Z$ is commutative and contains $1 \neq 0$. The argument before the theorem shows that $zr = 0$ forces $r = 0$ when $z \neq 0$. With $r \in Z$ this says that $Z$ is a domain.

2. *The ring $Q$.* By @thm:oreq-localization, $Q$ exists. By condition 3 of @def:oreq-left-fractions and part 1, $\varphi$ is one to one, and we regard $R$ as a subring of $Q$. For $s \in Z \setminus \{0\}$ and $r \in R$ we have $sr = rs$, so $r s^{-1} = s^{-1} r$. Hence each $s^{-1}$ is central in $Q$.

*An identity.* The algebra $R \neq 0$ satisfies a multilinear identity $f$ of degree $m \leq d$ (@prop:plyi-linearization). Let $q_i = s_i^{-1} r_i$ in $Q$. The $s_i^{-1}$ are central and $f$ is multilinear, so $f(q_1, \dots, q_m) = (s_1 \cdots s_m)^{-1} f(r_1, \dots, r_m) = 0$. So $Q$ satisfies $f$.

*$Q$ is simple.* Let $J \neq 0$ be an ideal of $Q$, with $s^{-1} r \in J$ nonzero. Then $r = s \cdot s^{-1} r \in J \cap R$ and $r \neq 0$. So $J \cap R$ is a nonzero ideal of $R$. A prime ring is semiprime, so @thm:cpol-rowen gives $z \in J \cap Z$ with $z \neq 0$. This $z$ is a unit of $Q$, so $J = Q$.

*The center.* The elements of $F$ are central in $Q$. Let $q = s^{-1} r$ be central in $Q$. Then $r = sq$ commutes with every element of $R$, so $r \in Z$ and $q \in F$. So $F$ is the center of $Q$. Every nonzero $s^{-1} z \in F$ has the inverse $z^{-1} s$, so $F$ is a field. The map $z/s \mapsto s^{-1} z$ from the field of fractions of $Z$ to $F$ is an isomorphism (A4, @thm:idom-fraction-field).

*The dimension.* The ring $Q$ is simple, so it is left primitive (@prop:prmt-basic, part 1). It is a $k$-algebra that satisfies $f$. By @thm:plyi-kaplansky, $\dim_F Q = n^2$ with $2n \leq m \leq d$.

3. *Regular elements.* Let $c \in R$ be regular. The map $\lambda : Q \to Q$ with $\lambda(q) = cq$ is $F$-linear, since $F$ is central. It is one to one: if $c s^{-1} r = s^{-1} c r = 0$, then $cr = 0$ and $r = 0$. Since $\dim_F Q$ is finite, $\lambda$ is onto, and $cq = 1$ for some $q$. In the same way $q' c = 1$ for some $q' \in Q$. Then $q' = q' c q = q$, and $c$ is a unit of $Q$.

*The classical ring of fractions.* We check the conditions of @def:oreq-left-fractions for $\mathcal{C}$ and the inclusion $R \subseteq Q$. Condition 1 holds by the previous step. Condition 2 holds since $Z \setminus \{0\} \subseteq \mathcal{C}$. For condition 3, the kernel is $0$, and $cr = 0$ with $c \in \mathcal{C}$ gives $r = 0$. By @thm:oreq-localization, part 1, the set $\mathcal{C}$ is a left denominator set. By part 3 of the same theorem, $\mathcal{C}^{-1} R \cong Q$.

*Goldie.* By @thm:plyi-kaplansky, $Q \cong M_r(D)$ for a division ring $D$, and this ring is semisimple (A6, @thm:artw-matrix-simple). By part 1 of @thm:gold-goldie, $R$ is left Goldie. The opposite ring $R^{\text{op}}$ is prime with center $Z$. It satisfies the polynomial of degree $d$ obtained by writing each word of the identity of $R$ backwards. The argument above, applied to $R^{\text{op}}$, shows that $R^{\text{op}}$ is left Goldie. So $R$ is right Goldie (@def:gold-goldie).

4. The ring $Q$ satisfies $s_{2n}$ by @cor:plyi-kaplansky-standard, and so does its subring $R$. Suppose that $R$ satisfies an identity of degree $e < 2n$. By @prop:plyi-linearization it satisfies a multilinear identity $h$ of degree at most $e$, and $Q$ satisfies $h$ as in part 2. By part 2 of @prop:plyi-extension, $Q \otimes_F \bar F$ satisfies $h$, for an algebraic closure $\bar F$ of $F$. But $Q \otimes_F \bar F \cong M_n(\bar F)$ by A6, @prop:csa-dimension-square, and $M_n(\bar F)$ satisfies no identity of degree less than $2n$ (@prop:plyi-staircase, part 3).
:::

## The PI-degree

::: definition def:cpol-pi-degree (PI-degree) {lean="none: Mathlib has no polynomial identities"}
Let $R$ be a prime $k$-algebra with $1$ that satisfies a polynomial identity. The **PI-degree** of $R$ is the integer $n$ of @thm:cpol-posner, so that $\dim_F Q = n^2$.
:::

By part 4 of @thm:cpol-posner, the least degree of an identity of $R$ is $2n$. So the PI-degree depends only on the identities of $R$. A prime commutative algebra is a domain, and it has PI-degree $1$ (@exr:cpol-commutative-degree).

::: proposition prop:cpol-free-over-center (Algebras free over the center) {lean="none: Mathlib has Module.Free but no polynomial identities"}
Let $k$ be a field and $R$ a prime $k$-algebra with $1$. Let $Z$ be its center, and let $R$ be a free $Z$-module with a basis $e_1, \dots, e_N$. Then $R$ is isomorphic to a subring of $M_N(Z)$, it satisfies $s_{2N}$, and $N = n^2$ for the PI-degree $n$ of $R$.
:::

::: proof
For $r \in R$, the map $L_r : R \to R$ with $L_r(u) = ru$ is $Z$-linear, since $Z$ is central. Let $\mu(r) \in M_N(Z)$ be its matrix in the basis $e_1, \dots, e_N$. Then $\mu$ keeps sums and products, and it is one to one since $L_r(1) = r$. By @thm:plyi-amitsur-levitzki, $M_N(Z)$ satisfies $s_{2N}$, and so does $R$. So @thm:cpol-posner applies. The elements $e_i$ span $Q$ over $F$, since $s^{-1} \sum_i z_i e_i = \sum_i (s^{-1} z_i) e_i$. They are linearly independent over $F$: multiply a relation by a common denominator in $Z \setminus \{0\}$ to get a relation over $Z$. So $\dim_F Q = N$, and $N = n^2$.
:::

## Examples

::: example ex:cpol-posner-matrices (Matrices over a polynomial ring)
Let $R = M_2(k[s])$. It is prime (@prop:prsr-first-examples, parts 1 and 3). A matrix that commutes with every $E_{ij}$ is a scalar matrix, so the center is $k[s] I$. The matrix units are a basis over the center. By @prop:cpol-free-over-center the PI-degree is $2$, and $Q = M_2(k(s))$.
:::

::: example ex:cpol-posner-b (A prime algebra that is not a matrix ring)
Let $B$ be the set of matrices $\begin{bmatrix} a & b \\ c & d \end{bmatrix} \in M_2(k[s])$ with $b(0) = 0$ and $a(0) = d(0)$. It contains $I$. For a product, the entry $(1, 2)$ is $ab' + bd'$, with the value $0$ at $s = 0$. The difference of the diagonal entries is $aa' + bc' - cb' - dd'$, with the value $a(0)a'(0) - d(0)d'(0) = 0$ at $s = 0$. So $B$ is a subalgebra. It is generated by $sE_{12}$ and $E_{21}$ (@exr:cpol-b-generators).

*A basis over $k[s]$.* Write $b = s b_1$ and $a - d = s e$. Then
$$ \begin{bmatrix} a & b \\ c & d \end{bmatrix} = d \cdot I + e \cdot s E_{11} + b_1 \cdot s E_{12} + c \cdot E_{21} , $$
and $d, e, b_1, c \in k[s]$ are unique. So $I, sE_{11}, sE_{12}, E_{21}$ are a basis of $B$ over $k[s] I$.

*Prime, with center $k[s] I$.* All four entries of a matrix in $s M_2(k[s])$ vanish at $s = 0$, so $s M_2(k[s]) \subseteq B$. Let $u, w \in B$ be nonzero. Since $M_2(k[s])$ is prime, $u g w \neq 0$ for some $g \in M_2(k[s])$. Then $u (sg) w = s (u g w) \neq 0$, and $sg \in B$. So $B$ is prime. A central $z \in B$ commutes with each $s E_{ij} \in B$. So $s(z E_{ij} - E_{ij} z) = 0$, hence $z E_{ij} = E_{ij} z$, and $z$ is a scalar matrix. So $Z(B) = k[s] I$.

By @prop:cpol-free-over-center the PI-degree of $B$ is $2$. Since $s^{-1} (s E_{ij}) = E_{ij}$, the ring $Q$ is $M_2(k(s))$. But $E_{11} \notin B$, and $B$ is not isomorphic to a ring $M_2(C)$ (@exr:cpol-b-not-matrix).
:::

::: example ex:cpol-posner-quantum (The quantum plane at a root of unity)
Let $q \in k$ have order $l \geq 1$, and let $R = k_q[x, y]$ be the quantum plane (@def:skpl-quantum-plane), with $yx = qxy$. It is a domain (@prop:skpl-domain, part 2), so it is prime. Its center is $Z = k[x^l, y^l]$ (@prop:skpl-centre, part 2). The monomials $x^a y^b$ are a basis of $R$ over $k$. Write $a = l\alpha + i$ and $b = l\beta + j$ with $0 \leq i, j < l$. Then $x^a y^b = x^{l\alpha} y^{l\beta} \, x^i y^j$, since $x^l$ and $y^l$ are central. So the $x^i y^j$ with $0 \leq i, j < l$ span $R$ over $Z$. They are independent over $Z$, since the products $x^{l\alpha} y^{l\beta} \, x^i y^j$ are different monomials of the basis of $R$ over $k$. So $R$ is free over $Z$ with this basis. By @prop:cpol-free-over-center the PI-degree of $R$ is $l$.

The ring $Q$ is a domain, since $(s^{-1} r)(s'^{-1} r') = (ss')^{-1} r r'$. A domain of finite dimension over a central field is a division ring: left multiplication by a nonzero element is one to one, so it is onto. So $Q$ is a division algebra of dimension $l^2$ over $F$.
:::

::: example ex:cpol-posner-weyl (The Weyl algebra in characteristic $p$)
Let $k$ have characteristic $p > 0$, and let $A_1 = A_1(k)$. It is a domain (@thm:weya-simple, part 1), so it is prime. Its center is $k[x^p, \partial^p]$, and $A_1$ is free over it with the $p^2$ monomials $x^r \partial^s$, $0 \leq r, s < p$ (@prop:weya-centre, part 2). By @prop:cpol-free-over-center the PI-degree of $A_1$ is $p$. As for the quantum plane, $Q$ is a division algebra of dimension $p^2$ over its center.
:::

::: remark rem:cpol-posner-rings (Rings that are not algebras over a field)
The ring $M_2(\mathbb{Z})$ is prime and satisfies $s_4$, but it is not an algebra over a field, so @thm:cpol-posner does not cover it. Our proof uses @thm:plyi-kaplansky, which is stated for algebras over a field. Posner's theorem holds for all prime PI-rings [@bresar2010, Section 1]. For $M_2(\mathbb{Z})$ the center is $\mathbb{Z} I$, and inverting it gives $Q = M_2(\mathbb{Q})$.
:::

## Goldie's theorem and Posner's theorem

Part 3 of @thm:cpol-posner meets Goldie's theorem (@thm:gold-goldie). Goldie's theorem starts from the conditions on uniform dimension and annihilators. It gives a simple Artinian ring of fractions, but says little about its center. Posner's theorem starts from an identity. It proves the Goldie conditions, and its ring of fractions has finite dimension over a field. @fig:cpol-goldie compares the two.

::: figure fig:cpol-goldie {fig=a18-cpol-goldie width=0.9}
Two routes to a ring of fractions. On the left, Goldie's theorem takes a prime left Goldie ring to a simple Artinian ring $Q \cong M_r(D)$. On the right, Posner's theorem takes a prime algebra that satisfies a polynomial identity to a central simple algebra $Q$ of dimension $n^2$ over the field $F$. The second route inverts only central elements. Both routes end at the same ring: $Q$ is also the ring of fractions of Goldie's theorem.
:::

The Weyl algebra shows that the first route is wider. Let $k$ have characteristic $0$. The ring $A_1(k)$ is a Noetherian domain (@thm:weya-noetherian, @thm:weya-simple), so it is prime and left Goldie (@prop:gold-goldie-rings, part 3). It satisfies no identity (@prop:plyi-no-identity, part 2). So Goldie's theorem applies to $A_1(k)$, and Posner's theorem does not.

::: check chk:cpol-posner

1. Let $R = k[s]$. Find $Z$, $Q$, $F$ and the PI-degree.
2. In @ex:cpol-posner-b, write $E_{11}$ as $s^{-1} r$ with $r \in B$.
3. Let $R$ be a prime algebra of PI-degree $3$. What is the least degree of an identity of $R$? Can $R$ satisfy $s_4$?
:::
