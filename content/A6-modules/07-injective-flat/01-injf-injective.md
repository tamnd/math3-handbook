---
title: Injective modules
---

## Extending maps

Chapter 6 applied $\operatorname{Hom}_{\mathbb{Z}}(-, N)$ to the exact sequence $0 \to \mathbb{Z} \xrightarrow{2} \mathbb{Z} \to \mathbb{Z}/2 \to 0$ of @ex:exsq-two. For $N = \mathbb{Z}$, the last map $2^*: \operatorname{Hom}(\mathbb{Z}, \mathbb{Z}) \to \operatorname{Hom}(\mathbb{Z}, \mathbb{Z})$ is multiplication by $2$ on $\mathbb{Z}$, and it is not onto. For $N = \mathbb{Q}$, the map $2^*$ is multiplication by $2$ on $\mathbb{Q}$, and it is onto. So $\operatorname{Hom}(-, \mathbb{Q})$ keeps the exactness that $\operatorname{Hom}(-, \mathbb{Z})$ loses.

Look at what "onto" means here. A map $f$ out of the first $\mathbb{Z}$ is a map on the subgroup $2\mathbb{Z}$ of the second $\mathbb{Z}$. The map $2^*$ is onto when each such $f$ is the restriction of a map $g$ on all of $\mathbb{Z}$. Into $\mathbb{Q}$, the map $f$ with $f(2) = q$ comes from $g$ with $g(1) = q/2$. Into $\mathbb{Z}$, the map $f$ with $f(2) = 1$ comes from no $g$, as in @fig:injf-opening.

::: definition def:injf-injective (Injective module)
Let $R$ be a ring. A left $R$-module $E$ is an **injective module** if each $R$-linear map $f: A \to E$ extends along each injective $R$-linear map $i: A \to B$ of left $R$-modules. That is, there is an $R$-linear map $g: B \to E$ with $gi = f$.
:::

::: lean def:injf-injective
:::

The map $g$ is an extension of $f$ from $A$ to the larger module $B$. It need not be unique. This is the definition of a projective module (@def:proj-projective) with the arrows reversed: a projective module lifts maps along surjective maps, and an injective module extends maps along injective maps. @fig:injf-dual-triangles in @sec:injf-table shows the two side by side.

::: proposition prop:injf-injective-forms (Three forms of injectivity) {lean="none: this library has only one of the implications"}
For a left $R$-module $E$ the following are equivalent.

1. $E$ is injective.
2. For each short exact sequence $0 \to A \xrightarrow{i} B \xrightarrow{p} C \to 0$, the sequence $0 \to \operatorname{Hom}_R(C, E) \xrightarrow{p^*} \operatorname{Hom}_R(B, E) \xrightarrow{i^*} \operatorname{Hom}_R(A, E) \to 0$ is exact.
3. Each injective $R$-linear map $j: E \to B$ splits: there is $r: B \to E$ with $rj = 1_E$. Then $B = j(E) \oplus \ker r$.
:::

::: proof
1 and 2. By part 2 of @thm:hadj-left-exact, the sequence in 2 is exact except perhaps at $\operatorname{Hom}_R(A, E)$. Exactness there says that $i^*$ is onto, that is, each $f: A \to E$ is $gi$ for some $g$. Each injective map $i: A \to B$ is the first map of the short exact sequence $0 \to A \to B \to B/i(A) \to 0$. So 2 says the same as the definition.

1 implies 3. Apply the definition to $j$ and $f = 1_E$. It gives $r: B \to E$ with $rj = 1_E$. The map $jr: B \to j(E)$ is the identity on $j(E)$, so $B = j(E) \oplus \ker jr$ by @prop:modh-summand, and $\ker jr = \ker r$ since $j$ is injective.

3 implies 1. Let $i: A \to B$ be injective and $f: A \to E$. Let $P$ be the quotient of $E \oplus B$ by the submodule $K = \{(f(a), -i(a)) : a \in A\}$, and write $[e, b]$ for the class of $(e, b)$. Put $j(e) = [e, 0]$ and $k(b) = [0, b]$. Then $ki(a) = [0, i(a)] = [f(a), 0] = jf(a)$, so $ki = jf$. The map $j$ is injective: if $(e, 0) \in K$, then $(e, 0) = (f(a), -i(a))$ for some $a$, so $i(a) = 0$, $a = 0$ and $e = 0$. By 3 there is $r: P \to E$ with $rj = 1_E$. Put $g = rk$. Then $gi = rki = rjf = f$.
:::

The module $P$ in the last step is the pushout of $i$ and $f$. It glues $B$ to $E$ along $A$.

::: example ex:injf-first (First examples)
1. $\mathbb{Z}$ is not an injective $\mathbb{Z}$-module, by @fig:injf-opening. Form 3 shows it too. Let $h: \mathbb{Q} \to \mathbb{Z}$ be additive. For each $n \geq 1$, $h(1) = n\,h(1/n)$ is divisible by $n$, so $h(1) = 0$. Then $b\,h(a/b) = a\,h(1) = 0$, so $h = 0$. Thus $\operatorname{Hom}(\mathbb{Q}, \mathbb{Z}) = 0$, and the inclusion $\mathbb{Z} \subset \mathbb{Q}$ does not split.
2. $\mathbb{Z}/2$ is not an injective $\mathbb{Z}$-module. The map $\mathbb{Z}/2 \to \mathbb{Z}/4$, $1 \mapsto 2$, is injective and does not split, since $\mathbb{Z}/4$ has an element of order $4$ and $\mathbb{Z}/2 \oplus \mathbb{Z}/2$ does not.
3. Over a field $k$, each vector space $E$ is injective. If $j: E \to B$ is injective, choose a basis of $j(E)$, extend it to a basis of $B$ (@thm:fld-basis-exists gives this extension), and let $r$ send the new basis vectors to $0$ and $j(e)$ to $e$.
4. $\mathbb{Q}$ and $\mathbb{Q}/\mathbb{Z}$ are injective $\mathbb{Z}$-modules. @sec:injf-baer proves this.
:::

A direct product of injective modules is injective, and so is a direct summand of an injective module (@exr:injf-products).

::: check chk:injf-injective
1. Show with form 3 that $\mathbb{Z}/3$ is not an injective $\mathbb{Z}$-module.
2. Let $f: 3\mathbb{Z} \to \mathbb{Q}$ be the map with $f(3) = 1$. Find all extensions of $f$ to $\mathbb{Z}$.
3. Let $E$ be injective and let $E \subseteq B$. Show that each homomorphism $E \to M$ extends to a homomorphism $B \to M$.
:::
