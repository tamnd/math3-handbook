---
title: Filterquotients and well-pointed models
---

The Cohen topos and the collapse topos are not well-pointed: their sets of truth values $\operatorname{Sub}(1)$ have many elements. A model of set theory in the sense of Chapter 5 should be a model of ETCS (@def:etop-etcs), with $\operatorname{Sub}(1) = \{0, 1\}$. We now cut a topos down along an ultrafilter of truth values. A truth value in the ultrafilter becomes true, and one outside it becomes false.

## The construction

Let $\mathcal{E}$ be a topos. For $U \in \operatorname{Sub}(1)$ and an object $X$, the projection $U \times X \to X$ is a mono, and we write $U_X$ for this subobject of $X$. Each map into $U$ is unique, so maps $f \colon U \times X \to Y$ can be restricted to $W \times X$ for $W \le U$ in exactly one way. A filter of the Heyting algebra $\operatorname{Sub}(1)$ is defined as in @def:bool-filter.

::: definition def:cotp-filterquotient (Filterquotient) {lean="none: this chapter has no Lean ties"}
Let $\mathcal{F}$ be a filter of $\operatorname{Sub}(1)$ in a topos $\mathcal{E}$. For objects $X$ and $Y$, let $\operatorname{Hom}_{\mathcal{F}}(X, Y)$ be the set of the classes $[U, f]$ of pairs with $U \in \mathcal{F}$ and $f \colon U \times X \to Y$. Here $[U, f] = [V, g]$ if $f$ and $g$ agree on $W \times X$ for some $W \in \mathcal{F}$ with $W \le U \wedge V$. The composite of $[U, f] \colon X \to Y$ and $[V, g] \colon Y \to Z$ is $[U \wedge V, h]$ with $h(w, x) = g(w, f(w, x))$. The category $\mathcal{E}_{\mathcal{F}}$ with the objects of $\mathcal{E}$ and these maps is the **filterquotient of a topos** $\mathcal{E}$ by $\mathcal{F}$. The functor $\Phi \colon \mathcal{E} \to \mathcal{E}_{\mathcal{F}}$ is the identity on objects and sends $f \colon X \to Y$ to $[1, f \pi_2]$.
:::

We write maps with variables, as in $h(w, x)$; each such formula is a composite of projections, pairings and the given maps. The filter $\mathcal{F}$, ordered by $\supseteq$, is a directed poset, since it is closed under meets. By @prop:lim-filtered-set, $\operatorname{Hom}_{\mathcal{F}}(X, Y)$ is the colimit of the sets $\operatorname{Hom}(U \times X, Y)$ over $U \in \mathcal{F}$, with restriction as transition maps.

::: theorem thm:cotp-filterquotient (The filterquotient is a topos) {lean="none: this chapter has no Lean ties"}
Let $\mathcal{F}$ be a filter of $\operatorname{Sub}(1)$ in a topos $\mathcal{E}$.

1. $\mathcal{E}_{\mathcal{F}}$ is a category and $\Phi$ is a functor.
2. For $U \in \mathcal{F}$, the map $\Phi(U_X \rightarrowtail X)$ is an isomorphism. So each map of $\mathcal{E}_{\mathcal{F}}$ is $\Phi(f)$ composed with an isomorphism.
3. $\mathcal{E}_{\mathcal{F}}$ has finite limits, and $\Phi$ preserves them.
4. $\mathcal{E}_{\mathcal{F}}$ is a topos and $\Phi$ is logical. Its subobjects of $X$ are the classes of $\operatorname{Sub}(X)$ for the relation $A \sim A'$ if $A \wedge W_X = A' \wedge W_X$ for some $W \in \mathcal{F}$.
5. $\Phi$ preserves epis and images. Let $\phi$ be a formula whose symbols are maps and subobjects of $\mathcal{E}$. The meaning of $\phi$ in $\mathcal{E}_{\mathcal{F}}$ is the class of its meaning in $\mathcal{E}$. A sentence is valid in $\mathcal{E}_{\mathcal{F}}$ if and only if its meaning in $\mathcal{E}$ lies in $\mathcal{F}$.
6. If $\mathcal{E}$ satisfies the external axiom of choice, so does $\mathcal{E}_{\mathcal{F}}$.
:::

::: proof
*1.* If $f, f'$ agree on $W \times X$ and $g, g'$ agree on $W' \times Y$, the two composites agree on $(W \wedge W') \times X$. So composition is well defined. Associativity holds since both composites are $k(w, g(w, f(w, x)))$, and $[1, \pi_2]$ is a unit since $\pi_2(w, x) = x$. Also $\Phi(g) \Phi(f) = [1, g f \pi_2] = \Phi(g f)$.

*2.* Let $m \colon U \times X \to X$ be the projection, and let $\mu = [U, 1_{U \times X}] \colon X \to U \times X$. Then $\Phi(m) \mu = [U, \pi_2]$, which agrees with $[1, \pi_2]$ on $U \times X$. And $\mu \Phi(m)$ sends $(u, (u', x))$ to $(u, x)$, which is $(u', x)$ since $U$ is subterminal. So $\mu$ is inverse to $\Phi(m)$. For each map, $[U, f] = \Phi(f) \mu$.

*3.* Let $D$ be a finite diagram in $\mathcal{E}$ with limit $\lim D$. For each $Z$, composition with the cone gives
$$ \operatorname{Hom}_{\mathcal{F}}(Z, \lim D) = \operatorname*{colim}_U \lim_k \operatorname{Hom}(U \times Z, D_k) \to \lim_k \operatorname*{colim}_U \operatorname{Hom}(U \times Z, D_k) , $$
and this map is a bijection by @thm:lim-filtered-commute. So $\Phi$ preserves finite limits. Now let $D$ be a finite diagram in $\mathcal{E}_{\mathcal{F}}$. Take $W \in \mathcal{F}$ below the $U$ of all its arrows and such that its finitely many equations hold on $W$. Replace each object $X$ by $W \times X$ and each arrow by its representative on $W$. This gives a diagram $D'$ in $\mathcal{E}$, and part 2 gives $D \cong \Phi(D')$. So $D$ has a limit.

*4.* Monos first. Let $\Phi(a) \colon \Phi A \to \Phi X$ be a mono, with $a$ in $\mathcal{E}$; by part 2 each mono has this form up to isomorphism. Its kernel pair is $\Phi$ of the kernel pair $p_1, p_2 \colon K \to A$ of $a$, by part 3. So $p_1, p_2$ agree on $W \times K$ for some $W \in \mathcal{F}$. Then $a$ restricted to $W \times A$ has the kernel pair $W \times K$ with equal projections, so it is a mono. By part 2 it gives the same subobject as $\Phi(a)$. So each subobject in $\mathcal{E}_{\mathcal{F}}$ is $\Phi(A)$ for a subobject $A$ of $X$ in $\mathcal{E}$. Next, $\Phi(A) \le \Phi(A')$ holds exactly when some $[U, h] \colon A \to A'$ satisfies $a' h = a \pi_2$ on $W \times A$, that is, when $A \wedge W_X \le A'$ for some $W \in \mathcal{F}$. This gives the description of the subobjects.

Now power objects. For $Z$ and $X$ we compare
$$ \operatorname{Hom}_{\mathcal{F}}(Z, PX) = \operatorname*{colim}_U \operatorname{Sub}(U \times Z \times X) \quad \text{and} \quad \operatorname{Sub}(Z \times X) / {\sim} . $$
Here $\operatorname{Hom}(U \times Z, PX) \cong \operatorname{Sub}(U \times Z \times X)$ sends $\rho$ to the subobject that it names. A subobject of $U \times Z \times X$ is a subobject of $Z \times X$, and we send it to its class. Restriction from $U$ to $W$ replaces $B$ by $B \wedge W_{Z \times X}$, which has the same class, so the map is well defined. It is onto, using $U = 1$. It is injective, since $B \sim B'$ means $B \wedge W_{Z \times X} = B' \wedge W_{Z \times X}$, an equation in the colimit. Under part 2, this map is the pullback of $\Phi(\in_X)$ along $[U, \rho] \times 1_X$, since $\Phi$ preserves pullbacks and names. So $\Phi(PX)$ with $\Phi(\in_X)$ is a power object of $X$ (@def:etop-topos), and $\Phi$ is logical (@def:etop-logical).

*5.* Let $e \colon X \to Y$ be an epi of $\mathcal{E}$, and let $a, b \colon U \times Y \to Z$ with $[U, a] \Phi(e) = [U, b] \Phi(e)$. Then $a (1 \times e)$ and $b (1 \times e)$ agree on $W \times X$. The map $1_W \times e$ is an epi by part 1 of @lem:etop-epi-stable, so $a$ and $b$ agree on $W \times Y$. So $\Phi(e)$ is an epi. Then $\Phi$ takes the factorization of @thm:etop-image to an epi followed by a mono, which gives the image by part 2 of @thm:etop-image.

By part 4, $\operatorname{Sub}_{\mathcal{F}}(X)$ is the quotient poset of $\operatorname{Sub}(X)$ by $\sim$. This relation respects $\wedge$, $\vee$ and $\Rightarrow$: for $\Rightarrow$ use the Heyting identity
$$ c \wedge (x \Rightarrow y) = c \wedge \bigl( (c \wedge x) \Rightarrow (c \wedge y) \bigr) . $$
It holds because $(c \wedge x) \Rightarrow (c \wedge y) = (c \wedge x) \Rightarrow y = c \Rightarrow (x \Rightarrow y)$ and $c \wedge (c \Rightarrow z) = c \wedge z$. So the quotient map is a map of Heyting algebras. It commutes with inverse images, which are pullbacks, and with $\exists$, which is an image. For $\forall$ along $\pi \colon Z \times X \to Z$, note that $\forall_\pi A$ is the equalizer of the transpose $Z \to \Omega^X$ of $\chi_A$ and the transpose of $\top \pi_X$. A map $z \colon T \to Z$ factors through $\forall_\pi A$ exactly when $\pi^{-1}(\operatorname{im} z) \le A$, by the adjunction $\pi^{-1} \dashv \forall_\pi$. That is, when $(z \times 1)^{-1} A$ is all of $T \times X$, by part 3 of @lem:etop-epi-stable. A logical functor preserves $\Omega^X$, transposes and equalizers, so $\Phi$ commutes with $\forall$. By induction on $\phi$, using @def:intl-interpretation, the meaning in $\mathcal{E}_{\mathcal{F}}$ is the class of the meaning in $\mathcal{E}$. A sentence means a $U \in \operatorname{Sub}(1)$, and its class is the top exactly when $W \le U$ for some $W \in \mathcal{F}$, that is, when $U \in \mathcal{F}$.

*6.* By part 2 it is enough to split an epi $\Phi(e)$ with $e \colon X \to Y$ in $\mathcal{E}$. By part 5, $\Phi(\operatorname{im} e)$ is the image of $\Phi(e)$, which is all of $Y$. So $W_Y \le \operatorname{im} e$ for some $W \in \mathcal{F}$. The map $1_W \times e \colon W \times X \to W \times Y$ is the pullback of the epi $X \to \operatorname{im} e$ along $W_Y \rightarrowtail \operatorname{im} e$, so it is an epi and has a section $t$. By part 2, $\Phi(1_W \times e)$ and $\Phi(e)$ differ by isomorphisms, so $\Phi(t)$ gives a section of $\Phi(e)$.
:::

A truth value $U \in \mathcal{F}$ becomes true in $\mathcal{E}_{\mathcal{F}}$, and the truth values of $\mathcal{E}_{\mathcal{F}}$ are the classes $\operatorname{Sub}(1) / \mathcal{F}$. @fig:cotp-quotient shows the smallest interesting case.

::: figure fig:cotp-quotient {fig=f10-cotp-quotient width=0.7}
The truth values of $\mathsf{Set}^{\{1, 2, 3\}}$ form the cube of the subsets of $\{1, 2, 3\}$. The ultrafilter $\mathcal{F}$ of the sets that contain $1$ is the face of the four filled dots, on the upper left. Two truth values are in one class when they agree inside a member of $\mathcal{F}$. There are two classes: $\mathcal{F}$, the class of the top, and its complement, the class of the bottom. The quotient is $\{0, 1\}$, and $\mathcal{E}_{\mathcal{F}}$ is equivalent to $\mathsf{Set}$ through the first coordinate.
:::

## Ultrafilters give models of ETCS

::: theorem thm:cotp-well-pointed (Well-pointed quotients) {lean="none: this chapter has no Lean ties"}
Let $\mathcal{E}$ be a topos with a natural numbers object that satisfies the external axiom of choice, and let $\mathcal{F}$ be an ultrafilter of $\operatorname{Sub}(1)$. Then $\mathcal{E}_{\mathcal{F}}$ satisfies the four conditions of @def:etop-etcs.
:::

::: proof
By @thm:intl-diaconescu, $\mathcal{E}$ is Boolean, so $\operatorname{Sub}(1)$ is a Boolean algebra and @def:bool-ultrafilter applies.

*Nondegenerate.* $\operatorname{Hom}_{\mathcal{F}}(0, Y)$ has one element, since $U \times 0 \cong 0$ in a cartesian closed category. So $0$ is initial in $\mathcal{E}_{\mathcal{F}}$. If $0 \cong 1$ there, then the subobject $\Phi(0 \rightarrowtail 1)$ is the top of $\operatorname{Sub}_{\mathcal{F}}(1)$, and $0 \in \mathcal{F}$ by part 5 of @thm:cotp-filterquotient. But an ultrafilter is proper.

*The point generates.* By part 2 of @thm:cotp-filterquotient, two different maps of $\mathcal{E}_{\mathcal{F}}$ may be taken as $\Phi(f) \neq \Phi(g)$ with $f, g \colon X \to Y$. Let $E \rightarrowtail X$ be their equalizer, $C = \neg E$, and $V \in \operatorname{Sub}(1)$ the image of $C \to 1$. If $V \notin \mathcal{F}$, then $\neg V \in \mathcal{F}$ by @prop:bool-ultrafilter-char. As $C \le V_X$, we get $(\neg V)_X \le E$, so $f$ and $g$ agree on $(\neg V) \times X$, and $\Phi(f) = \Phi(g)$. So $V \in \mathcal{F}$. Choice gives a section $t \colon V \to C$ of the epi $C \to V$, and $x = [V, c t]$ is a global element, where $c \colon C \rightarrowtail X$. If $\Phi(f) x = \Phi(g) x$, then $c t$ restricted to some $W \in \mathcal{F}$ factors through $E$ and through $C$, so through $E \wedge C = 0$. Then $W \le 0$ in $\operatorname{Sub}(1)$, and $0 \in \mathcal{F}$, which is false.

*Natural numbers.* Let $(N, 0, s)$ be the natural numbers object of $\mathcal{E}$. In $\mathcal{E}_{\mathcal{F}}$ let $x = [U, x'] \colon 1 \to X$ and $f = [U, f'] \colon X \to X$, with one $U$ for both. Apply @prop:etop-recursion with $A = U$, $g = x'$ and the map $(y, u) \mapsto f'(u, y)$. It gives $h$ with $h(0, u) = x'(u)$ and $h(s n, u) = f'(u, h(n, u))$. Let $k = [U, (u, n) \mapsto h(n, u)]$. Then $k \Phi(0) = x$ and $k \Phi(s) = f k$. If $k'$ also has both properties, both equations hold for $k'$ on some $W \in \mathcal{F}$. By the uniqueness in @prop:etop-recursion with $A = W$, $k$ and $k'$ agree on $W \times N$. So $\Phi(N)$ is a natural numbers object.

*Choice.* This is part 6 of @thm:cotp-filterquotient.
:::

By @prop:etop-well-pointed, $\mathcal{E}_{\mathcal{F}}$ is Boolean and its global elements decide equality. The model can still be strange, as the next example shows.

::: example ex:cotp-ultrapower (The ultrapower)
Let $\mathcal{E} = \mathsf{Set}^{\mathbb{N}}$, the sequences of sets. Then $\operatorname{Sub}(1) = \mathcal{P}(\mathbb{N})$, and the subterminal $U$ has the value $1$ at $n \in U$ and $\varnothing$ elsewhere. Take an ultrafilter $\mathcal{F}$ that contains the cofinite sets, by @thm:bool-ultrafilter-lemma. A map $U \to X$ is a family $(x_n)_{n \in U}$ with $x_n \in X_n$. So the global elements of $X$ in $\mathcal{E}_{\mathcal{F}}$ are the families $(x_n)$, with two families equal when they agree on a member of $\mathcal{F}$. This is the ultraproduct of the sets $X_n$. The natural numbers object of $\mathcal{E}$ is the constant sequence $\mathbb{N}$, so the global elements of $\Phi(N)$ form the ultrapower $\mathbb{N}^{\mathbb{N}} / \mathcal{F}$. The class of $(n)_{n}$ agrees with the numeral $s^k 0$ only at $n = k$, so it is none of them. The topos $\mathcal{E}$ satisfies choice, one coordinate at a time, so $\mathcal{E}_{\mathcal{F}}$ is a model of ETCS by @thm:cotp-well-pointed.
:::

::: example ex:cotp-new-set (A new set and a new number)
Let $\mathcal{E}$ be the Cohen topos of $B$, let $\mathcal{F}$ be an ultrafilter of $\operatorname{Sub}(1)$, and fix $b \in B$. The set $\gamma = g(\hat{b})$ has a class in $\mathcal{E}_{\mathcal{F}}$, a global element of the power object of $\Phi(\hat{\mathbb{N}})$. By part 3 of @thm:cotp-generic, the meaning of $\gamma = j(\hat{A})$ is $0$ for each $A \subseteq \mathbb{N}$. So $\gamma$ is different from each old set in $\mathcal{E}_{\mathcal{F}}$ too, by part 5 of @thm:cotp-filterquotient.

Seen from outside, there is one old set that comes close. Let $A = \{ n : U_{b, n} \in \mathcal{F} \}$. The truth value of $\hat{n} \in \gamma$ is $U_{b, n}$, so for each $n \in \mathbb{N}$ the model says $\hat{n} \in \gamma$ exactly when it says $\hat{n} \in j(\hat{A})$. But $\gamma$ and $j(\hat{A})$ are different, and $\mathcal{E}_{\mathcal{F}}$ is well-pointed by @thm:cotp-choice and @thm:cotp-well-pointed. So some global element $x$ of $\Phi(\hat{\mathbb{N}})$ lies in exactly one of them, and $x$ is none of the $\hat{n}$. The model has numbers that no numeral names, as in @ex:cotp-ultrapower.
:::

The construction of this section keeps each sentence whose meaning lies in $\mathcal{F}$. For a sentence that is valid in $\mathcal{E}$, the meaning is $1$, which lies in every filter.

::: check chk:cotp-filterquotient
Let $\mathcal{F} = \{1\}$. Describe $\mathcal{E}_{\mathcal{F}}$ and $\Phi$. Then let $\mathcal{F} = \operatorname{Sub}(1)$, and describe $\mathcal{E}_{\mathcal{F}}$.
:::
