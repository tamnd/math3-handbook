---
title: Kripke models
---

A search for terms shows that a formula without $\vee$ has no proof. For all formulas there is a second method, which plays for intuitionistic logic the part that truth tables play for classical logic: a formula without an intuitionistic proof is refuted by a finite model of a new kind. Kripke introduced the models in 1965 [@kripke1965]. This section defines them, proves that they are sound and complete for intuitionistic propositional logic, and gives a program that finds a countermodel.

## Worlds and forcing

Think of a world as a state of knowledge, at a stage of research. At each stage some atomic facts are established, and research can go on to later stages, at which more is known. A fact that is established stays established, but a fact that is not established now may be established later, and different lines of research may establish different facts.

::: definition def:cuho-kripke (Kripke model)
A **Kripke model** $K = (W, \leq, V)$ is a nonempty set $W$ of worlds with a partial order $\leq$ and a map $V$ that gives each world $w$ a set $V(w)$ of variables, such that $w \leq v$ implies $V(w) \subseteq V(v)$. The model is finite if $W$ is finite. If $w \leq v$, we say that $v$ is above $w$.
:::

::: definition def:cuho-forcing (Forcing)
In a Kripke model, the relation $w \Vdash A$, read "$w$ forces $A$", is defined by induction on $A$:

1. $w \Vdash p$ if $p \in V(w)$, and $w \Vdash \bot$ never holds;
2. $w \Vdash A \wedge B$ if $w \Vdash A$ and $w \Vdash B$;
3. $w \Vdash A \vee B$ if $w \Vdash A$ or $w \Vdash B$;
4. $w \Vdash A \to B$ if for every $v \geq w$ with $v \Vdash A$, also $v \Vdash B$.

We write $w \nVdash A$ if $w$ does not force $A$, and $w \Vdash \Gamma$ if $w$ forces each formula of $\Gamma$.
:::

Only clause 4 looks at other worlds. It reads the BHK clause for implication in terms of knowledge: $A \to B$ is established at $w$ when at each later stage at which $A$ is established, $B$ is too. For a negation, $w \Vdash \neg A$ if no world above $w$ forces $A$: $\neg A$ is established when $A$ can never be established. A model with one world is a valuation of F2, and in it forcing is truth.

::: lemma lem:cuho-persistence (Persistence)
If $w \Vdash A$ and $w \leq v$, then $v \Vdash A$.
:::

::: proof
By induction on $A$. For a variable this is the condition on $V$, and for $\bot$ there is nothing to show. The cases $\wedge$ and $\vee$ follow from the induction hypothesis. If $w \Vdash A \to B$ and $w \leq v$, then each $u \geq v$ is also $\geq w$ by transitivity, so each $u \geq v$ that forces $A$ forces $B$.
:::

## A model that refutes the excluded middle

Take two worlds $w_0 \leq w_1$, with $V(w_0) = \emptyset$ and $V(w_1) = \{p\}$. At $w_0$ the fact $p$ is not yet established, but it will be. Then $w_0 \nVdash p$, and $w_0 \nVdash \neg p$ since $w_1 \Vdash p$. So $w_0 \nVdash p \vee \neg p$. In the same model, neither world forces $\neg p$, so $w_0 \Vdash \neg\neg p$; since $w_0 \nVdash p$, $w_0 \nVdash \neg\neg p \to p$. For Peirce's law, $w_0 \nVdash p \to q$ since $w_1 \Vdash p$ and $w_1 \nVdash q$, and $w_1 \Vdash p$; so both worlds force $(p \to q) \to p$, and $w_0$ does not force $p$. @fig:cuho-kripke draws this model with two others.

::: figure fig:cuho-kripke {fig=f7-cuho-kripke width=1.0}
Three Kripke models, drawn with the order going up. Each world shows its variables, and the formulas under each model are not forced at its root. Left: $w_0 \leq w_1$ with $p$ at $w_1$, which refutes $p \vee \neg p$, $\neg\neg p \to p$ and Peirce's law. Middle: a root $w_0$ with two worlds above it, $p$ at one and nothing at the other, which refutes $\neg p \vee \neg\neg p$: the root forces neither $\neg p$, because of the left world, nor $\neg\neg p$, because of the right world. Right: a root with $p$ and $q$ at one world above it and $p$ and $r$ at the other, which refutes $(p \to q \vee r) \to (p \to q) \vee (p \to r)$.
:::

## Soundness

::: proposition prop:cuho-kripke-sound (Soundness)
If $\Gamma \vdash_{\mathrm{i}} A$, then in every Kripke model every world $w$ with $w \Vdash \Gamma$ forces $A$. In particular, if some world of some model does not force $A$, then $\nvdash_{\mathrm{i}} A$.
:::

::: proof
By induction on an intuitionistic derivation of $A$ whose open assumptions are in $\Gamma$, for all $\Gamma$ and $w$ at once. An assumption is in $\Gamma$, so $w$ forces it. The rules for $\wedge$ and ${\vee}\mathrm{I}$ follow from clauses 2 and 3. For ${\to}\mathrm{E}$, $w \Vdash B \to A$ and $w \Vdash B$ give $w \Vdash A$, with $v = w$ in clause 4. For ${\to}\mathrm{I}$, with the conclusion $A = B \to C$, the derivation of $C$ has its open assumptions in $\Gamma \cup \{B\}$; let $v \geq w$ with $v \Vdash B$. By persistence $v \Vdash \Gamma$, so the induction hypothesis at $v$ gives $v \Vdash C$, and so $w \Vdash B \to C$. For ${\vee}\mathrm{E}$, $w \Vdash B \vee C$ gives $w \Vdash B$ or $w \Vdash C$, and the induction hypothesis for the derivation of the matching branch, with $\Gamma \cup \{B\}$ or $\Gamma \cup \{C\}$, gives $w \Vdash A$. For ${\bot}\mathrm{E}$, the premise would give $w \Vdash \bot$, which never holds, so the case does not occur.
:::

The rule RAA is not sound for Kripke models: the model above forces $\neg\neg p$ at $w_0$, but not $p$. So the proof breaks at RAA, as it must.

## The search for a countermodel

The program tries all small models. It takes the orders to be trees with the root $w_0$, which is enough by @exr:cuho-unravel, and it takes $V$ to be given by a set of worlds for each variable, closed upwards.

::: algorithm alg:cuho-kripke (Search for a countermodel)
Input: a formula $A$ and a number $m$. Output: a Kripke model whose order is a tree with at most $m$ worlds and whose root does not force $A$, with the fewest worlds possible, or the answer that there is none of that size.

1. For $n = 1, 2, \dots, m$:
2. For each tree on the worlds $w_0, \dots, w_{n-1}$, given by a parent $w_j$ with $j < i$ for each $w_i$ with $i \geq 1$:
3. For each choice of a set of worlds closed upwards for each variable of $A$, let $V(w)$ be the set of variables whose set contains $w$. If $w_0 \nVdash A$, return the model.
4. Return that there is no model.
:::

```go file=examples/F7/cuho/kripke.go region=cuho-forces
// Forces reports whether the world w forces a: a variable by Val, never ⊥, A ∧ B and A ∨ B part by part at w, and
// A → B when every world v ≥ w that forces A forces B.
func (k *Model) Forces(w int, a *Prop) bool {
    switch a.Kind {
    case Atom:
        return k.Val[w][a.Name]
    case Bot:
        return false
    case And:
        return k.Forces(w, a.A) && k.Forces(w, a.B)
    case Or:
        return k.Forces(w, a.A) || k.Forces(w, a.B)
    }
    for v := w; v < k.N; v++ {
        if k.Le[w][v] && k.Forces(v, a.A) && !k.Forces(v, a.B) {
            return false
        }
    }
    return true
}
```

```go file=examples/F7/cuho/kripke.go region=cuho-kripke
// Countermodel searches the Kripke models whose order is a tree with at most max worlds, fewest worlds first, for
// one whose root does not force a. It gives nil if there is none of that size.
func Countermodel(a *Prop, max int) *Model {
    atoms := Atoms(a)
    for n := 1; n <= max; n++ {
        parent := make([]int, n)
        var found *Model
        var trees func(w int) bool
        trees = func(w int) bool {
            if w == n {
                k := &Model{N: n, Le: tree(parent)}
                found = valuations(k, atoms, a)
                return found != nil
            }
            for p := 0; p < w; p++ {
                parent[w] = p
                if trees(w + 1) {
                    return true
                }
            }
            return false
        }
        if trees(1) {
            return found
        }
    }
    return nil
}

// valuations tries each choice of an up-closed set of worlds for each variable.
func valuations(k *Model, atoms []string, a *Prop) *Model {
    var ups []int
    for s := 0; s < 1<<k.N; s++ {
        up := true
        for w := 0; w < k.N && up; w++ {
            for v := 0; v < k.N; v++ {
                if s>>w&1 == 1 && k.Le[w][v] && s>>v&1 == 0 {
                    up = false
                }
            }
        }
        if up {
            ups = append(ups, s)
        }
    }
    choice := make([]int, len(atoms))
    var try func(i int) bool
    try = func(i int) bool {
        if i == len(atoms) {
            k.Val = make([]map[string]bool, k.N)
            for w := 0; w < k.N; w++ {
                k.Val[w] = map[string]bool{}
                for j, x := range atoms {
                    if choice[j]>>w&1 == 1 {
                        k.Val[w][x] = true
                    }
                }
            }
            return !k.Forces(0, a)
        }
        for _, s := range ups {
            choice[i] = s
            if try(i + 1) {
                return true
            }
        }
        return false
    }
    if try(0) {
        return k
    }
    return nil
}
```

The worlds are numbered so that a world comes after the worlds below it, and so `Forces` needs to look only at the worlds with larger numbers. The model prints each world with the worlds directly below it and its variables. `ExampleCountermodel` gives the three models of @fig:cuho-kripke, for Peirce's law, for $\neg p \vee \neg\neg p$ and for $(p \to q \vee r) \to (p \to q) \vee (p \to r)$:

```text
w0 {}; w1 > w0 {p}
w0 {}; w1 > w0 {p}; w2 > w0 {}
w0 {}; w1 > w0 {p q}; w2 > w0 {p r}
```

Models with one world are valuations, so a formula that the program refutes with one world is not a classical tautology. The test `TestInhabitOrCountermodel` runs the search of @sec:cuho-inhabitation and this program on 3000 random formulas without $\vee$ over the variables $p$ and $q$, and checks that each formula has exactly one of a term and a countermodel with at most four worlds: 715 have a term and 2285 have a countermodel. The test does not prove anything about other formulas; the next theorem does.

## Completeness

::: theorem thm:cuho-kripke-complete (Completeness for finite Kripke models)
If $\nvdash_{\mathrm{i}} A$, then some finite Kripke model has a world that does not force $A$. The model can be taken to have at most $2^{s}$ worlds, where $s$ is the number of formulas in $\operatorname{Sub}(A)$.
:::

The proof builds one model from the formulas of $S = \operatorname{Sub}(A)$. It uses weakening and cut for intuitionistic derivations: if $\Gamma \vdash_{\mathrm{i}} B$ and $\Gamma \subseteq \Delta$ then $\Delta \vdash_{\mathrm{i}} B$, and if $\Gamma \vdash_{\mathrm{i}} B$ and $\Gamma \cup \{B\} \vdash_{\mathrm{i}} C$ then $\Gamma \vdash_{\mathrm{i}} C$. The proofs of @prop:pnd-weakening and @prop:pnd-cut in F2 do not use RAA, so they hold for $\vdash_{\mathrm{i}}$.

Call a set $w \subseteq S$ a *prime theory* of $S$ if it is closed (if $B \in S$ and $w \vdash_{\mathrm{i}} B$, then $B \in w$), consistent ($w \nvdash_{\mathrm{i}} \bot$), and prime (if $B \vee C \in w$, then $B \in w$ or $C \in w$). The *canonical model* of $A$ has the prime theories of $S$ as its worlds, inclusion as its order, and the variables of $w$ as $V(w)$.

::: lemma lem:cuho-prime (Prime extension)
Let $\Delta \subseteq S$ and $C \in S$ with $\Delta \nvdash_{\mathrm{i}} C$. Then there is a prime theory $w \supseteq \Delta$ of $S$ with $w \nvdash_{\mathrm{i}} C$.
:::

::: proof
Among the sets $v$ with $\Delta \subseteq v \subseteq S$ and $v \nvdash_{\mathrm{i}} C$, of which $\Delta$ is one, take a largest one, $w$; there is one, since $S$ is finite. It is closed: if $w \vdash_{\mathrm{i}} B$ with $B \in S$ and $B \notin w$, then $w \cup \{B\} \vdash_{\mathrm{i}} C$ since $w$ is largest, and cut gives $w \vdash_{\mathrm{i}} C$, which is false. It is consistent: if $w \vdash_{\mathrm{i}} \bot$, then $w \vdash_{\mathrm{i}} C$ by ${\bot}\mathrm{E}$. It is prime: if $B \vee B' \in w$ with $B \notin w$ and $B' \notin w$, then $w \cup \{B\} \vdash_{\mathrm{i}} C$ and $w \cup \{B'\} \vdash_{\mathrm{i}} C$ since $w$ is largest, and ${\vee}\mathrm{E}$ gives $w \vdash_{\mathrm{i}} C$.
:::

::: lemma lem:cuho-truth (Truth lemma)
In the canonical model of $A$, for each prime theory $w$ and each $B \in S$: $w \Vdash B$ if and only if $B \in w$.
:::

::: proof
By induction on $B$. For a variable this is the definition of $V$. For $\bot$: no world forces $\bot$, and $\bot \notin w$ since $w$ is consistent. For $B \wedge C$: since $w$ is closed and $B$ and $C$ are in $S$, the rules ${\wedge}\mathrm{E}$ and ${\wedge}\mathrm{I}$ give that $B \wedge C \in w$ if and only if $B \in w$ and $C \in w$, and the induction hypothesis applies. For $B \vee C$: if $B \vee C \in w$, then $B \in w$ or $C \in w$ since $w$ is prime; if $B \in w$, then $w \vdash_{\mathrm{i}} B \vee C$ by ${\vee}\mathrm{I}$, so $B \vee C \in w$, and the same for $C$.

For $B \to C$, let first $B \to C \in w$, and let $v \supseteq w$ be a prime theory with $v \Vdash B$. Then $B \in v$ by the induction hypothesis, and $B \to C \in v$, so $v \vdash_{\mathrm{i}} C$ by ${\to}\mathrm{E}$ and $C \in v$. By the induction hypothesis, $v \Vdash C$. So $w \Vdash B \to C$. Now let $B \to C \notin w$. Since $w$ is closed, $w \nvdash_{\mathrm{i}} B \to C$, and so $w \cup \{B\} \nvdash_{\mathrm{i}} C$, since otherwise ${\to}\mathrm{I}$ would give $w \vdash_{\mathrm{i}} B \to C$. By @lem:cuho-prime there is a prime theory $v \supseteq w \cup \{B\}$ with $v \nvdash_{\mathrm{i}} C$, so $C \notin v$. By the induction hypothesis $v \Vdash B$ and $v \nVdash C$, and $v \geq w$. So $w \nVdash B \to C$.
:::

::: proof
Of @thm:cuho-kripke-complete. The canonical model is a Kripke model: inclusion is a partial order, and $w \subseteq v$ gives $V(w) \subseteq V(v)$. It has at most $2^{s}$ worlds. If $\nvdash_{\mathrm{i}} A$, then @lem:cuho-prime with $\Delta = \emptyset$ and $C = A$ gives a prime theory $w$ with $A \notin w$, and by @lem:cuho-truth, $w \nVdash A$.
:::

The function `Canonical` builds the canonical model of a formula without $\vee$, for which every closed and consistent set is prime. It decides $w \vdash_{\mathrm{i}} B$ by the search of @sec:cuho-inhabitation on the formula $w_1 \to \cdots \to w_k \to B$, where $w_1, \dots, w_k$ are the formulas of $w$. `ExampleCanonical` builds it for $\neg\neg p \to p$, whose subformulas are $\neg\neg p \to p$, $\neg\neg p$, $\neg p$, $p$ and $\bot$, and prints each world with its answer to the question whether it forces $\neg\neg p \to p$:

```text
w0 = {}  false
w1 = {¬¬p → p}  true
w2 = {¬¬p}  false
w3 = {¬¬p → p, ¬p}  true
w4 = {¬¬p → p, ¬¬p, p}  true
w0 {}; w1 > w0 {}; w2 > w0 {}; w3 > w1 {}; w4 > w1, w2 {p}
```

The test `TestCanonical` checks the truth lemma on the canonical models of random formulas with at most seven subformulas, and checks that some world does not force the formula exactly when the search finds no term. @fig:cuho-canonical draws the model. The world $w_2$ knows $\neg\neg p$ but not $p$, and $w_4$ above it knows $p$; so $w_2$ does not force $\neg\neg p \to p$, and neither does $w_0$ below it. This is the two-world countermodel again, inside a larger model.

::: figure fig:cuho-canonical {fig=f7-cuho-canonical width=0.8}
The canonical model of $\neg\neg p \to p$. Each world is a prime theory of the five subformulas, drawn as a box with its formulas, and a line joins two worlds when the lower one is a subset of the upper one with no world between. The worlds that do not force $\neg\neg p \to p$, $w_0$ and $w_2$, are marked. Only $w_4$ contains $p$.
:::

The theorem gives a second decision method, which works for all formulas. To decide $\vdash_{\mathrm{i}} A$, check $A$ at the worlds of the finitely many Kripke models with at most $2^{s}$ worlds, up to the names of the worlds: $A$ is derivable if and only if every such world forces it, by soundness and completeness. The search of @alg:cuho-kripke does not do this with $m = 2^{s}$: it looks only at trees, and the tree that @exr:cuho-unravel makes from a model with $2^{s}$ worlds can have many more worlds. The canonical model avoids the search: by the proof of the theorem, $A$ is derivable if and only if every world of the canonical model of $A$ forces $A$. Both methods can take exponential time, and by @thm:cuho-statman no method takes polynomial time on all formulas unless the open question behind that theorem has an unexpected answer.

The models give a second proof, besides the one from the disjunction property (@prop:cuho-disjunction), of a fact that F2 proved with the table: $\nvdash_{\mathrm{i}} p \vee \neg p$. The proof by models is shorter, and @exr:cuho-glue gives a proof of the disjunction property itself with models.

::: check chk:cuho-kripke
1. In the two-world model with $p$ at $w_1$ only, which worlds force $\neg p$, $\neg\neg p$ and $p \to \neg\neg p$?
2. Find a model that refutes $(\neg q \to \neg p) \to p \to q$, and say why it does.
3. Why does a model with one world never refute a classical tautology?
:::
