---
title: The real numbers of a topos
---

In sets, a real number is a cut in the rationals, and N1 takes the lower part of the cut (@def:reals-dedekind-cut). In a topos we keep both parts, because without excluded middle the upper part does not follow from the lower part. This section defines the object of Dedekind reals and computes it for presheaves and for sheaves on a space.

## The rationals

Let $\mathcal{E}$ be a topos with a natural numbers object $N$ (@def:etop-nno). The constructions of $\mathbb{Z}$ from $\mathbb{N} \times \mathbb{N}$ and of $\mathbb{Q}$ from $\mathbb{Z} \times \mathbb{N}$ use finite limits and quotients by equivalence relations, and Section 6.6 makes these in each topos. This gives an object $Q$ with $0$, $1$, $+$, $\cdot$ and a strict order $<$. In a general topos the laws of $Q$ have proofs by induction [@johnstone2002]. We use the laws only in Grothendieck toposes, where they have a short proof.

For a small site, the functor $L = \mathbf{a} \Delta$ of @prop:etop-nno-grothendieck preserves finite limits and all colimits. So $N = L \mathbb{N}$ and $Q \cong L \mathbb{Q}$, with the order $L({<}) \rightarrowtail L \mathbb{Q} \times L \mathbb{Q}$. In presheaves, $Q$ is the constant presheaf with the value $\mathbb{Q}$. In $\mathsf{Sh}(X)$, $Q(V)$ is the set of locally constant functions $V \to \mathbb{Q}$ (@prop:shv-constant), and $q < r$ holds at $V$ when $q(t) < r(t)$ for each $t \in V$.

Each function $h$ between finite products of $\mathbb{N}$ and $\mathbb{Q}$ gives an arrow $L(h)$ between the products of $N$ and $Q$. Each relation $S$ on these sets gives a relation $L(S)$. We write them with the same letters. For example, $(m, n) \mapsto m / (n + 1)$ is an arrow $N \times N \to Q$.

::: lemma lem:intl-rationals (Laws of the rational numbers) {lean="none: this chapter has no Lean ties"}
Let $\phi$ and $\psi$ be formulas whose variables have the types $N$ and $Q$. Let them be built from the functions and relations above and equations with $\top$, $\bot$, $\wedge$, $\vee$ and $\exists$ only. If $\phi$ implies $\psi$ for all values in $\mathbb{N}$ and $\mathbb{Q}$, then $\phi \vdash_{\vec{x}} \psi$ holds in $\mathsf{Sh}(\mathcal{C}, J)$.
:::

::: proof
Let $\{ \phi \}$ be the set of the values in $\mathbb{N}^i \times \mathbb{Q}^j$ that satisfy $\phi$. We show that $[\![ \phi ]\!] = L \{ \phi \}$, by induction on $\phi$. Equations and relations are equalizers and inverse images, $\top$ is the whole context, and $\wedge$ is a pullback. As $L$ preserves finite limits, these cases follow. As $L$ is a left adjoint, it preserves the initial object, sums and epis. So it preserves $\bot$. It also preserves the factorization of a map into an epi and a mono, that is, images. This gives the case $\exists$. A union $A \cup B$ is the image of $A + B$, and this gives the case $\vee$. If $\{ \phi \} \subseteq \{ \psi \}$, then $L$ of the inclusion gives $[\![ \phi ]\!] \leq [\![ \psi ]\!]$.
:::

So $\top \vdash_{q, r \colon Q} q < r \vee q = r \vee r < q$ and $q < q \vdash_{q \colon Q} \bot$ hold, and $q < r \vdash_{q, r} \exists s \, (q < s \wedge s < r)$ holds. The same is true for $0 < \delta \vdash_{\delta \colon Q} \exists n \, (1 / (n + 1) < \delta)$. The lemma does not speak about $\forall$ and $\Rightarrow$, which $L$ does not preserve in general.

::: definition def:intl-dedekind-reals (Object of Dedekind reals) {lean="none: this chapter has no Lean ties"}
Let $\mathcal{E}$ be a topos with a natural numbers object. The **object of Dedekind real numbers** $R_D$ is the subobject of $PQ \times PQ$ of the pairs $(\ell, u)$ that satisfy these four formulas, in which $q$ and $r$ have the type $Q$.

1. *Inhabited:* $\exists q \; q \in \ell$ and $\exists r \; r \in u$.
2. *Rounded:* $\forall q \, (q \in \ell \Leftrightarrow \exists r \, (q < r \wedge r \in \ell))$ and $\forall r \, (r \in u \Leftrightarrow \exists q \, (q < r \wedge q \in u))$.
3. *Disjoint:* $\forall q \; \neg (q \in \ell \wedge q \in u)$.
4. *Located:* $\forall q \, \forall r \, (q < r \Rightarrow q \in \ell \vee r \in u)$.
:::

The subobject is the meaning of the conjunction of the four formulas in the context $\ell, u \colon PQ$. In $\mathsf{Set}$, a pair $(\ell, u)$ is a real number $x$ with $\ell = \{ q : q < x \}$ and $u = \{ r : x < r \}$. Indeed, $\ell$ is a cut in the sense of N1. It is not empty and not all of $\mathbb{Q}$, as $u$ is inhabited and disjoint from $\ell$. For $q < p$ with $p \in \ell$, locatedness gives $q \in \ell$ or $p \in u$, and the second case is excluded. Rounded means that $\ell$ has no largest element. Then $u$ is determined by $\ell$: it is the set of $r$ with some $s < r$ outside $\ell$. This step is intuitionistic. Conversely, each cut $\ell$ of N1 gives such a $u$, but the proof that the pair is located splits into the cases $q \in \ell$ and $q \notin \ell$. That split is excluded middle, and a topos need not have it.

## Presheaves

::: example ex:intl-reals-presheaves (Dedekind reals in presheaves)
Let $\mathcal{C}$ be a small category. In $\mathsf{PSh}(\mathcal{C})$, $R_D$ is the constant presheaf with the value $\mathbb{R}$.

An element of $PQ$ at the stage $c$ is a subpresheaf of $\mathsf{y}(c) \times \Delta \mathbb{Q}$. It is a family of sets $\ell_f \subseteq \mathbb{Q}$, one for each arrow $f \colon d \to c$, with $\ell_f \subseteq \ell_{f g}$. Only maximal sieves cover, so "or" and "there is" hold at a stage only when a disjunct or a witness exists at that stage. The four formulas at $c$ then say that each $(\ell_f, u_f)$ is a cut in $\mathsf{Set}$, that is, a real number $x_f$. Now $\ell_{1_c} \subseteq \ell_f$ gives $x_{1_c} \leq x_f$, and $u_{1_c} \subseteq u_f$ gives $x_f \leq x_{1_c}$. So all the $x_f$ are equal, and an element of $R_D(c)$ is one real number. Restriction keeps it.
:::

## Sheaves on a space

For sheaves on a space $X$, fix an open set $V$ and parameters at $V$. For a formula $\phi$, the open sets $W \subseteq V$ at which $\phi$ holds are closed under subsets (@prop:intl-local). They are closed under unions too, because $[\![ \phi ]\!]$ is a subsheaf (@prop:shfs-subsheaves). So they are the open subsets of one largest open set $[\phi]$. By @cor:intl-site-forcing, $[\phi \wedge \psi] = [\phi] \cap [\psi]$ and $[\phi \vee \psi] = [\phi] \cup [\psi]$. Also $\phi \Rightarrow \psi$ holds at $V$ exactly when $[\phi] \subseteq [\psi]$, and $\neg \phi$ holds at $V$ exactly when $[\phi] = \varnothing$.

::: theorem thm:intl-dedekind-reals (Dedekind reals on a space) {lean="none: this chapter has no Lean ties"}
Let $X$ be a topological space. In $\mathsf{Sh}(X)$ the object $R_D$ is isomorphic to the sheaf $C(-, \mathbb{R})$ of continuous real functions. The function $f \in C(V, \mathbb{R})$ corresponds to the pair with $\ell_q = \{ f > q \}$ and $u_r = \{ f < r \}$.
:::

::: proof
*Plan.* We write the four formulas at a stage $V$ as conditions on open sets. Then we read them at each point.

*Elements of $PQ$.* An element of $PQ(V)$ is a subsheaf $S$ of the sheaf $Q$ restricted to $V$. For $q \in \mathbb{Q}$, let $\ell_q$ be the union of the open $W \subseteq V$ such that the constant $q$ lies in $S(W)$. By gluing, the constant $q$ lies in $S(\ell_q)$. Each element of $Q(W)$ is constant on the parts of an open cover of $W$, so $S$ is determined by the family $(\ell_q)_{q \in \mathbb{Q}}$. Each family of open sets arises: let $S(W)$ hold the locally constant $g$ with $g^{-1}(q) \subseteq \ell_q$ for each $q$. For a constant $q$ we have $[q \in \ell] = \ell_q$.

*Quantifiers over $Q$.* We claim that $\forall q \, \phi$ holds at $V$ if and only if $\phi(q)$ holds at $V$ for each constant $q$. One direction is part 5 of @cor:intl-site-forcing. For the other, let $W \subseteq V$ and $g \in Q(W)$. The sets $g^{-1}(q)$ cover $W$, and $\phi(q)$ holds on each of them. So $\phi(g)$ holds at $W$, because $[\![ \phi ]\!]$ is a subsheaf (@prop:shfs-subsheaves). In the same way, $[\exists q \, \phi] = \bigcup_{q} [\phi(q)]$, with the union over constants. For constants, $[q < r]$ is $V$ if $q < r$ and empty if not.

*The conditions.* With these rules, the four formulas at $V$ become conditions on the families $(\ell_q)$ and $(u_r)$:
$$ \begin{aligned} & \textstyle \bigcup_q \ell_q = V , && \textstyle \bigcup_r u_r = V , && \textstyle \ell_q = \bigcup_{r > q} \ell_r , && \textstyle u_r = \bigcup_{q < r} u_q , \\ & \ell_q \cap u_q = \varnothing , && \ell_q \cup u_r = V \;\, (q < r) . \end{aligned} $$
For example, the formula of rounded lower cuts holds at $V$ exactly when $[q \in \ell] = [\exists r \, (q < r \wedge r \in \ell)]$ for each constant $q$, which is the third condition.

*Points.* Let $(\ell, u)$ satisfy the conditions, and let $t \in V$. Put $L_t = \{ q : t \in \ell_q \}$ and $U_t = \{ r : t \in u_r \}$. The six conditions say that $(L_t, U_t)$ is a cut in $\mathsf{Set}$, so it is a real number $f(t)$. Then $\{ f > q \} = \ell_q$ and $\{ f < r \} = u_r$. These sets are open, and the open rays generate the topology of $\mathbb{R}$, so $f$ is continuous. Conversely, for a continuous $f$ the sets $\{ f > q \}$ and $\{ f < r \}$ satisfy the six conditions, by the density of $\mathbb{Q}$. The two maps are inverse to each other. Restriction to $W \subseteq V$ intersects each set with $W$ on one side and restricts $f$ on the other, so the bijections form an isomorphism of sheaves.
:::

@fig:intl-cut draws the pair for one function. The lower part at $q$ is the open set where the graph lies above the level $q$.

::: figure fig:intl-cut {fig=f10-intl-cut width=0.9}
A continuous function $f$ on an interval, a level $q$ and a level $r > q$. The thick part of the lower axis is $\ell_q = \{ f > q \}$, and the thick part of the upper axis is $u_r = \{ f < r \}$. Together they cover the interval, which is the located condition. The program samples $f$ and checks that the two sets cover the interval and that $\ell_q$ misses $\{ f < q \}$.
:::

::: example ex:intl-sum-of-cuts (The sum of two cuts at a stage)
For $x = (\ell, u)$ and $y = (\ell', u')$, the sum $x + y$ is the term with the lower part $\{ q \mid \exists r \, \exists s \, (r \in \ell \wedge s \in \ell' \wedge q < r + s) \}$, and the upper part is defined in the same way. By the rules of the proof, at the stage $V$ its lower part at $q$ is the open set $\bigcup_{r + s > q} \{ f > r \} \cap \{ g > s \}$. This is $\{ f + g > q \}$, as $\mathbb{Q}$ is dense. So the sum of cuts is the pointwise sum of functions.

For an example, let $V = \mathbb{R}$, $f(t) = t$ and $g(t) = 1 - t$. Then $\{ f > r \} \cap \{ g > s \}$ is the interval $(r, 1 - s)$, which is nonempty when $r + s < 1$. For $q < 1$ and a point $t$, choose rationals $r < t$ and $s < 1 - t$ with $r + s > q$. Then $t$ lies in the interval $(r, 1 - s)$. So the lower part at $q$ is $\mathbb{R}$ for $q < 1$, and it is empty for $q \geq 1$. The sum is the constant $1$.
:::

## Other reals

The *Cauchy reals* $R_C$ are the classes of Cauchy sequences in $Q$ with a modulus of convergence. In $\mathsf{Sh}(\mathbb{R})$, an element of $Q^N$ at $V$ is a sequence of locally constant functions, and each of them is constant on each interval in $V$. So a limit of such a sequence is constant on each interval. The function $t$ is a Dedekind real at $\mathbb{R}$, but it is not a Cauchy real on any nonempty open set. Indeed, an element of $R_C$ at $V$ is given by such a sequence on each set of an open cover of $V$, and the argument applies to each set of the cover.

In $\mathsf{Set}$ the two kinds agree: for each $n$, take the first rational in a fixed enumeration of $\mathbb{Q}$ whose distance from the real is less than $1 / (n + 1)$. In a topos the condition "the distance from $q$ to $x$ is less than $1 / (n + 1)$" need not satisfy excluded middle, and then there need not be a first such $q$. With countable choice (Section 6.9) one can choose a sequence instead.

::: pitfall
Do not take one-sided cuts as the reals of a topos. In $\mathsf{Sh}(\mathbb{R})$, the lower parts without the upper parts give the functions $f$ with each $\{ f > q \}$ open, that is, the lower semicontinuous functions that are locally bounded above. The indicator function of $(0, \infty)$ is one of them, and it has no upper part. Located for $q = 0$ and $r = 1/2$ puts $0$ into the open set $u_{1/2}$, and disjoint keeps $u_{1/2}$ away from $\ell_{1/2} = (0, \infty)$.
:::

::: check chk:intl-reals
1. For $f(t) = \lvert t \rvert$ on $\mathbb{R}$, find $\ell_q$ and $u_r$ for all $q$ and $r$.
2. Why do we need both parts of a cut in a topos? Name the step of the computation in $\mathsf{Set}$ that fails.
3. In $\mathsf{PSh}(\mathcal{C})$, is $R_D$ the same object as $Q$? Is it the constant presheaf of a set?
:::
