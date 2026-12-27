---
title: Conjugation and automorphisms
---

Turn a regular hexagon by $60°$, reflect it in the horizontal axis, and turn it back. The result is again a reflection, but in the axis turned by $60°$ (@fig:hom-conjugation). Moving to another place, doing something there and coming back is conjugation. It is the most useful map from a group to itself.

::: figure fig:hom-conjugation {fig=a3-hom-conjugation width=0.55}
A regular hexagon with corners 1 to 6. The reflection $s$ has the axis through corners 1 and 4. The conjugate $rsr^{-1}$ by the turn $r$ is the reflection in the axis through corners 2 and 5, the axis of $s$ turned by $r$.
:::

## Automorphisms

::: definition def:hom-automorphism (Automorphism)
An **automorphism** of a group $G$ is an isomorphism from $G$ to $G$. The automorphisms of $G$ form a group $\operatorname{Aut}(G)$ under composition.
:::

::: lean def:hom-automorphism
:::

The composite of two automorphisms is a bijective homomorphism by @prop:hom-basic, and the inverse map of an automorphism is again a homomorphism. Composition of maps is associative, and the identity map is the identity element. So $\operatorname{Aut}(G)$ is a group.

An automorphism is a relabelling of the elements that keeps the Cayley table. It sends each element to an element of the same order, by part 3 of @prop:hom-basic applied to the automorphism and to its inverse. It is fixed by its values on a set of generators, since it sends a word in the generators to the same word in their images.

::: example ex:hom-automorphisms (Automorphism groups)
1. An automorphism of $\mathbb{Z}$ sends the generator $1$ to a generator, so to $1$ or $-1$. Both $x \mapsto x$ and $x \mapsto -x$ are automorphisms, so $\operatorname{Aut}(\mathbb{Z})$ has two elements.
2. In the [[klein-four-group|Klein four-group]] $V_4 = \{e, a, b, c\}$ (@def:grp-klein-four) the product of two different elements of $\{a, b, c\}$ is the third. So every permutation of $a$, $b$, $c$ that fixes $e$ keeps the table, and $\operatorname{Aut}(V_4)$ is a copy of $S_3$.
3. For $k$ in $\mathbb{Z}/n$, the map $\mu_k(a) = ka$ is a homomorphism from $\mathbb{Z}/n$ to itself. It is an automorphism exactly when $k$ is a unit. For $n = 5$ the four automorphisms are $\mu_1, \mu_2, \mu_3, \mu_4$.
:::

::: proposition prop:hom-aut-cyclic (Automorphisms of a cyclic group)
The map $k \mapsto \mu_k$ is an isomorphism from the group of units $U(n)$ (@def:grp-units-mod-n) to $\operatorname{Aut}(\mathbb{Z}/n)$.
:::

::: lean prop:hom-aut-cyclic
:::

The proof is @exr:hom-aut-cyclic-proof. It uses two facts: an automorphism $\varphi$ is fixed by $k = \varphi(1)$, and $\varphi(1)$ must be a generator, which by @cor:cos-generators means $\gcd(k, n) = 1$. So $\operatorname{Aut}(\mathbb{Z}/n)$ has $\varphi(n)$ elements, where this $\varphi$ is Euler's function.

## Conjugation

::: definition def:hom-conjugation (Conjugation)
Let $g$ be an element of a group $G$. **Conjugation** by $g$ is the map $c_g : G \to G$, $c_g(x) = gxg^{-1}$. Two elements $x$ and $y$ are **conjugate** when $y = gxg^{-1}$ for some $g$ in $G$.
:::

::: lean def:hom-conjugation
:::

Conjugation by $g$ is a homomorphism: $c_g(x)c_g(y) = gxg^{-1}gyg^{-1} = gxyg^{-1} = c_g(xy)$. It is a bijection, with inverse $c_{g^{-1}}$. So $c_g$ is an automorphism. Moreover
$$ c_g(c_h(x)) = g(hxh^{-1})g^{-1} = (gh)x(gh)^{-1} = c_{gh}(x) . $$
So the map $g \mapsto c_g$ is a homomorphism from $G$ to $\operatorname{Aut}(G)$. An automorphism of the form $c_g$ is an **inner automorphism**, and the inner automorphisms form the subgroup $\operatorname{Inn}(G)$, the image of $g \mapsto c_g$.

Conjugation changes the point of view, and the move stays the same. @fig:hom-conjugation shows it for $D_6$. In the symmetric group it relabels the points.

::: example ex:hom-conjugate-permutations (Conjugating a permutation)
Let $\sigma$ and $\tau$ be permutations in $S_n$. If $\tau(i) = j$, then
$$ \sigma\tau\sigma^{-1}(\sigma(i)) = \sigma(\tau(i)) = \sigma(j) . $$
So $\sigma\tau\sigma^{-1}$ is $\tau$ with each number $i$ in its cycles replaced by $\sigma(i)$. For example, with $\sigma = (1\ 2\ 3)$ and $\tau = (1\ 2)(3\ 4)$, we get $\sigma\tau\sigma^{-1} = (2\ 3)(1\ 4)$. A conjugate of a product of two disjoint transpositions is again such a product.
:::

The same holds in $D_n$ with $r$ the turn by $2\pi/n$. By @prop:grp-dihedral-relations, $sr^{-1} = rs$, so
$$ rsr^{-1} = r(sr^{-1}) = r(rs) = r^2 s . $$
For the square, with $r = (1\ 2\ 3\ 4)$ and $s = (2\ 4)$, this is $rsr^{-1} = (1\ 3)$, the relabelling of $s$ by $r$.

## The center

::: definition def:hom-center (Center)
The **center** of a group $G$ is the set $Z(G) = \{ z \in G : zg = gz \text{ for all } g \in G \}$ of the elements that commute with every element.
:::

::: lean def:hom-center
:::

An element $z$ lies in the center exactly when $gzg^{-1} = z$ for all $g$, that is, when $c_z$ is the identity map. So $Z(G)$ is the kernel of $g \mapsto c_g$, and it is a subgroup by @prop:hom-kernel-image. A group is abelian exactly when $Z(G) = G$.

::: example ex:hom-centers (Centers)
1. In $D_4$ the half turn $r^2$ commutes with $r$, and $sr^2 = r^{-2}s = r^2 s$, so $r^2$ commutes with the generators and with every element. The turns $r$ and $r^3$ do not commute with $s$, since $rsr^{-1} = r^2 s \neq s$. A reflection $r^k s$ does not commute with $r$, since $r(r^k s)r^{-1} = r^{k+2} s$. So $Z(D_4) = \{e, r^2\}$.
2. In $S_3$ no element other than $e$ commutes with everything. The transpositions do not commute with $(1\ 2\ 3)$, and $(1\ 2\ 3)$ does not commute with $(1\ 2)$. So $Z(S_3) = \{e\}$.
3. In $Q_8$ the elements $1$ and $-1$ commute with all, and $ij = k \neq -k = ji$. So $Z(Q_8) = \{1, -1\}$.
:::

::: check chk:hom-automorphisms
1. List the elements of $\operatorname{Aut}(\mathbb{Z}/6)$.
2. Compute $(1\ 2\ 3\ 4)(1\ 3)(1\ 2\ 3\ 4)^{-1}$ by the relabelling rule.
3. Why does an automorphism send an element of order 4 to an element of order 4?
4. What is $\operatorname{Inn}(G)$ when $G$ is abelian?
:::
