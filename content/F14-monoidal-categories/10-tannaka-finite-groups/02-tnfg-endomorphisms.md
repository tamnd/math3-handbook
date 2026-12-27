---
title: The endomorphisms of the forgetful functor
---

For $\mathbb{Z}/2$ the natural families were pairs $(a, b)$. How do we find all natural families for a group and a field where we do not know the irreducible representations?

Let $G$ be a finite group and $K$ a field of any characteristic. As in @sec:mnct-examples, $\operatorname{Rep}_K(G)$ is the category of the representations of $G$ on $K$-spaces of finite dimension. Let $\omega \colon \operatorname{Rep}_K(G) \to \mathsf{Vect}_K$ be the forgetful functor. We often write $V$ for its space $\omega(V)$. A family with @eq:tnfg-natural is a natural transformation $\theta \colon \omega \Rightarrow \omega$. These form an algebra $\operatorname{End}(\omega)$ over $K$, with the composition as product.

## One value decides all others

The regular representation $K[G]$ contains the element 1, and from there we reach each vector $v \in V$: the map
$$ r_v \colon K[G] \to V , \qquad r_v(a) = av $$ {#eq:tnfg-orbit-map}
is a map of representations, since $r_v(ga) = g \, r_v(a)$.

::: theorem thm:tnfg-end (The natural endomorphisms of the forgetful functor)
Let $G$ be a finite group and $K$ a field. The map $K[G] \to \operatorname{End}(\omega)$ that sends $a$ to the family $\theta_V(v) = av$ is an isomorphism of algebras. Its inverse sends $\theta$ to $\theta_{K[G]}(1)$.
:::

::: proof
The family of $a$ is natural, since maps of representations are maps of $K[G]$-modules (@thm:rgal-modules). The product $ab$ acts as the composite, so we have a homomorphism of algebras. It is injective, since the family of $a$ sends $1 \in K[G]$ to $a$.

Now let $\theta \in \operatorname{End}(\omega)$, and let $a = \theta_{K[G]}(1)$. Take a representation $V$ and a vector $v \in V$. By @eq:tnfg-natural for $r_v$ (@fig:tnfg-evaluate),
$$ \theta_V(v) = \theta_V(r_v(1)) = r_v(\theta_{K[G]}(1)) = r_v(a) = av . $$ {#eq:tnfg-evaluate}
So $\theta$ is the family of $a$.
:::

::: figure fig:tnfg-evaluate {fig=f14-tnfg-evaluate width=0.95}
One value decides the family. Left: the square of naturality for the map $r_v$. Right: the element $1$ goes through the square on both ways, and the lower right corner says $\theta_V(v) = av$.
:::

This is a form of the [[yoneda-lemma|Yoneda lemma]]: the maps $v \mapsto r_v$ are an isomorphism $\omega(V) \cong \operatorname{Hom}(K[G], V)$, so the regular representation represents $\omega$. The proof needs that $G$ is finite: for an infinite group $K[G]$ is not an object of $\operatorname{Rep}_K(G)$.

For an algebra $A$ of finite dimension let $\mathsf{mod}_A$ be the category of the left $A$-modules of finite dimension.

::: corollary cor:tnfg-end-algebra (The same for an algebra)
Let $A$ be a finite-dimensional algebra over $K$ and $\omega \colon \mathsf{mod}_A \to \mathsf{Vect}_K$ the forgetful functor. Then $A \to \operatorname{End}(\omega)$, $a \mapsto (v \mapsto av)$, is an isomorphism of algebras.
:::

::: proof
Replace $K[G]$ by the left module $A$ in the proof of @thm:tnfg-end.
:::

So the modules over $A$ with $\omega$ give back $A$. The category without $\omega$ does not: $W \mapsto W \otimes K^2$ is an equivalence $\mathsf{mod}_K \to \mathsf{mod}_{M_2(K)}$.

## Two variables and the coproduct

What does @eq:tnfg-tensor say about $a$? For this we need natural families on tensor products.

::: lemma lem:tnfg-two-variables (Natural families in several variables)
Let $A$ be a finite-dimensional algebra over $K$ and $n \geq 1$. Let $\Theta$ be a family of linear maps from $V_1 \otimes \dots \otimes V_n$ to itself, for modules $V_1, \dots, V_n$ in $\mathsf{mod}_A$, natural in each $V_i$. Then there is exactly one element of $A^{\otimes n}$ that acts on all $V_1 \otimes \dots \otimes V_n$ as $\Theta$. Here $a_1 \otimes \dots \otimes a_n$ acts by $v_1 \otimes \dots \otimes v_n \mapsto a_1 v_1 \otimes \dots \otimes a_n v_n$.
:::

::: proof
Let $T \in A^{\otimes n}$ be the value of $\Theta_{A, \dots, A}$ at $1 \otimes \dots \otimes 1$. If an element acts as $\Theta$, then it is equal to $T$, so there is at most one. Now let $v_i \in V_i$. The maps $r_{v_i} \colon A \to V_i$ are maps of modules. By naturality in each variable $\Theta(v_1 \otimes \dots \otimes v_n) = (r_{v_1} \otimes \dots \otimes r_{v_n})(T)$, and this is the action of $T$ on $v_1 \otimes \dots \otimes v_n$.
:::

Let $\theta \in \operatorname{End}(\omega)$ be the family of $a \in K[G]$. The maps $\theta_{V \otimes W}$ are natural in $V$ and in $W$, so by the lemma they are the action of one element of $K[G] \otimes K[G]$. We know this element. For $a = \sum_g a_g g$ we have $a (v \otimes w) = \sum_g a_g \, (gv \otimes gw)$, and this is the action of the coproduct $\Delta(a) = \sum_g a_g \, g \otimes g$. On the trivial representation $a$ acts by $\sum_g a_g = \varepsilon(a)$.

::: check chk:tnfg-endomorphisms
1. The maps $\theta_V = \rho_V(g_1) + \rho_V(g_2)$ for two elements $g_1 \ne g_2$ of $G$ form a natural family. Which element of $K[G] \otimes K[G]$ gives $\theta_V \otimes \theta_W$, and which one gives $\theta_{V \otimes W}$?
2. What is the dimension of $\operatorname{End}(\omega)$ for $S_3$? Compare with the matrices on the irreducible representations $K$, $L$, $V$ over $\mathbb{C}$.
:::
