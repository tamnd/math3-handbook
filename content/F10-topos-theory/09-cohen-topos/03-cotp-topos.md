---
title: The Cohen topos
---

This section builds the topos of Cohen's conditions and gives the tools for computing in it. Truth at a condition follows the clauses of forcing. The constant sheaves are the old sets of $\mathsf{Set}$ inside the topos, and first-order statements about them keep their truth.

## Conditions and sheaves

::: definition def:cotp-cohen-topos (Cohen topos) {lean="none: this chapter has no Lean ties"}
Let $P$ be a poset whose elements form a set. We write $\mathsf{Sh}_{\neg\neg}(P)$ for the topos of the sheaves on $P$ for the dense topology (@def:gtop-dense). Let $B$ be a nonempty set. The *Cohen poset* $\operatorname{Fn}(B \times \mathbb{N}, 2)$ is the set of the finite partial functions $p$ from $B \times \mathbb{N}$ to $2 = \{0, 1\}$, with $q \le p$ when $q \supseteq p$. Its elements are *conditions*. The topos $\mathsf{Sh}_{\neg\neg}(\operatorname{Fn}(B \times \mathbb{N}, 2))$ is the **Cohen topos** of $B$.
:::

By @ex:lawt-poset-not-not, the dense topology on $P$ is the topology $\neg\neg$ of $\mathsf{PSh}(P)$. So $\mathsf{Sh}_{\neg\neg}(P)$ is a Boolean topos by @thm:lawt-double-negation. Its subterminal objects are the regular down-sets of $P$. The Cohen poset has the empty condition $\varnothing$ as its top. Two conditions $p$ and $q$ are *compatible* if they have a common extension. For the Cohen poset this means that $p$ and $q$ agree on the places where both are defined. Then $p \cup q$ is their largest common extension. Otherwise they are *incompatible*. The package `examples/F10/conditions` stores a condition on finitely many places as two bit masks, and it tests the order and compatibility with bit operations.

```go file=examples/F10/conditions/cond.go region=order
// Extends reports whether q ≤ p, that is, whether q contains p.
func (q Cond) Extends(p Cond) bool {
    return p.Dom&^q.Dom == 0 && q.Val&p.Dom == p.Val
}

// Compatible reports whether p and q agree on their common places.
func Compatible(p, q Cond) bool {
    return (p.Val^q.Val)&p.Dom&q.Dom == 0
}

// Meet returns the union of two compatible conditions, the largest
// condition below both. The second result is false if they are not
// compatible.
func Meet(p, q Cond) (Cond, bool) {
    if !Compatible(p, q) {
        return Cond{}, false
    }
    return Cond{Dom: p.Dom | q.Dom, Val: p.Val | q.Val}, true
}
```

A set $D$ of conditions is dense below $p$ if each $q \le p$ has an extension in $D$. For instance, the conditions that are defined at a fixed place $(b, n)$ are dense below each $p$. If $q$ is not defined at $(b, n)$, extend $q$ by a value there. @fig:cotp-dense shows this for one row of places.

::: figure fig:cotp-dense {fig=f10-cotp-dense width=0.85}
The set $D$ of the conditions defined at place 5 is dense below $p = \{0 \mapsto 1, 2 \mapsto 0\}$. Left: $p$. Middle: three conditions $q \le p$. Right: for each $q$ an extension $r \in D$, framed. The program checks the order relations. A full search over the conditions on the places 0 to 5 checks that $D$ is dense below $p$. It also checks that "value 1 at place 5" is not dense below $p$.
:::

## Truth at a condition

Let $X$ be a sheaf on $P$, let $x \in X(p)$, and let $\phi$ be a formula in a context with $[\![ \vec{x} ]\!] = X$. As in @cor:intl-site-forcing, $p \Vdash \phi(x)$ means $x \in [\![ \phi ]\!](p)$. For $q \le p$ we write $x|_q$ for the restriction of $x$ to $q$. A sentence has the context $1$, and we write $p \Vdash \phi$ for it.

::: proposition prop:cotp-truth (Forcing in the sheaves for not not) {lean="none: this chapter has no Lean ties"}
Let $X$ be a sheaf on $P$ for the dense topology, $x \in X(p)$, and $\phi$, $\psi$ formulas in context.

1. If $p \Vdash \phi(x)$ and $q \le p$, then $q \Vdash \phi(x|_q)$.
2. $p \Vdash \phi(x)$ if and only if the $q \le p$ with $q \Vdash \phi(x|_q)$ are dense below $p$.
3. No condition forces $\bot$. Next, $p \Vdash (\phi \vee \psi)(x)$ if and only if the $q \le p$ that force $\phi(x|_q)$ or $\psi(x|_q)$ are dense below $p$. And $p \Vdash (\exists y \colon Y \, \phi)(x)$ if and only if the $q \le p$ with $q \Vdash \phi(x|_q, y)$ for some $y \in Y(q)$ are dense below $p$.
4. $p \Vdash (\phi \Rightarrow \psi)(x)$ if and only if each $q \le p$ that forces $\phi(x|_q)$ forces $\psi(x|_q)$. So $p \Vdash \neg\phi(x)$ if and only if no $q \le p$ forces $\phi(x|_q)$. And $p \Vdash (\forall y \colon Y \, \phi)(x)$ if and only if $q \Vdash \phi(x|_q, y)$ for each $q \le p$ and each $y \in Y(q)$.
5. $p \Vdash \phi(x)$ if and only if $p \Vdash \neg\neg\phi(x)$. The $q \le p$ that force $\phi(x|_q)$ or $\neg\phi(x|_q)$ are dense below $p$.
6. A sentence $\phi$ is valid if and only if each condition forces it, and $\neg\phi$ is valid if and only if no condition forces $\phi$.
:::

::: proof
*1.* The subobject $[\![ \phi ]\!]$ is a subpresheaf of $X$, so it is closed under restriction.

*2.* If $p \Vdash \phi(x)$, then by part 1 the set is all of the $q \le p$. Conversely, let $D$ be the set, a dense sieve on $p$. The elements $x|_q$ for $q \in D$ form a matching family for the sheaf $[\![ \phi ]\!]$, so they have an amalgamation $z \in [\![ \phi ]\!](p)$. Both $z$ and $x$ are amalgamations in $X$, so $z = x$, and $x \in [\![ \phi ]\!](p)$.

*3 and 4.* These are the clauses of @cor:intl-site-forcing, where a sieve on $p$ covers when it is dense below $p$. The empty sieve is not dense below $p$, as $p \le p$ has no extension in it. The clause for $\neg\phi$ is the clause for $\phi \Rightarrow \bot$.

*5.* By part 4 twice, $p \Vdash \neg\neg\phi(x)$ says that no $q \le p$ forces $\neg\phi$, that is, each $q \le p$ has some $r \le q$ that forces $\phi$. This says that the forcing conditions are dense below $p$, which is part 2. For the second claim, let $q \le p$. If no $r \le q$ forces $\phi(x|_r)$, then $q \Vdash \neg\phi(x|_q)$ by part 4.

*6.* The sentence means a subsheaf $[\![ \phi ]\!]$ of $1$. It is valid when this subsheaf is all of $1$, that is, when each condition forces $\phi$. By part 4, $p \Vdash \neg \phi$ exactly when no $q \le p$ forces $\phi$. So each condition forces $\neg\phi$ exactly when no condition forces $\phi$.
:::

So the truth value of $\phi$ at $p$ is the set of the $q \le p$ that force $\phi$. By part 2 it is a regular down-set. These clauses are the clauses of the forcing relation of F9. The difference is in the reading: here they are theorems about one topos, derived from its internal logic.

## Constant sheaves

Let $\Delta S$ be the constant presheaf of a set $S$ and $L = \mathbf{a} \Delta$, as in @prop:etop-nno-grothendieck. We write $\hat{S} = L S$. The sheaf $\hat{S}$ is the **constant sheaf on a site** with value $S$, here the site $P$ with the dense topology. For $s \in S$ let $\hat{s} \colon 1 \to \hat{S}$ be $L$ of the map $s \colon 1 \to S$, and we use the same name for its element at each stage. Thus $\hat{s} = \eta(s)$ at each stage, where $\eta \colon \Delta S \to \mathbf{a} \Delta S$ is the unit of sheafification.

::: proposition prop:cotp-constant (Constant sheaves on a poset) {lean="none: this chapter has no Lean ties"}
Let $P$ be a nonempty poset whose elements form a set, with the dense topology, and let $S$ be a set.

1. $\Delta S$ is separated, so $\hat{S} = (\Delta S)^+$. An element of $\hat{S}(p)$ is a class $[D, f]$ of a dense sieve $D$ on $p$ and a function $f \colon D \to S$ with $f(r) = f(q)$ for $r \le q$ in $D$. Two classes are equal when the functions agree on a dense sieve on $p$.
2. For each $x \in \hat{S}(p)$, the $q \le p$ with $x|_q = \hat{s}$ for some $s \in S$ are dense below $p$. If $s \neq s'$, then $\hat{s} \neq \hat{s}'$ at each stage.
3. $L$ is a left adjoint of the functor $\Gamma(F) = \mathsf{Sh}_{\neg\neg}(P)(1, F)$. It preserves finite limits and all colimits, and $\hat{\mathbb{N}}$ with $\hat{0}$ and $L(s)$ is a natural numbers object.
4. For the Cohen poset, $\Delta S$ is a sheaf if and only if $S$ has at most one element.
:::

::: proof
*1.* In $\Delta S$ each restriction is the identity. A dense sieve $D$ on $p$ contains some $q \le p$, so two elements of $S$ that agree on $D$ are equal. So $\Delta S$ is separated, and $\hat{S} = (\Delta S)^+$ by part 2 of @thm:shfs-plus. Since the restrictions are identities, a matching family for $\Delta S$ on $D$ is a function $f$ on $D$ with $f(r) = f(q)$ for $r \le q$. The rest is the definition of $(\Delta S)^+$.

*2.* Let $x = [D, f]$ and $q \in D$. The sieve $D$ contains each $r \le q$, and $f$ is constant on them with the value $s = f(q)$. So $x|_q = [{\downarrow} q, f|_{{\downarrow} q}] = \eta(s) = \hat{s}$. Here $D$ is dense below $p$. By part 2 of @thm:shfs-plus, $\eta$ is injective at each stage, which gives the second claim.

*3.* The proof of @prop:etop-nno-grothendieck shows that $L \dashv \Gamma$, that $L$ preserves finite limits, and that $\hat{\mathbb{N}}$ is a natural numbers object. A left adjoint preserves colimits.

*4.* For $S$ empty or with one element, a dense sieve is not empty, so each matching family has exactly one amalgamation. Let $s \neq s'$ in $S$ and $b \in B$. Let $D$ be the sieve of the conditions defined at $(b, 0)$, a dense sieve on $\varnothing$. Let $f(q) = s$ if $q(b, 0) = 1$ and $f(q) = s'$ if $q(b, 0) = 0$. This is a matching family, and an amalgamation $z \in \Delta S(\varnothing) = S$ would satisfy $z = s$ and $z = s'$.
:::

The next result is the main tool of the chapter. It says that the topos computes with the old sets as $\mathsf{Set}$ does. A formula has *constant types* if each of its variables has a type $\hat{S}$. Its only symbols beyond the logic are $=$, subobjects $L(R)$ for relations $R \subseteq S_1 \times \dots \times S_k$, and maps $L(f)$. By part 3, $L(R)$ is a subobject of $L(S_1 \times \dots \times S_k) \cong \hat{S}_1 \times \dots \times \hat{S}_k$.

::: corollary cor:cotp-constants (Old sets keep their first-order truth) {lean="none: this chapter has no Lean ties"}
Let $P$ be as in @prop:cotp-constant, let $S$, $T$ be sets, and let $p \in P$.

1. $p \Vdash \hat{s} = \hat{s}'$ if and only if $s = s'$. For $R \subseteq S \times T$, $p \Vdash \langle \hat{s}, \hat{t} \rangle \in L(R)$ if and only if $(s, t) \in R$. For $f \colon S \to T$, $L(f) \, \hat{s} = \widehat{f(s)}$.
2. $p \Vdash \forall x \colon \hat{S} \; \phi(x)$ if and only if $p \Vdash \phi(\hat{s})$ for each $s \in S$. Here $\phi$ may contain elements of sheaves at the stage $p$.
3. $p \Vdash \exists x \colon \hat{S} \; \phi(x)$ if and only if the $q \le p$ with $q \Vdash \phi(\hat{s})$ for some $s \in S$ are dense below $p$.
4. Let $\phi(x_1, \dots, x_k)$ have constant types, and let $s_1, \dots, s_k$ be members of the sets of the types. Either each condition forces $\phi(\hat{s}_1, \dots, \hat{s}_k)$ or none does, and the first case holds exactly when $\phi(s_1, \dots, s_k)$ is true in $\mathsf{Set}$.
5. A map $g \colon \hat{S} \to Y$ is a mono if and only if no condition forces $g(\hat{s}) = g(\hat{s}')$ for $s \neq s'$.
6. Let $j \colon \widehat{\mathcal{P}(\mathbb{N})} \to P\hat{\mathbb{N}}$ be the name of the subobject $L(\ni)$ of $\widehat{\mathcal{P}(\mathbb{N})} \times \hat{\mathbb{N}}$, where $\ni$ is the set of the pairs $(A, n)$ with $n \in A$. Then $p \Vdash \hat{n} \in j(\hat{A})$ if and only if $n \in A$, and $j$ is a mono.
:::

::: proof
*1.* By part 2 of @thm:intl-kripke-joyal, $p \Vdash x = y$ for $x, y \in X(p)$ exactly when $x = y$. So the first claim is part 2 of @prop:cotp-constant. The functor $L$ preserves monos, and the element $\langle \hat{s}, \hat{t} \rangle$ is $\widehat{(s, t)}$ in $L(S \times T)$. If $(s, t) \in R$, then $\widehat{(s, t)}$ lies in $L(R)$. If $\widehat{(s, t)} \in L(R)(p)$, then by part 2 of @prop:cotp-constant for $L(R)$, some $q \le p$ has $\widehat{(s, t)} = \hat{r}$ with $r \in R$. The first claim for $S \times T$ gives $(s, t) = r \in R$. The last claim holds since $L$ is a functor.

*2.* If $p$ forces the formula, take $y = \hat{s}$ in part 4 of @prop:cotp-truth. Conversely, let $q \le p$ and $x \in \hat{S}(q)$. By part 2 of @prop:cotp-constant, the $r \le q$ with $x|_r = \hat{s}$ for some $s$ are dense below $q$. Each such $r$ forces $\phi(\hat{s})$, by part 1 of @prop:cotp-truth, so it forces $\phi(x|_r)$. By part 2 of @prop:cotp-truth, $q \Vdash \phi(x)$, and part 4 gives the claim.

*3.* If $q \Vdash \phi(y)$ with $y \in \hat{S}(q)$, then densely below $q$ the element $y$ restricts to some $\hat{s}$. So the two dense conditions of part 3 of @prop:cotp-truth and of the claim are equivalent.

*4.* We use induction on $\phi$. For atomic formulas this is part 1, since a term built from maps $L(f)$ is computed in $\mathsf{Set}$. For $\wedge$ it is clear. If $\phi$ or $\psi$ is true, all conditions force it, so all force $\phi \vee \psi$. If both are false, no condition forces either, and a dense set below $p$ is not empty, so no condition forces $\phi \vee \psi$. If $\phi$ is false or $\psi$ is true, part 4 of @prop:cotp-truth shows that all conditions force $\phi \Rightarrow \psi$. If $\phi$ is true and $\psi$ is false, then $p$ forces $\phi$ and not $\psi$, so $p$ does not force $\phi \Rightarrow \psi$. Negation is the case $\psi = \bot$. The quantifiers follow from parts 2 and 3 in the same way.

*5.* We use part 1 of @prop:intl-mono-epi, part 6 of @prop:cotp-truth and part 2 twice. So $g$ is a mono exactly when each $p$ forces $g(\hat{s}) = g(\hat{s}') \Rightarrow \hat{s} = \hat{s}'$ for all $s, s'$. For $s = s'$ this always holds. For $s \neq s'$ no condition forces $\hat{s} = \hat{s}'$, so by part 4 of @prop:cotp-truth it says that no $q$ forces $g(\hat{s}) = g(\hat{s}')$.

*6.* By the definition of a name, $p \Vdash \hat{n} \in j(\hat{A})$ exactly when $p \Vdash \langle \hat{A}, \hat{n} \rangle \in L(\ni)$, which is part 1. Let $A \neq A'$, say with $n \in A \setminus A'$. If $q \Vdash j(\hat{A}) = j(\hat{A}')$, then $q$ forces $\hat{n} \in j(\hat{A}')$, since it forces $\hat{n} \in j(\hat{A})$. This contradicts the first claim. So $j$ is a mono by part 5.
:::

By part 4, $\hat{\mathbb{N}}$ with $L(+)$, $L(\cdot)$ and $L(<)$ satisfies exactly the first-order sentences that $\mathbb{N}$ satisfies. Part 4 says nothing about quantifiers over $P\hat{\mathbb{N}}$, which is not a constant sheaf. Section 9.4 shows that $j$ is not an epi, so the topos has subsets of $\hat{\mathbb{N}}$ that are not old. We write $\hat{A}$ also for $j(\hat{A})$.

::: check chk:cotp-topos
In the Cohen poset, find a common extension of $\{(b, 1) \mapsto 0\}$ and $\{(b, 2) \mapsto 1\}$, and show that $\{(b, 1) \mapsto 0\}$ and $\{(b, 1) \mapsto 1, (b, 2) \mapsto 1\}$ are incompatible. Then use part 4 of @cor:cotp-constants to decide whether each condition forces $\forall m \colon \hat{\mathbb{N}} \; \exists n \colon \hat{\mathbb{N}} \; m < n$.
:::
