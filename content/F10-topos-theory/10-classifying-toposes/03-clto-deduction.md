---
title: Geometric deduction
---

A theory proves more sequents than its axioms. This section gives the rules of deduction for geometric logic, proves that they are sound in each Grothendieck topos, and brings each formula to a normal form.

## The rules

Fix a signature $\Sigma$. The rules below derive geometric sequents. A rule with a double line can be used in both directions.

1. *Structure.* $\varphi \vdash_{\vec{x}} \varphi$. From $\varphi \vdash_{\vec{x}} \psi$ and $\psi \vdash_{\vec{x}} \chi$ infer $\varphi \vdash_{\vec{x}} \chi$. From $\varphi \vdash_{\vec{x}} \psi$ infer $\varphi[\vec{t}/\vec{x}] \vdash_{\vec{y}} \psi[\vec{t}/\vec{x}]$ for terms $\vec{t}$ in context $\vec{y}$.
2. *Equality.* $\top \vdash_{x} x = x$, and $(\vec{x} = \vec{y}) \wedge \varphi \vdash_{\vec{z}} \varphi[\vec{y}/\vec{x}]$, where $\vec{z}$ holds the variables of $\vec{x}$, $\vec{y}$ and $\varphi$.
3. *Meets.* $\varphi \vdash_{\vec{x}} \top$, $\varphi \wedge \psi \vdash_{\vec{x}} \varphi$ and $\varphi \wedge \psi \vdash_{\vec{x}} \psi$. From $\varphi \vdash_{\vec{x}} \psi$ and $\varphi \vdash_{\vec{x}} \chi$ infer $\varphi \vdash_{\vec{x}} \psi \wedge \chi$.
4. *Joins.* $\varphi_j \vdash_{\vec{x}} \bigvee_{i \in I} \varphi_i$ for each $j \in I$. From $\varphi_i \vdash_{\vec{x}} \psi$ for all $i \in I$ infer $\bigvee_{i \in I} \varphi_i \vdash_{\vec{x}} \psi$.
5. *Existence.* For $y$ not in $\vec{x}$: $\varphi \vdash_{\vec{x}, y} \psi$ holds if and only if $\exists y \, \varphi \vdash_{\vec{x}} \psi$ holds. Here $y$ is not free in $\psi$. This rule has a double line.
6. *Distributive law.* $\varphi \wedge \bigvee_{i} \psi_i \vdash_{\vec{x}} \bigvee_{i} (\varphi \wedge \psi_i)$.
7. *Frobenius law.* $\varphi \wedge \exists y \, \psi \vdash_{\vec{x}} \exists y \, (\varphi \wedge \psi)$, for $y$ not in $\vec{x}$.

In these rules, $\varphi[\vec{t}/\vec{x}]$ first renames the bound variables of $\varphi$ so that none of them occurs in $\vec{t}$, as in @def:intl-interpretation, part 5. Then it puts $t_i$ for each free $x_i$.

Rules 1 to 3 and the existence rule are those of Chapter 6 (@def:intl-deduction). Rule 4 replaces the binary rules for $\vee$. In Chapter 6 the laws 6 and 7 follow from the rules for $\Rightarrow$. Here there is no $\Rightarrow$, so we take them as rules. A theory $\mathbb{T}$ *proves* a sequent $\sigma$, written $\mathbb{T} \vdash \sigma$, if a derivation from the axioms of $\mathbb{T}$ ends in $\sigma$. Rule 4 has a premise for each $i \in I$, so a derivation is a well-founded tree that may have infinite branching. We write $\varphi \dashv\vdash_{\vec{x}} \psi$ if both sequents are provable.

A few rules follow at once. From $\exists y \, \psi \vdash_{\vec{x}} \exists y \, \psi$, rule 5 gives $\psi \vdash_{\vec{x}, y} \exists y \, \psi$. So $\varphi \vdash_{\vec{x}, y} \psi$ gives $\exists y \, \varphi \vdash_{\vec{x}} \exists y \, \psi$. In the same way, $\wedge$ and $\bigvee$ preserve $\vdash$ in each argument. Renaming a bound variable gives a provably equivalent formula, by rules 1 and 5.

## Soundness

::: theorem thm:clto-soundness (Soundness of geometric logic) {lean="none: this chapter has no Lean ties"}
Let $\mathbb{T}$ be a geometric theory, and let $M$ be a model of $\mathbb{T}$ in a Grothendieck topos $\mathcal{E}$. Each sequent that $\mathbb{T}$ proves is valid in $M$.
:::

::: proof
*Plan.* We prove that each rule sends sequents valid in $M$ to a sequent valid in $M$. Then induction over the well-founded derivation gives the claim. The new steps are rules 4, 6 and 7.

First, @prop:intl-substitution holds for geometric formulas. Its proof needs one more case: a map $t$ satisfies $t^{-1}(\bigvee_i A_i) = \bigvee_i t^{-1}(A_i)$. To see this, write $\bigvee_i A_i$ as the image of $\coprod_i A_i \to X$. By part 3 of @lem:etop-epi-stable, $t^{-1}$ of this image is the image of the pullback of $\coprod_i A_i \to X$ along $t$. Pullback along $t$ is a left adjoint (@thm:etop-pullback-functor), so it preserves all coproducts. In a Grothendieck topos, the coproducts of a slice $\mathcal{E}/X$ are formed in $\mathcal{E}$. So the pullback is $\coprod_i t^{-1}(A_i)$, and its image is $\bigvee_i t^{-1}(A_i)$.

Rules 1, 2, 3 and 5 are valid in $M$ by the proof of @thm:intl-soundness, which uses only @prop:intl-substitution and the adjunction $\exists_\pi \dashv \pi^{-1}$. Rule 4 holds since $\bigvee_i A_i$ is the least upper bound in $\operatorname{Sub}(X)$.

*Rule 6.* Let $a \colon A \rightarrowtail X$ be the meaning of $\varphi$, and $B_i$ the meaning of $\psi_i$. For a mono $a$ and a subobject $C$ of $X$, $A \wedge C = \exists_a a^{-1}(C)$. By the case above, $a^{-1}(\bigvee_i B_i) = \bigvee_i a^{-1}(B_i)$ in $\operatorname{Sub}(A)$. The map $\exists_a$ is a left adjoint, so it preserves joins. So $A \wedge \bigvee_i B_i = \bigvee_i (A \wedge B_i)$.

*Rule 7.* Let $\pi \colon X \times Y \to X$ be the projection, $A \in \operatorname{Sub}(X)$ and $B \in \operatorname{Sub}(X \times Y)$. The square with $a \times 1_Y$ and $\pi$ is a pullback. So by @lem:intl-beck-chevalley,
$$ A \wedge \exists_\pi B = \exists_a a^{-1} \exists_\pi B = \exists_a \exists_{\pi'} (a \times 1_Y)^{-1} B = \exists_\pi \exists_{a \times 1_Y} (a \times 1_Y)^{-1} B = \exists_\pi (\pi^{-1} A \wedge B) , $$
where $\pi' \colon A \times Y \to A$ is the projection and $\pi (a \times 1_Y) = a \pi'$.
:::

## The normal form

A formula $\{\vec{x} . \varphi\}$ is in *regular normal form* if $\varphi = \exists y_1 \cdots \exists y_k \, (\alpha_1 \wedge \dots \wedge \alpha_m)$ with atomic $\alpha_j$, for $k, m \ge 0$.

::: lemma lem:clto-normal-form (Normal form of geometric formulas) {lean="none: this chapter has no Lean ties"}
Each geometric formula $\{\vec{x} . \varphi\}$ is provably equivalent, with no axioms, to a join $\bigvee_{i \in I} \rho_i$ of formulas in regular normal form in context $\vec{x}$. If $\varphi$ is coherent, then $I$ can be taken finite. The formulas in regular normal form in context $\vec{x}$ form a set $\mathrm{Reg}(\vec{x})$. For a geometric theory $\mathbb{T}$, put $S_\varphi = \{\rho \in \mathrm{Reg}(\vec{x}) : \mathbb{T} \vdash (\rho \vdash_{\vec{x}} \varphi)\}$. Then $\varphi \dashv\vdash_{\vec{x}} \bigvee S_\varphi$ in $\mathbb{T}$, and $\varphi \dashv\vdash_{\vec{x}} \psi$ if and only if $S_\varphi = S_\psi$.
:::

::: proof
*Plan.* Induction on $\varphi$, with the rules for $\bigvee$, the distributive law and the Frobenius law.

An atomic formula is in regular normal form, with $k = 0$ and $m = 1$, and so is $\top$, with $k = m = 0$. A join of joins is a join, by rule 4. For $\exists w \, \bigvee_i \rho_i$, we show $\exists w \, \bigvee_i \rho_i \dashv\vdash_{\vec{x}} \bigvee_i \exists w \, \rho_i$. From left to right, $\rho_i \vdash_{\vec{x}, w} \exists w \, \rho_i$ for each $i$. Rule 4 joins these sequents, and rule 5 binds $w$. From right to left, $\rho_i \vdash_{\vec{x}, w} \bigvee_j \rho_j$, then rule 5 and rule 4.

For $\varphi \wedge \psi$, let $\varphi \dashv\vdash \bigvee_i \exists \vec{y}_i \, \alpha_i$ and $\psi \dashv\vdash \bigvee_j \exists \vec{z}_j \, \beta_j$, where $\alpha_i$ and $\beta_j$ are finite meets of atoms. Rename the bound variables so that no $\vec{y}_i$ meets a $\vec{z}_j$ or $\vec{x}$. The distributive law, used twice, gives $\varphi \wedge \psi \dashv\vdash \bigvee_{i, j} (\exists \vec{y}_i \, \alpha_i \wedge \exists \vec{z}_j \, \beta_j)$. The other direction of each step is rule 4 with rule 3. The Frobenius law, used once for each bound variable, gives $\exists \vec{y}_i \, \alpha_i \wedge \exists \vec{z}_j \, \beta_j \dashv\vdash \exists \vec{y}_i \, \exists \vec{z}_j \, (\alpha_i \wedge \beta_j)$. The other direction holds since $\exists$ is monotone.

Each step keeps a finite index set finite. A formula in regular normal form is a finite string. Its letters are symbols of $\Sigma$, connectives and variables from a fixed countable list for each sort, after renaming. So these formulas form a set $\mathrm{Reg}(\vec{x})$.

Let $\varphi \dashv\vdash_{\vec{x}} \bigvee_i \rho_i$ be a normal form. Each $\rho_i$ is in $S_\varphi$, so $\varphi \vdash \bigvee S_\varphi$. Rule 4 gives $\bigvee S_\varphi \vdash \varphi$. So $S_\varphi = S_\psi$ gives $\varphi \dashv\vdash \psi$, and the other direction is the cut rule.
:::

@lem:clto-normal-form repairs the defect of rule 3 of @def:clto-geometric-formula. The class of all formulas equivalent to $\varphi$ is a proper class, since it contains $\varphi \vee \bigvee_{i \in I} \bot$ for each set $I$. We let the set $S_\varphi$ stand for it. So the classes in one context form a set of size at most $2^{|\mathrm{Reg}(\vec{x})|}$. The category of Section 10.4 has these classes as objects, and it is small.

::: example ex:clto-normal-form (A nested formula)
Let $\varphi = \exists y \, (R(x, y) \wedge (S(y) \vee \exists z \, T(y, z)))$ in context $x$. The distributive law under $\exists y$ gives $\exists y \, ((R(x, y) \wedge S(y)) \vee (R(x, y) \wedge \exists z \, T(y, z)))$. Next, $\exists y$ passes through the join. Last, the Frobenius law moves $\exists z$ out of the meet:
$$ \varphi \dashv\vdash_{x} \exists y \, (R(x, y) \wedge S(y)) \vee \exists y \, \exists z \, (R(x, y) \wedge T(y, z)) . $$
@fig:clto-normal-form draws the two trees. The test `TestNestedAll` checks the equivalence in each structure with at most two elements.
:::

::: figure fig:clto-normal-form {fig=f10-clto-normal-form width=0.9}
On the left, the tree of the nested formula $\exists y \, (R(x, y) \wedge (S(y) \vee \exists z \, T(y, z)))$, with the join in the middle. On the right, its normal form: one join at the root and two regular formulas under it. Arrows mark where the distributive law and the Frobenius law act. The program builds both trees from the formula and checks that the right tree has a single join, at its root.
:::

The package `examples/F10/theories` computes the normal form. The function below follows the proof. It first renames the bound variables apart, then it treats each connective.

```go file=examples/F10/theories/formula.go region=normal
// NormalForm returns regular formulas whose disjunction is provably
// equivalent to f, by the distributive law and the Frobenius law. It
// first renames the bound variables, so that they differ from each other
// and from the free variables. Then blocks of "there is" can be joined.
func NormalForm(f Formula) []Regular {
    used := map[string]bool{}
    for _, x := range Free(f) {
        used[x] = true
    }
    return nf(alpha(f, map[string]string{}, used))
}

func nf(f Formula) []Regular {
    switch f.Kind {
    case Atom:
        return []Regular{{Atoms: []Formula{f}}}
    case Top:
        return []Regular{{}} // one disjunct: the empty conjunction
    case Bot:
        return nil // no disjunct: the empty disjunction
    case Or:
        var out []Regular
        for _, s := range f.Subs {
            out = append(out, nf(s)...)
        }
        return out
    case Exists: // ∃v ⋁ r = ⋁ ∃v r
        var out []Regular
        for _, r := range nf(f.Subs[0]) {
            out = append(out, Regular{Bound: append([]string{f.Var}, r.Bound...), Atoms: r.Atoms})
        }
        return out
    }
    out := []Regular{{}} // And: distributive law, then Frobenius
    for _, s := range f.Subs {
        parts := nf(s)
        var next []Regular
        for _, a := range out {
            for _, b := range parts {
                next = append(next, Regular{
                    Bound: append(append([]string{}, a.Bound...), b.Bound...),
                    Atoms: append(append([]Formula{}, a.Atoms...), b.Atoms...),
                })
            }
        }
        out = next
    }
    return out
}
```

The test `TestRandom` builds 3000 random formulas. In random structures with at most three elements, it compares the truth of each formula with the truth of its normal form.

::: check chk:clto-deduction
1. Bring $(P \vee Q) \wedge (P' \vee Q')$ to normal form, for atomic $P, Q, P', Q'$ in one context. How many regular formulas does it have?
2. Derive $\exists y \, \varphi \vdash_{\vec{x}} \exists y \, \varphi$ backwards with rule 5, and say which sequent it gives in the context $\vec{x}, y$.
:::
