---
title: Modules
---

In this chapter $R$ is a commutative ring with $1$. Most of the definitions work for a ring that is not commutative, with a little care about the side on which $R$ acts. The notes at the end of the chapter say where the care is needed.

## The definition

::: definition def:modh-module (Module)
Let $R$ be a commutative ring. A **module** over $R$, or an $R$-module, is an abelian group $(M, +)$ with a product $R \times M \to M$, written $(r, m) \mapsto rm$, such that for all $r, s \in R$ and $m, n \in M$:

1. $r(m + n) = rm + rn$;
2. $(r + s)m = rm + sm$;
3. $(rs)m = r(sm)$;
4. $1m = m$.
:::

::: lean def:modh-module
:::

These are the axioms of a vector space, with the field replaced by a ring. The elements of $R$ are the *scalars*. The rules of signs follow from the axioms, as they do for vector spaces.

::: proposition prop:modh-signs (Rules of signs)
In an $R$-module $M$, for all $r \in R$ and $m \in M$: $0m = 0$, $r0 = 0$, $(-r)m = -(rm)$ and $(-1)m = -m$.
:::

::: proof
By axiom 2, $0m = (0 + 0)m = 0m + 0m$, and adding $-(0m)$ to both sides gives $0m = 0$. In the same way axiom 1 gives $r0 = r0 + r0$, so $r0 = 0$. Then $rm + (-r)m = (r + (-r))m = 0m = 0$, so $(-r)m = -(rm)$. Take $r = 1$ and use axiom 4 to get $(-1)m = -m$.
:::

::: lean prop:modh-signs
:::

## Examples

::: example ex:modh-examples (Modules everywhere)
1. A vector space over a field $F$ is an $F$-module, and an $F$-module is a vector space. The definitions are the same.
2. The ring $R$ is an $R$-module, with the product of $R$ as the product by scalars. So is $R^n$, the set of columns $(r_1, \dots, r_n)$, with the sum and the product by scalars entry by entry.
3. An ideal $I$ of $R$ is an $R$-module: it is closed under sums, and $ra \in I$ for $r \in R$ and $a \in I$. The quotient ring $R/I$ is an $R$-module, with $r(a + I) = ra + I$.
4. If $\varphi: R \to S$ is a ring homomorphism, then every $S$-module $M$ is an $R$-module, with $rm = \varphi(r) m$. So an $S$-module is also a module over every subring of $S$, and a module over $R/I$ is also a module over $R$.
5. The set of functions from a set $X$ to $R$ is an $R$-module, with $(f + g)(x) = f(x) + g(x)$ and $(rf)(x) = r f(x)$.
:::

The second family of examples is the abelian groups. Let $A$ be an abelian group, written with $+$. For an integer $n$ and $a \in A$ put $na = a + \dots + a$ ($n$ terms) when $n > 0$, $0a = 0$, and $na = -((-n)a)$ when $n < 0$. These are the powers $a^n$ of A3, written in additive notation.

::: proposition prop:modh-abelian-z (Abelian groups are the modules over the integers)
Every abelian group $A$ is a $\mathbb{Z}$-module, with $na$ as above, and this is the only product $\mathbb{Z} \times A \to A$ that makes $A$ a $\mathbb{Z}$-module.
:::

::: proof
The four axioms are the laws of multiples: $n(a + b) = na + nb$ since $A$ is abelian, $(n + k)a = na + ka$, $(nk)a = n(ka)$ and $1a = a$. For uniqueness, suppose that $(n, a) \mapsto n * a$ is another such product. Axioms 4 and 2 give $1 * a = a$ and $(n + 1) * a = n * a + a$, so by induction $n * a = na$ for $n \geq 0$. By @prop:modh-signs, $(-n) * a = -(n * a) = -(na)$, so $n * a = na$ for all $n$.
:::

::: lean prop:modh-abelian-z
:::

So a $\mathbb{Z}$-module is nothing more than an abelian group. Everything this chapter proves about modules holds for abelian groups, and A3, Chapter 8 is the case $R = \mathbb{Z}$ of Chapter 9.

The third family comes from A2, Chapter 7. Let $T$ be a linear operator on a vector space $V$ over a field $F$. For a polynomial $f \in F[x]$ put $f \cdot v = f(T) v$. This makes $V$ an $F[x]$-module, written $V_T$ (@def:rcf-module-of-operator). The axioms hold since $(fg)(T) = f(T) g(T)$ and $(f + g)(T) = f(T) + g(T)$. The constants act as scalars, and $x$ acts as $T$.

::: example ex:modh-rotation (The rotation as a module)
Let $T$ be the rotation of $\mathbb{R}^2$ through a right angle, $T(a, b) = (-b, a)$. In $V_T$ the variable $x$ acts by $x \cdot v = Tv$, so $x^2 \cdot v = T^2 v = -v$ and $(x^2 + 1) \cdot v = 0$ for every $v$. For instance $(x + 2) \cdot (1, 0) = T(1, 0) + 2(1, 0) = (2, 1)$. @fig:modh-operator draws the action of $x$ on a few vectors.
:::

::: figure fig:modh-operator {fig=a4-modh-operator width=0.6}
The plane as the module $V_T$ over $\mathbb{R}[x]$, for the rotation $T$ through a right angle. Each arrow runs from a vector $v$ to $x \cdot v = Tv$. Four steps bring each vector back, and $x^2 + 1$ sends every vector to $0$.
:::

The module $V_T$ has more structure than the vector space $V$. A subspace of $V$ is a submodule of $V_T$ only when $T$ maps it into itself, as the next section shows. The rotation leaves no line through $0$ fixed, so $V_T$ has only the submodules $0$ and $V$.

## Homomorphisms

::: definition def:modh-homomorphism (Module homomorphism)
Let $M$ and $N$ be $R$-modules. A **module homomorphism** $\varphi: M \to N$, or an $R$-linear map, is a map with
$$ \varphi(m + m') = \varphi(m) + \varphi(m') \quad\text{and}\quad \varphi(rm) = r \varphi(m) $$
for all $m, m' \in M$ and $r \in R$. A homomorphism that is a bijection is an *isomorphism*, and $M \cong N$ means that there is one.
:::

::: lean def:modh-homomorphism
:::

The inverse of an isomorphism is a homomorphism, by the same short proof as for linear maps. A composite of homomorphisms is a homomorphism.

::: example ex:modh-homomorphisms (Homomorphisms in the three families)
1. Over a field $F$, the homomorphisms are the linear maps of A1.
2. Over $\mathbb{Z}$, a homomorphism is a homomorphism of abelian groups. Each group homomorphism $\varphi$ has $\varphi(na) = n\varphi(a)$, since $\varphi$ preserves sums and negatives. So the second condition holds by itself.
3. Over $F[x]$, a homomorphism $L: V_T \to W_S$ is a linear map with $L(x \cdot v) = x \cdot L(v)$, that is $LT = SL$. Then $L f(T) = f(S) L$ for every polynomial $f$. So $V_T \cong W_S$ exactly when $S = LTL^{-1}$ for an invertible linear map $L$. For square matrices, this says that $V_A \cong V_B$ exactly when $A$ and $B$ are similar.
4. For $r \in R$, the map $m \mapsto rm$ is a homomorphism $M \to M$. Here we need $R$ commutative: $r(sm) = (rs)m = (sr)m = s(rm)$.
:::

Example 3 is the reason for A2, Chapter 7. To classify operators up to similarity is to classify the $F[x]$-modules $V_T$ up to isomorphism. Chapter 10 does this with the theory of Chapter 9.

::: check chk:modh-modules
1. Is $\mathbb{Z}$ a module over $\mathbb{Q}$, with the product of $\mathbb{Q}$? Is $\mathbb{Q}$ a module over $\mathbb{Z}$?
2. In $\mathbb{Z}/6$ as a $\mathbb{Z}$-module, compute $4 \cdot 5$ and $(-2) \cdot 3$.
3. Let $T(a, b) = (b, 0)$ on $\mathbb{R}^2$. In $V_T$, compute $(x^2 + 3x + 1) \cdot (1, 2)$.
4. Is the map $\mathbb{Z} \to \mathbb{Z}$, $n \mapsto n + 1$, a homomorphism? Is $n \mapsto 3n$?
:::
