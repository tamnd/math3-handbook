---
title: Monoid objects
---

This section defines a monoid in a monoidal category. Monoids, rings, algebras, topological monoids and the monads of Chapter 8 are instances.

## The definition

The axioms of a [[monoid]] $M$ (@def:cat-monoid) are equations between maps: the multiplication is a map $\mu \colon M \times M \to M$, the unit is a map $\eta \colon 1 \to M$, and associativity says that two maps $(M \times M) \times M \to M$ agree. These equations make sense in each monoidal category.

::: definition def:mcc-monoid-object (Monoid object)
Let $\mathcal{C}$ be a monoidal category. A **monoid object** $(M, \mu, \eta)$ of $\mathcal{C}$ is an object $M$ with morphisms $\mu \colon M \otimes M \to M$ and $\eta \colon I \to M$ such that
$$ \mu \circ (\mu \otimes 1_M) = \mu \circ (1_M \otimes \mu) \circ \alpha_{M, M, M} , \qquad \mu \circ (\eta \otimes 1_M) = \lambda_M , \qquad \mu \circ (1_M \otimes \eta) = \rho_M . $$
A morphism of monoid objects $f \colon (M, \mu, \eta) \to (N, \mu', \eta')$ is a morphism $f \colon M \to N$ with $f \circ \mu = \mu' \circ (f \otimes f)$ and $f \circ \eta = \eta'$.
:::

::: lean def:mcc-monoid-object
:::

The first equation is the associative law, as @fig:mcc-monoid-object shows, and the other two are the unit laws. In a symmetric monoidal category, a monoid object is commutative when $\mu \circ \sigma_{M, M} = \mu$.

::: figure fig:mcc-monoid-object {fig=f6-mcc-monoid-object width=0.95}
The associativity diagram of a monoid object, and the ring $\mathbb{Z}/6$ as a monoid object in $(\mathsf{Ab}, \otimes, \mathbb{Z})$. Left: for a monoid object $M$ with the multiplication $\mu \colon M \otimes M \to M$, written $M M$ for $M \otimes M$, the two paths from $(M M) M$ to $M$ are equal. The unit $\eta \colon I \to M$ satisfies two more equations, with the unitors. Right: the multiplication table of $\mathbb{Z}/6$. The map $(a, b) \mapsto a b$ is bilinear, so it is a homomorphism $\mu \colon \mathbb{Z}/6 \otimes \mathbb{Z}/6 \to \mathbb{Z}/6$, and the unit is $\eta(1) = 1$. The program checks bilinearity, associativity and the unit laws on all elements. It also checks that $\mathbb{Z}/6 \otimes \mathbb{Z}/6$ has six elements, by the formula $\mathbb{Z}/m \otimes \mathbb{Z}/n \cong \mathbb{Z}/\gcd(m, n)$, and that the generator $1 \otimes 1$ has order $6$.
:::

::: theorem thm:mcc-monoid-objects (Monoid objects in four categories)
1. The monoid objects of $(\mathsf{Set}, \times, 1)$ are the monoids.
2. The monoid objects of $(\mathsf{Ab}, \otimes, \mathbb{Z})$ are the rings.
3. The monoid objects of $(\mathsf{Vect}_K, \otimes, K)$ are the algebras over $K$.
4. The monoid objects of $(\mathsf{Top}, \times, 1)$ are the topological monoids, the monoids with a continuous multiplication.

In each case the morphisms of monoid objects are the homomorphisms, the continuous ones in part 4.
:::

::: proof
1. A map $\mu \colon M \times M \to M$ is a binary operation, and a map $\eta \colon 1 \to M$ is an element $e = \eta(\ast)$. On the element $((a, b), c)$ the associative law of @def:mcc-monoid-object reads $(a b) c = a (b c)$. On $(\ast, a)$ the first unit law reads $e a = a$, and the second gives $a e = a$. So a monoid object is a monoid. The two conditions on $f$ say $f(a b) = f(a) f(b)$ and $f(e) = e'$.
2. By the universal property of the tensor product of abelian groups, a homomorphism $\mu \colon M \otimes M \to M$ is a biadditive map $M \times M \to M$, that is, a multiplication that distributes over addition on both sides. A homomorphism $\eta \colon \mathbb{Z} \to M$ is given by the element $1_M = \eta(1)$. The associative law holds on the generators $(a \otimes b) \otimes c$ exactly when the multiplication is associative. The first unit law on $1 \otimes a$ reads $1_M a = a$, and it holds on all $n \otimes a$ by biadditivity. So the monoid objects are the rings with a unit, and the morphisms are the ring homomorphisms.
3. The same argument with bilinear maps over $K$ gives an associative multiplication on $M$ that is bilinear, with a unit $1_M = \eta(1)$. This is an algebra over $K$.
4. The argument of part 1 applies. A map from the point is continuous, so the only new condition is that $\mu$ is continuous.
:::

::: lean thm:mcc-monoid-objects
:::

Commutative monoid objects are commutative monoids, commutative rings and commutative algebras. Since $\mathbb{Z}/6 \otimes \mathbb{Z}/6$ is cyclic with the generator $1 \otimes 1$, a ring structure on the group $\mathbb{Z}/6$ is given by $k = \mu(1 \otimes 1)$, which must be a unit. @fig:mcc-monoid-object shows the case $k = 1$.

A lax monoidal functor $(F, \varphi, \varphi_0)$ sends a monoid object $(M, \mu, \eta)$ to the monoid object $(F(M), F(\mu) \circ \varphi_{M, M}, F(\eta) \circ \varphi_0)$, as a check of the axioms shows. Three instances follow.

1. The free vector space functor of @prop:mcc-free-strong sends a monoid $M$ to the algebra $K^{(M)}$ with $e_m e_n = e_{m n}$. For a group $G$ this is the group algebra of $G$.
2. The forgetful functor $\mathsf{Vect}_K \to \mathsf{Set}$ sends an algebra over $K$ to its multiplicative monoid.
3. The strong monoidal functor $M \mapsto M \times -$ of @sec:mcc-coherence sends a monoid $M$ to a monoid object in the endofunctors of $\mathsf{Set}$, a monad.

## Monads as monoid objects

The endofunctors $[\mathcal{C}, \mathcal{C}]$ with $F \otimes G = F \circ G$ form a strict monoidal category (@sec:mcc-monoidal). A monoid object there is a functor $T \colon \mathcal{C} \to \mathcal{C}$ with natural transformations $\mu \colon T \circ T \Rightarrow T$ and $\eta \colon 1_{\mathcal{C}} \Rightarrow T$.

::: theorem thm:mcc-endofunctor-monads (Monads are monoid objects)
Let $\mathcal{C}$ be a category. A triple $(T, \eta, \mu)$ is a monad on $\mathcal{C}$ (@def:mnd-monad) exactly when $(T, \mu, \eta)$ is a monoid object of $([\mathcal{C}, \mathcal{C}], \circ, 1_{\mathcal{C}})$.
:::

::: proof
The monoidal category is strict, so $\alpha$, $\lambda$ and $\rho$ are identities. The product of morphisms is the horizontal composite, with $(\theta \ast \psi)_X = F'(\psi_X) \circ \theta_{G(X)}$ for $\theta \colon F \Rightarrow F'$ and $\psi \colon G \Rightarrow G'$ (@def:fnt-horizontal). So
$$ (\mu \otimes 1_T)_X = T(1_{T(X)}) \circ \mu_{T(X)} = \mu_{T(X)} , \qquad (1_T \otimes \mu)_X = T(\mu_X) . $$
In the same way $(\eta \otimes 1_T)_X = \eta_{T(X)}$ and $(1_T \otimes \eta)_X = T(\eta_X)$. At the object $X$ the three equations of @def:mcc-monoid-object become
$$ \mu_X \circ \mu_{T(X)} = \mu_X \circ T(\mu_X) , \qquad \mu_X \circ \eta_{T(X)} = 1_{T(X)} , \qquad \mu_X \circ T(\eta_X) = 1_{T(X)} , $$
and these are the laws of @def:mnd-monad. Two natural transformations are equal when their components are equal, so the two sets of conditions agree.
:::

::: lean thm:mcc-endofunctor-monads
:::

This is the meaning of the phrase "a monad is a monoid in the category of endofunctors". @fig:mcc-endofunctors traces the associative law for the monad $T = M \times -$ of a monoid $M$, which the third instance above gives. Its multiplication is $\mu_X(m, (n, x)) = (m n, x)$ and its unit is $\eta_X(x) = (e, x)$.

::: figure fig:mcc-endofunctors {fig=f6-mcc-endofunctors width=0.95}
A monad is a monoid object in the endofunctors with composition, shown for the monad $T = M \times -$ of a monoid $M$. Left: the associativity of $\mu \colon T T \to T$ as a monoid object, where $T T$ is the composite $T \circ T$. The morphism $\mu \otimes 1_T$ is the horizontal composite $\mu T$, and $1_T \otimes \mu$ is $T \mu$. Right: the monad $T = M \times -$ on $\mathsf{Set}$ for $M = \mathbb{Z}/3$ under addition, on the set $X = \{a, b\}$. The element $(1, (2, (0, a)))$ of $T T T(X)$ goes to $(0, a)$ on both paths. The program checks both paths on all $54$ elements of $T T T(X)$, and the unit laws with $\eta(x) = (0, x)$. It also runs through all $3^9$ binary operations on $\{0, 1, 2\}$. The monad laws hold for exactly $11$ of them, the associative operations with $0$ as their unit.
:::

The last check of the figure shows the converse in a small case. The list monad of Chapter 8 is also a monoid object, whose multiplication flattens a list of lists.

::: check chk:mcc-monoid-objects
1. Find all the monoid objects of $(\mathsf{Set}, \times, 1)$ whose object is a set with two elements, up to isomorphism.
2. Write the algebra $K^{(M)}$ for the monoid $M = \{1, x\}$ with $x^2 = 1$, and find its multiplication on the basis.
3. For the monad $T = M \times -$ with $M = \mathbb{Z}/3$, compute $\mu_X \circ T(\mu_X)$ on the element $(2, (2, (1, b)))$.
:::
