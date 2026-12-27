---
title: Symmetric categories
---

In a symmetric monoidal category the word "commutative" makes sense: a product does not change if its two factors are exchanged. But the exchange can contain a sign. What do commutative algebras look like then?

## Super vector spaces

::: definition def:brcr-super (Super vector space)
Let $K$ be a field. A **super vector space** is a $\mathbb{Z}/2$-graded vector space $V = V_0 \oplus V_1$, seen as an object of $\mathsf{Vect}_K(\mathbb{Z}/2)$ with the symmetry of the sign rule, $\sigma(v \otimes w) = (-1)^{\lvert v \rvert \lvert w \rvert} \, w \otimes v$. We write $\mathsf{sVect}_K$ for this symmetric monoidal category.
:::

## Commutative monoids

::: definition def:brcr-commutative-monoid (Commutative monoid object)
Let $\mathcal{C}$ be a symmetric monoidal category. A **commutative monoid object** is a [[monoid-object|monoid object]] $(M, \mu, \eta)$ of $\mathcal{C}$ with $\mu \circ \sigma_{M, M} = \mu$. A morphism of commutative monoids is a morphism of monoids.
:::

In $\mathsf{Vect}_K$ this is a commutative algebra. In $\mathsf{sVect}_K$ it is a $\mathbb{Z}/2$-graded algebra $A$ with
$$ v w = (-1)^{\lvert v \rvert \lvert w \rvert} \, w v . $$ {#eq:brcr-super-commutative}
So even elements commute with all elements, and two odd elements change the sign when they are exchanged.

For ordinary commutative algebras $A \otimes B$ is the coproduct. The proof with pictures works in each symmetric category.

::: proposition prop:brcr-commutative-coproduct (The tensor product is a coproduct)
Let $M$ and $N$ be commutative monoids in a symmetric monoidal category $\mathcal{C}$. Then $M \otimes N$ with
$$ \mu = (\mu_M \otimes \mu_N) \circ (1_M \otimes \sigma_{N, M} \otimes 1_N) , \qquad \eta = \eta_M \otimes \eta_N $$ {#eq:brcr-tensor-monoid}
is a commutative monoid. With the morphisms $i = 1_M \otimes \eta_N \colon M \to M \otimes N$ and $j = \eta_M \otimes 1_N \colon N \to M \otimes N$ it is the coproduct of $M$ and $N$ in the category of commutative monoids.
:::

::: proof
*A commutative monoid.* We use the naturality of $\sigma$ to collect all products at the end. Then $\mu \circ (\mu \otimes 1)$ and $\mu \circ (1 \otimes \mu)$ both become a permutation $M \, N \, M \, N \, M \, N \to M \, M \, M \, N \, N \, N$, followed by the product of three factors of $M$ and of three factors of $N$. In both cases the permutation keeps the order of the factors of $M$ and that of the factors of $N$. So the two are equal by @cor:brcr-symmetric-coherence. For the unit, $\sigma_{N, M} \circ (\eta_N \otimes 1_M) = 1_M \otimes \eta_N$ by naturality and @prop:brcr-unit. So $\mu \circ (\eta \otimes 1) = \mu_M (\eta_M \otimes 1) \otimes \mu_N (\eta_N \otimes 1) = 1$, and the other side is similar. For commutativity, both $\mu$ and $\mu \circ \sigma_{M \otimes N, M \otimes N}$ are $\mu_M \otimes \mu_N$ after a permutation $M \, N \, M \, N \to M \, M \, N \, N$. They differ by the exchange of the two factors $M$ and of the two factors $N$, which $\mu_M$ and $\mu_N$ do not see. With only a braiding, a double crossing of the first $M$ with the second $N$ would remain.

*The maps $i$ and $j$.* The units $\eta_N$ in $\mu \circ (i \otimes i)$ multiply to $\eta_N$, so $\mu \circ (i \otimes i) = \mu_M \otimes \eta_N = i \circ \mu_M$. The same holds for $j$. We also need
$$ \mu \circ (i \otimes j) = (\mu_M \otimes \mu_N) \circ (1_M \otimes \eta_M \otimes \eta_N \otimes 1_N) = 1_{M \otimes N} . $$ {#eq:brcr-ij}

*The coproduct.* Let $f \colon M \to P$ and $g \colon N \to P$ be morphisms of commutative monoids. If $h \colon M \otimes N \to P$ is a morphism of monoids with $h \circ i = f$ and $h \circ j = g$, then $h = h \circ \mu \circ (i \otimes j) = \mu_P \circ (h i \otimes h j) = \mu_P \circ (f \otimes g)$ by @eq:brcr-ij. So there is at most one. Conversely let $h = \mu_P \circ (f \otimes g)$. Then $h \circ i = \mu_P \circ (f \otimes \eta_P) = f$ and $h \circ j = g$, and $h \circ \eta = \eta_P$. Let $\mu_4 \colon P^{\otimes 4} \to P$ be the product of four factors. Since $f$ and $g$ are morphisms, $h \circ \mu = \mu_4 \circ (f \otimes f \otimes g \otimes g) \circ (1 \otimes \sigma_{N, M} \otimes 1)$, and this is $\mu_4 \circ (1 \otimes \sigma_{P, P} \otimes 1) \circ (f \otimes g \otimes f \otimes g)$ by naturality. The product of $P$ is commutative, so $\sigma_{P, P}$ disappears, and we get $\mu_4 \circ (f \otimes g \otimes f \otimes g) = \mu_P \circ (h \otimes h)$.
:::

## The exterior algebra

The symmetric algebra $S(V)$ is the free commutative algebra on a vector space $V$. What is the free one if the elements of $V$ are odd?

::: proposition prop:brcr-exterior (Free on odd elements)
Let $V$ be a vector space over $K$, let the characteristic of $K$ be different from 2, and give $\Lambda^k(V)$ the degree $k$ modulo 2. The [[exterior-algebra|exterior algebra]] $\Lambda(V)$ is a commutative monoid in $\mathsf{sVect}_K$. For each commutative monoid $A$ in $\mathsf{sVect}_K$ and each linear map $f \colon V \to A_1$ there is exactly one morphism of monoids $F \colon \Lambda(V) \to A$ with $F(v) = f(v)$ for $v \in V$.
:::

::: proof
To exchange a product of $k$ vectors with a product of $l$ vectors we move each of the $l$ vectors past $k$ others. By @eq:talg-anticommute this gives the sign $(-1)^{kl}$, so @eq:brcr-super-commutative holds in $\Lambda(V)$.

Let $f \colon V \to A_1$ be linear. By @thm:talg-universal there is exactly one homomorphism of algebras $T(V) \to A$ that extends $f$. For $v \in V$ the element $f(v)$ is odd, so $f(v) f(v) = - f(v) f(v)$ and $2 f(v)^2 = 0$. Since $2 \neq 0$ in $K$, we get $f(v)^2 = 0$. So the homomorphism sends each $v \otimes v$ to 0, and it factors through $\Lambda(V) = T(V) / J$ (@def:talg-exterior-algebra). It keeps degrees, because $f(V) \subseteq A_1$ and $V$ generates $\Lambda(V)$.
:::

In characteristic 2 the sign is 1 and $\mathsf{sVect}_K$ has the swap. Then $f(v)^2$ need not be 0, and the same property holds for the symmetric algebra $S(V)$, with the degree modulo 2 (@def:talg-symmetric-algebra).

::: example ex:brcr-plane (The exterior algebra of a plane)
Let $V$ have the basis $e, f$, and let $2 \neq 0$ in $K$. Then $\Lambda(V)$ has the basis $1, e, f, ef$, with $e^2 = f^2 = 0$ and $fe = -ef$. The even part has the basis $1, ef$ and the odd part has the basis $e, f$.

For a line $\Lambda(Ke)$ has the basis $1, e$. Free objects take direct sums to coproducts, so $\Lambda(Ke \oplus Kf) \cong \Lambda(Ke) \otimes \Lambda(Kf)$ by @prop:brcr-commutative-coproduct. By @eq:brcr-tensor-monoid the product there satisfies $(e \otimes 1)(1 \otimes f) = e \otimes f$ and $(1 \otimes f)(e \otimes 1) = - \, e \otimes f$. The sign comes from the symmetry. In the same way $\Lambda(K^n)$ is a product of $n$ algebras of dimension 2, and its dimension is $2^n$.
:::

::: check chk:brcr-symmetric
1. Let $A$ be a commutative monoid in $\mathsf{sVect}_K$ with $2 \neq 0$ in $K$. Show that $x y x = 0$ for odd $x$ and $y$.
2. What is the initial object in the category of commutative monoids of $\mathcal{C}$?
3. Where does the proof of @prop:brcr-commutative-coproduct use that $M$ is commutative?
:::
