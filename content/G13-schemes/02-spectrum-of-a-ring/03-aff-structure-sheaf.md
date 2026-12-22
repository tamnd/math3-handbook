---
title: The structure sheaf
---

## The functions on a basic open set

On $D(f)$ the element $f$ has no zero, so a good ring of functions on $D(f)$ contains $1/f$. The smallest candidate is $A_f$, the ring of the fractions $a/f^n$ (@def:lclz-away). But one open set can be $D(f)$ for many $f$.

::: example ex:aff-half-quarter (Two names for one ring)
In $\operatorname{Spec}\mathbb{Z}$ we have $D(2) = D(4)$, the set of all points except $(2)$. For $f = 2$ the functions are the fractions $a/2^n$, and for $f = 4$ they are the fractions $a/4^n$. The function $1/2$ of the first kind is $2/4$ in the second kind, and in general $a/2^n = 2^n a/4^n$. So both rings are the same subring $\mathbb{Z}[1/2]$ of $\mathbb{Q}$, and the function $1/2 = 2/4$ on $D(2)$ has the value $1/2 = 2 \in \mathbb{F}_3$ at $(3)$.
:::

For a general ring there is no field that contains all fractions, so we must compare $A_f$ and $A_g$ by a homomorphism.

::: lemma lem:aff-basic-inclusion (Inclusions of basic open sets)
Let $f, g \in A$. The following are equivalent.

1. $D(f) \subseteq D(g)$.
2. $f^n = bg$ for some $n \ge 1$ and $b \in A$.
3. The image of $g$ in $A_f$ is a unit.
:::

::: proof
The equivalence of 1 and 2 is @exr:prsp-basic-open. If $f^n = bg$, then $g \cdot b/f^n = 1$ in $A_f$. Conversely, let $g \cdot b/f^m = 1$ in $A_f$. Then $f^r(gb - f^m) = 0$ in $A$ for some $r \ge 0$, so $f^{r + m} = f^r b \cdot g$. Multiply by $f$ if $r + m = 0$. This is condition 2.
:::

So a function has a reciprocal on $D(f)$ exactly when it has no zero there. This suggests a definition that does not use the letter $f$ at all. For a basic open set $U$ let
$$ S(U) = \{ g \in A : U \subseteq D(g) \} $$
be the set of the elements without a zero on $U$. It contains $1$, and it is closed under products, because $D(gh) = D(g) \cap D(h)$. For $U' \subseteq U$ we have $S(U) \subseteq S(U')$. For an $A$-module $M$ we put
$$ \mathcal{O}(U) = S(U)^{-1}A , \qquad M(U) = S(U)^{-1}M . $$ {#eq:aff-values}
For $U' \subseteq U$ a fraction $m/g$ with $g \in S(U)$ is also a fraction with $g \in S(U')$. This gives restriction maps, and restrictions compose. No choice occurs in this definition.

::: lemma lem:aff-canonical (The values are the rings of fractions)
Let $U = D(f)$. Then $a/f^n \mapsto a/f^n$ is an isomorphism of rings $A_f \to \mathcal{O}(U)$, and $m/f^n \mapsto m/f^n$ is an isomorphism of groups $M_f \to M(U)$ for each $A$-module $M$. So if $D(f) = D(g)$, then there is an isomorphism $A_f \to A_g$. It is the only one that respects the homomorphisms from $A$.
:::

::: proof
The powers of $f$ are in $S(U)$, so the map $M_f \to M(U)$ is defined, and for $M = A$ it is a ring homomorphism. Let $g \in S(U)$. By @lem:aff-basic-inclusion there are $n$ and $b$ with $f^n = bg$. If $m/f^r = 0$ in $M(U)$, then $gm = 0$ for some $g \in S(U)$. So $f^n m = bgm = 0$, and $m/f^r = 0$ in $M_f$. Hence the map is injective. A fraction $m/g$ in $M(U)$ is equal to $bm/bg = bm/f^n$, so the map is onto.

If $D(f) = D(g) = U$, both $A_f$ and $A_g$ are isomorphic to $\mathcal{O}(U)$. In $A_g$ the image of $f$ is a unit, so by @thm:lclz-universal there is only one homomorphism $A_f \to A_g$ that respects the homomorphisms from $A$.
:::

From now on we write $A_f$ for $\mathcal{O}(D(f))$. If $f$ is nilpotent, then $D(f) = \varnothing$ and $A_f = 0$, as a sheaf needs it. For $D(1) = \operatorname{Spec} A$ we get $A$ itself.

::: example ex:aff-circle (One function with two formulas)
Let $k$ be a field and $A = k[x, y]/(x^2 + y^2 - 1)$, the ring of the circle. In $A$ we have
$$ x^2 = (1 - y)(1 + y) . $$ {#eq:aff-circle}
Where is $1 - y$ zero? A prime that contains $1 - y$ contains $x^2$, so it contains $x$. Since $A/(x, 1 - y) = k$, there is only one such prime, the point $q = (0, 1)$. So $D(1 - y)$ is the circle without $q$. On this set we have the function $s = x/(1 - y)$. On the smaller set $D(x)$ we also have $(1 + y)/x$, and by @eq:aff-circle both are equal there:
$$ \frac{x}{1 - y} = \frac{1 + y}{x} \in A_{x(1 - y)} . $$
The second formula seems to have a pole at the point $(0, -1)$. But there $1 - y$ has the value $2$. If $1 + 1 \ne 0$ in $k$, the first formula shows that $s$ is defined at $(0, -1)$ and has the value $0$. For $k = \mathbb{R}$ the number $s$ is the place where the line through $q$ and $(x, y)$ meets the $x$-axis.
:::

In this example one fraction describes the function on its whole domain. This does not always happen, and so we need gluing.

::: example ex:aff-no-denominator (A function without a common formula)
Let $k$ be a field, and let $A$ be the subring of the polynomial ring $B = k[a, b, c, d]$ that is generated over $k$ by
$$ x = ac , \quad y = bc , \quad u = ad , \quad v = bd . $$
Then $xv = abcd = yu$. On $D(x)$ we have the function $u/x$, and on $D(y)$ we have the function $v/y$. On $D(x) \cap D(y) = D(xy)$ they are equal, since $xv = yu$. If functions glue, there is one function $s$ on $U = D(x) \cup D(y)$.

There is no formula $s = h/g$ with $h, g \in A$ such that $g$ has no zero on $U$. If $g$ were such an element, then by @lem:aff-basic-inclusion $g$ would divide a power of $x = ac$ and a power of $y = bc$, in $A$ and so in $B$. By unique factorization in $B$, $g$ is a constant times a power $c^j$. All generators of $A$ have the same degree in $a, b$ as in $c, d$, so all monomials in elements of $A$ have this property. Hence $j = 0$ and $g$ is a constant. Then $s \in A$. But $s = u/x = d/c$ in the field of fractions of $B$, and this is not a polynomial.
:::

## Fractions that agree glue

We come to the main theorem of the section. First a case with numbers. The integers $6$, $10$ and $15$ have no common prime factor, so the sets $D(6)$, $D(10)$ and $D(15)$ cover $\operatorname{Spec}\mathbb{Z}$. The relation
$$ 1 = 6 + 10 - 15 $$ {#eq:aff-partition}
does for this cover what a [[partition-of-unity|partition of unity]] does on a manifold: it writes the function $1$ as a sum of three functions, each of which is zero outside one of the sets (@fig:aff-basis). Now let fractions $a_1/6$, $a_2/10$ and $a_3/15$ be equal as rational numbers. If $b$ is the common value, then $a_1 = 6b$, $a_2 = 10b$ and $a_3 = 15b$, so
$$ a_1 + a_2 - a_3 = (6 + 10 - 15) b = b . $$
So $b$ is an integer, and the relation computes it from the numerators. For $42/6$, $70/10$ and $105/15$ it gives $b = 42 + 70 - 105 = 7$.

::: figure fig:aff-basis {fig=g13-aff-basis width=0.95}
A partition of unity on $\operatorname{Spec}\mathbb{Z}$. Each row shows the values of one term of $1 = 6 + 10 - 15$ at the first primes. A term is zero at the primes outside its basic open set. At each prime at least one term is not zero, and the values in a column have the sum $1$.
:::

::: theorem thm:aff-exact (Fractions that agree on overlaps glue)
Let $A$ be a ring, let $f_1, \dots, f_n \in A$ generate the unit ideal, and let $M$ be an $A$-module. Then the sequence
$$ 0 \to M \xrightarrow{\ \alpha\ } \prod_{i = 1}^n M_{f_i} \xrightarrow{\ \beta\ } \prod_{i, j = 1}^n M_{f_i f_j} $$ {#eq:aff-exact}
is exact. Here $\alpha(m) = (m/1)_i$, and $\beta$ sends $(m_i)_i$ to the family of the differences $m_i - m_j$ in $M_{f_i f_j}$.
:::

::: proof
*Powers.* For each $N \ge 1$ the powers $f_1^N, \dots, f_n^N$ also generate the unit ideal. Otherwise a maximal ideal contains all $f_i^N$. It is prime, so it contains all $f_i$, and this is impossible. So we have a relation
$$ 1 = c_1 f_1^N + \dots + c_n f_n^N , \qquad c_i \in A . $$ {#eq:aff-relation}

*Injectivity.* Let $m \in M$ with $m/1 = 0$ in $M_{f_i}$ for all $i$. For each $i$ there is an exponent $N_i$ with $f_i^{N_i} m = 0$. Let $N \ge 1$ be at least as large as all $N_i$. Then @eq:aff-relation gives $m = \sum_i c_i f_i^N m = 0$.

*The composite is zero.* The images of $m/1$ in $M_{f_i f_j}$ from $M_{f_i}$ and from $M_{f_j}$ are both $m/1$.

*Gluing.* Let $(m_i)_i$ be in the kernel of $\beta$. We write $m_i = a_i/f_i^r$ with $a_i \in M$ and one exponent $r$ for all $i$. This is possible, since $a/f^s = f^{r - s}a/f^r$ for $r \ge s$. The equation $a_i/f_i^r = a_j/f_j^r$ in $M_{f_i f_j}$ says that a power of $f_i f_j$ kills $f_j^r a_i - f_i^r a_j$. There are finitely many pairs, so one exponent $N$ works for all of them:
$$ (f_i f_j)^N (f_j^r a_i - f_i^r a_j) = 0 \quad \text{for all } i, j . $$ {#eq:aff-agree}
Put $g_i = f_i^{N + r}$ and $b_i = f_i^N a_i$. Then $m_i = b_i/g_i$, and @eq:aff-agree says
$$ g_j b_i = g_i b_j \quad \text{for all } i, j . $$
The denominators can now be moved without an extra factor. Take a relation $1 = \sum_j c_j g_j$ from @eq:aff-relation, and put
$$ m = \sum_j c_j b_j . $$ {#eq:aff-glued}
For each $i$ we get $g_i m = \sum_j c_j g_i b_j = \sum_j c_j g_j b_i = b_i$. So $m/1 = b_i/g_i = m_i$ in $M_{f_i}$, and $\alpha(m) = (m_i)_i$.
:::

The proof uses three times that there are finitely many $f_i$: for the exponent $N$ in the first part, for the common exponents $r$ and $N$ in the last part, and because the sum in @eq:aff-glued must be finite. For an infinite family no common exponents need to exist. In @exr:aff-infinite-cover you prove the theorem for infinite families, and you see what goes wrong without the unit ideal.

## The sheaf

::: theorem thm:aff-structure-sheaf (The structure sheaf of a spectrum)
Let $A$ be a ring and $X = \operatorname{Spec} A$.

1. There is a sheaf of rings $\mathcal{O}_X$ on $X$ with $\mathcal{O}_X(D(f)) = A_f$ for all $f \in A$ and with the restriction maps between these rings that respect the homomorphisms from $A$. It is unique up to a unique isomorphism. In particular $\Gamma(X, \mathcal{O}_X) = A$.
2. Let $x \in X$ be the point of the prime ideal $\mathfrak{p}$. The stalk $\mathcal{O}_{X,x}$ is $A_{\mathfrak{p}}$. So $(X, \mathcal{O}_X)$ is a locally ringed space, and its residue fields and values are those of @def:aff-residue-field.
:::

::: proof
1. The basic open sets form a basis $\mathcal{B}$ that is closed under finite intersections. On $\mathcal{B}$ we have the rings $\mathcal{O}(U)$ of @eq:aff-values with their restriction maps. By @thm:lrs-basis it is enough to show that this is a sheaf of rings on $\mathcal{B}$ in the sense of @def:lrs-basis-sheaf.

*Reduction to finite covers.* Each $D(f)$ is quasi-compact. So each cover of a member of $\mathcal{B}$ by members of $\mathcal{B}$ has a finite subcover, and by @prop:lrs-finite-covers we may test finite covers only. The reason is short. Glue the functions $s_i$ over a finite subcover to a function $s$. For every other index $i$, the functions $s$ and $s_i$ agree on the finite cover of $U_i$ by the sets $U_i \cap U_j$, so they are equal.

*Finite covers.* Let $D(f) = D(f_1) \cup \dots \cup D(f_n)$. A prime that contains all $f_i$ contains $f$. So $f$ is in the radical of $(f_1, \dots, f_n)$ (@cor:prsp-radical-primes), and we have $f^r = \sum_i d_i f_i$ with $r \ge 1$ and $d_i \in A$. In $A_f$ this gives $1 = \sum_i (d_i/f^r) f_i$, so the images of the $f_i$ generate the unit ideal of $A_f$. We apply @thm:aff-exact to the ring $A_f$, its module $A_f$ and these images. The localization of $A_f$ at $f_i$ is $A_{f f_i}$, and this is $\mathcal{O}(D(f f_i)) = \mathcal{O}(D(f_i))$ since $D(f_i) \subseteq D(f)$. In the same way the localization at $f_i f_j$ is $\mathcal{O}(D(f_i) \cap D(f_j))$. So the exact sequence @eq:aff-exact says: a family of functions $s_i \in \mathcal{O}(D(f_i))$ with equal restrictions to the overlaps comes from exactly one function in $\mathcal{O}(D(f))$. This is the condition for a sheaf on $\mathcal{B}$. The case $n = 0$ is the empty cover of $D(f) = \varnothing$, where $f$ is nilpotent and $A_f = 0$ has one element.

2. By @thm:lrs-basis the stalk at $x$ is the colimit of the rings $A_f$ with $f \notin \mathfrak{p}$. Each such $f$ is a unit in $A_{\mathfrak{p}}$, so there are homomorphisms $A_f \to A_{\mathfrak{p}}$, compatible with restrictions, and they give a homomorphism $\mathcal{O}_{X,x} \to A_{\mathfrak{p}}$. It is onto, since $a/s$ with $s \notin \mathfrak{p}$ comes from $A_s$. It is injective: if $a/f^n$ goes to $0$, then $sa = 0$ for some $s \notin \mathfrak{p}$. So $a/f^n$ is $0$ in $A_{sf}$, and $D(sf)$ contains $x$. Thus the germ at $x$ is $0$.

The ring $A_{\mathfrak{p}}$ is local with the maximal ideal $\mathfrak{p}A_{\mathfrak{p}}$ (@prop:lclz-local). Its residue field is $\kappa(x)$, and the class of the germ of $f \in A$ in it is $f(x)$.
:::

The same proof works for a module. With $M(U)$ in place of $\mathcal{O}(U)$ it gives a sheaf of abelian groups on $X$ with the values $M_f$ on the sets $D(f)$ and with the stalks $M_{\mathfrak{p}}$. Chapter 8 studies these sheaves.

::: definition def:aff-affine-scheme (Structure sheaf and affine scheme)
The sheaf $\mathcal{O}_X$ of @thm:aff-structure-sheaf is the **structure sheaf of a spectrum** $X = \operatorname{Spec} A$. From now on $\operatorname{Spec} A$ means the locally ringed space $(\operatorname{Spec} A, \mathcal{O}_{\operatorname{Spec} A})$. An **affine scheme** is a locally ringed space that is isomorphic to $\operatorname{Spec} A$ for some ring $A$. A *morphism of affine schemes* is a morphism of locally ringed spaces.
:::

The zero ring gives the empty space with the zero ring as its only ring of functions. So the empty scheme is an affine scheme, $\operatorname{Spec} 0 = \varnothing$. A field $k$ gives one point with the ring $k$. Isomorphic fields give isomorphic schemes, but $\operatorname{Spec}\mathbb{Q}$ and $\operatorname{Spec}\mathbb{R}$ are different, although each is one point.

::: proposition prop:aff-basic-affine (Basic open sets are affine)
Let $X = \operatorname{Spec} A$ and $f \in A$. The open subspace $(D(f), \mathcal{O}_X|_{D(f)})$ is isomorphic to $\operatorname{Spec} A_f$.
:::

::: proof
Contraction along $A \to A_f$ is a bijection from $\operatorname{Spec} A_f$ to the set of the primes that do not contain $f$ (@thm:lclz-prime-correspondence), which is $D(f)$. It is continuous (@prop:prsp-functorial). The basic open set of $a/f^n$ in $\operatorname{Spec} A_f$ is the basic open set of $a/1$, since $f$ is a unit, and its image is $D(a) \cap D(f) = D(af)$, an open set. So the bijection is a homeomorphism.

The sets $D(g)$ with $D(g) \subseteq D(f)$ form a basis of $D(f)$ that is closed under intersections. The two sheaves have on it the values $\mathcal{O}_X(D(g)) = A_g$ and $(A_f)_g = A_{fg}$. Since $D(fg) = D(g)$, these are canonically isomorphic by @lem:aff-canonical, and the isomorphisms respect restrictions. By @thm:lrs-basis the sheaves are isomorphic.
:::

::: example ex:aff-spec-z-sections (All functions on open sets of $\operatorname{Spec}\mathbb{Z}$)
Every nonempty open set of $\operatorname{Spec}\mathbb{Z}$ leaves out a finite set of primes $p_1, \dots, p_r$, so it is $D(n)$ for $n = p_1 \cdots p_r$. Its functions are the fractions $a/n^m$. For $n = 6$ we find the ring $\mathbb{Z}[1/6]$ of @sec:aff-opening, which contains $7/12$. The stalk at $(p)$ is the ring $\mathbb{Z}_{(p)}$ of the fractions without $p$ in the denominator. The stalk at $(0)$ is $\mathbb{Q}$, since every nonzero denominator is allowed on some open set.
:::

If $A$ is an integral domain, all rings of functions lie in one field, and the abstract sheaf becomes concrete.

::: proposition prop:aff-domain (Functions on the spectrum of a domain)
Let $A$ be an integral domain with field of fractions $K$, let $X = \operatorname{Spec} A$, and let $U \subseteq X$ be open and not empty. The restriction maps to the stalk $K$ at the generic point are injective, and with them
$$ \mathcal{O}_X(U) = \bigcap_{x \in U} \mathcal{O}_{X,x} \subseteq K . $$ {#eq:aff-domain}
:::

::: proof
The point $\eta$ of the prime $(0)$ is in each nonempty open set, and $\mathcal{O}_{X,\eta} = A_{(0)} = K$. If $f \ne 0$, then $A_f \to K$ is injective. Let $s \in \mathcal{O}_X(U)$ have the germ $0$ at $\eta$. Then for each $D(f) \subseteq U$ with $f \ne 0$ the restriction of $s$ to $D(f)$ is $0$, and these sets cover $U$. So $s = 0$. The germ of $s$ at $\eta$ comes from its germ at each $x \in U$, so it lies in $A_{\mathfrak{p}_x} \subseteq K$.

Conversely, let $c \in K$ lie in $A_{\mathfrak{p}_x}$ for all $x \in U$. For each $x \in U$ write $c = a/g$ with $g \notin \mathfrak{p}_x$, and choose $D(f) \subseteq U$ with $x \in D(f)$. On $D(fg)$ the fraction $a/g$ is a function with the image $c$ in $K$. So $U$ is covered by open sets on which $c$ is a function. On the overlaps two of these functions have the same image $c$ in $K$, so they are equal. By the sheaf condition they glue to a function on $U$ with the image $c$.
:::

For $U = X$ we get back the equation $A = \bigcap_{\mathfrak{p}} A_{\mathfrak{p}}$. So a rational function on an affine scheme that is defined at each point is an element of the ring. For affine varieties this is @thm:mrat-affine-regular of G7: a function that is regular at every point is a polynomial function.

::: pitfall pit:aff-section-formula (A function on an open set need not be a fraction)
On $D(f)$ each function is one fraction $a/f^n$. On another open set $U$ a function is a family of fractions on a cover of $U$ by basic open sets. @ex:aff-no-denominator shows that one fraction can fail to be enough, and in @sec:aff-gallery we will see an open set $U$ on which there are fewer functions than you may expect. Also, $\mathcal{O}_X(U)$ is not the localization of $A$ at the elements without a zero on $U$. That rule is right on the basis, and it is wrong for $U = D(x) \cup D(y)$ in @ex:aff-no-denominator.
:::

::: check chk:aff-structure-sheaf
1. For which $n$ is $D(n) = D(12)$ in $\operatorname{Spec}\mathbb{Z}$? Write $5/18$ as a fraction whose denominator is a power of $12$.
2. Find the rings $\mathcal{O}_X(D(2))$ and $\mathcal{O}_X(D(3))$ for $X = \operatorname{Spec}\mathbb{Z}/12$. Check that $\mathbb{Z}/12$ is their product.
3. The fractions $a_1/4$ and $a_2/9$ are equal as rational numbers. Find a formula for the integer that they both represent.
4. In the proof of @thm:aff-exact, which part fails for $f_1 = 2$ in $\mathbb{Z}$ with $n = 1$?
:::
