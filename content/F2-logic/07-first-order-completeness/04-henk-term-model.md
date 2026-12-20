---
title: The term model
---

The third step builds a structure from the theory. A structure needs elements, and a theory gives only symbols. Henkin's idea is to use the closed terms themselves as the elements. Two closed terms must give the same element when the theory proves them equal, so the universe is a set of classes of closed terms.

## Provable equality of closed terms

In this section $T$ is a theory in a language $\mathcal{L}'$ with at least one constant symbol, so that closed terms exist. Write $C$ for the set of closed terms of $\mathcal{L}'$. For a closed term $t$ and a structure $\mathfrak{A}$, the value $t^{\mathfrak{A}}[s]$ does not depend on the assignment $s$, since $t$ has no variables, and we write $t^{\mathfrak{A}}$ for it.

::: definition def:henk-closed-term (Provable equality of closed terms)
For closed terms $t$ and $u$ of $\mathcal{L}'$, let $t \sim_T u$ if $T \vdash t = u$.
:::

::: lean def:henk-closed-term
:::

::: proposition prop:henk-congruence (Provable equality is a congruence)
1. The relation $\sim_T$ is an equivalence relation on $C$ (@def:equivalence-relation).
2. Let $f$ be an $n$-ary function symbol, and let $t_i \sim_T u_i$ for $i = 1, \dots, n$. Then $f(t_1, \dots, t_n) \sim_T f(u_1, \dots, u_n)$.
3. Let $R$ be an $n$-ary relation symbol, and let $t_i \sim_T u_i$ for $i = 1, \dots, n$. Then $T \vdash R(t_1, \dots, t_n)$ if and only if $T \vdash R(u_1, \dots, u_n)$.
:::

::: proof
1. Reflexivity is the rule ${=}\mathrm{I}$. Symmetry and transitivity are parts of @prop:fnd-equality-derived: from derivations of $t = u$ and $u = v$ from $T$, we get derivations of $u = t$ and $t = v$ from $T$.
2. and 3. These are the congruence parts of @prop:fnd-equality-derived, applied to the $n$ derivations of $t_i = u_i$ from $T$. For part 3, the converse direction uses symmetry.
:::

::: lean prop:henk-congruence
:::

A relation with parts 2 and 3 is a *congruence*: it respects the function and relation symbols. These parts make the next definition independent of the names that we choose for the classes.

::: definition def:henk-term-model (Term model)
The **term model** of $T$ is the structure $\mathfrak{A}_T$ with the following parts. Write $[t]$ for the class of $t$ under $\sim_T$.

1. The universe is the quotient set $C / {\sim_T}$ (@def:quotient-set).
2. For a constant symbol $c$, $c^{\mathfrak{A}_T} = [c]$.
3. For an $n$-ary function symbol $f$, $f^{\mathfrak{A}_T}([t_1], \dots, [t_n]) = [f(t_1, \dots, t_n)]$.
4. For an $n$-ary relation symbol $R$, $([t_1], \dots, [t_n]) \in R^{\mathfrak{A}_T}$ if and only if $T \vdash R(t_1, \dots, t_n)$.
:::

::: lean def:henk-term-model
:::

::: proposition prop:henk-well-defined (The term model is well defined)
1. Parts 3 and 4 of @def:henk-term-model do not depend on the terms $t_i$ that we choose in the classes $[t_i]$.
2. For each closed term $t$, $t^{\mathfrak{A}_T} = [t]$.
3. For closed terms $t$ and $u$, $\mathfrak{A}_T \models t = u$ if and only if $T \vdash t = u$. For an $n$-ary relation symbol $R$ and closed terms $t_1, \dots, t_n$, $\mathfrak{A}_T \models R(t_1, \dots, t_n)$ if and only if $T \vdash R(t_1, \dots, t_n)$.
:::

::: proof
1. Let $[t_i] = [u_i]$ for each $i$, that is, $t_i \sim_T u_i$. Part 2 of @prop:henk-congruence gives $[f(t_1, \dots, t_n)] = [f(u_1, \dots, u_n)]$, and part 3 shows that the condition of part 4 does not change.
2. By induction on $t$. For a constant symbol, $c^{\mathfrak{A}_T} = [c]$ by definition. For $t = f(t_1, \dots, t_n)$, the value is $f^{\mathfrak{A}_T}(t_1^{\mathfrak{A}_T}, \dots, t_n^{\mathfrak{A}_T}) = f^{\mathfrak{A}_T}([t_1], \dots, [t_n]) = [f(t_1, \dots, t_n)]$, by the hypothesis of the induction and part 3 of the definition.
3. By part 2, $\mathfrak{A}_T \models t = u$ if and only if $[t] = [u]$, that is, $T \vdash t = u$. And $\mathfrak{A}_T \models R(t_1, \dots, t_n)$ if and only if $([t_1], \dots, [t_n]) \in R^{\mathfrak{A}_T}$, by part 2, which is the condition $T \vdash R(t_1, \dots, t_n)$.
:::

::: lean prop:henk-well-defined
:::

So the term model makes an atomic sentence true exactly when $T$ derives it. For other sentences this fails in general. The theory $T = \{P(c) \vee Q(c)\}$ derives neither $P(c)$ nor $Q(c)$, so both are false in $\mathfrak{A}_T$, and $\mathfrak{A}_T$ is not a model of $T$. The truth lemma of the next section shows that the term model of a maximal consistent Henkin theory has no such fault. Each element of a term model is the value of a closed term. In @exr:henk-numerals the term model of the empty theory in the language $\{0, S\}$ is a copy of $\mathbb{N}$.

## An example

::: example ex:henk-term-model (A term model with a cycle)
Let $\mathcal{L}' = \{c, f\}$ with a constant symbol $c$ and a unary function symbol $f$, and write $f^n(c)$ for the term with $n$ copies of $f$. Let $T = \{f^4(c) = f(c)\}$. Applying $f$ to both sides $n$ times, by part 2 of @prop:henk-congruence, gives $T \vdash f^{n + 4}(c) = f^{n + 1}(c)$ for each $n$. By transitivity, $f^m(c) \sim_T f^{m'}(c)$ whenever $m, m' \geq 1$ and $m - m'$ is divisible by $3$. So $\mathfrak{A}_T$ has at most the four elements $[c]$, $[f(c)]$, $[f^2(c)]$ and $[f^3(c)]$.

These four classes are different. Let $\mathfrak{B}$ have the universe $\{0, 1, 2, 3\}$, with $c^{\mathfrak{B}} = 0$ and $f^{\mathfrak{B}}$ given by $0 \mapsto 1$, $1 \mapsto 2$, $2 \mapsto 3$ and $3 \mapsto 1$. Then $(f^4(c))^{\mathfrak{B}} = 1 = (f(c))^{\mathfrak{B}}$, so $\mathfrak{B}$ is a model of $T$. The terms $c$, $f(c)$, $f^2(c)$ and $f^3(c)$ have the four different values $0$, $1$, $2$ and $3$ in $\mathfrak{B}$. If $T \vdash f^i(c) = f^j(c)$ for some $i \neq j$ with $i, j \leq 3$, soundness would give $\mathfrak{B} \models f^i(c) = f^j(c)$, which is false. So $\mathfrak{A}_T$ has four elements: $f^{\mathfrak{A}_T}$ sends $[c]$ into a cycle of length $3$, and it is isomorphic to $\mathfrak{B}$. By part 3 of @prop:henk-well-defined it is a model of $T$. @fig:henk-quotient shows the classes.
:::

::: figure fig:henk-quotient {fig=f2-henk-quotient width=0.9}
The term model of $\{f^4(c) = f(c)\}$. Left: the closed terms $c, f(c), f^2(c), \dots$ on a line, each joined to the next by $f$. The equation joins $f^4(c)$ to $f(c)$, and by congruence each $f^{n + 4}(c)$ to $f^{n + 1}(c)$. Right: the four classes, with $f^{\mathfrak{A}_T}$ as arrows. The class $[c]$ leads into a cycle of length $3$.
:::

The example used soundness to show that two terms are not provably equal. For a finite set of closed equations this can be done by a program, which we give now.

## Congruence closure

Let $E$ be a finite set of closed equations in a finite language. Which closed equations does $E$ derive? Fix a number $d$, and let $S$ be the set of closed terms of depth at most $d$. Here the depth of a constant symbol is $0$, and the depth of $f(t_1, \dots, t_n)$ is one more than the largest depth of the $t_i$. The set $S$ is finite, and it contains each subterm of each of its terms. We take $d$ at least the depth of each term in $E$, so that these terms are in $S$. The algorithm computes the classes of $\sim_E$ on $S$: two terms of $S$ end up in one class exactly when $E$ derives their equation.

::: algorithm alg:henk-congruence-closure (Congruence closure)
Input: a finite set $E$ of closed equations and the set $S$ of closed terms of depth at most $d$, with each term of $E$ in $S$. Output: a partition of $S$.

1. start with each term of $S$ in a class of its own
2. for each equation $t = u$ of $E$: merge the classes of $t$ and $u$
3. repeat: for each two terms $f(t_1, \dots, t_n)$ and $f(u_1, \dots, u_n)$ of $S$ with $t_i$ and $u_i$ in one class for each $i$, merge their classes. Stop when a pass merges nothing
4. return the classes
:::

The classes are kept in a union-find structure. Each class is a tree of terms, numbered by their place in $S$, and the root of the tree names the class. `Find` follows the parents to the root, and then points each term on the path at the root, so that later calls are short. `Union` joins two trees:

```go file=examples/F2/termmodel/termmodel.go region=uf
// A UF is a union-find structure on the numbers 0 to n-1. Each class is a tree, parent[i] is the parent of i, and
// the root of the tree is the representative of the class.
type UF struct{ parent []int }

func NewUF(n int) *UF {
    u := &UF{parent: make([]int, n)}
    for i := range u.parent {
        u.parent[i] = i
    }
    return u
}

// Find returns the representative of the class of i, and then points each number on the path from i at it.
func (u *UF) Find(i int) int {
    r := i
    for u.parent[r] != r {
        r = u.parent[r]
    }
    for u.parent[i] != r {
        u.parent[i], i = r, u.parent[i]
    }
    return r
}

// Union merges the classes of i and j, with the smaller representative as the new one, and reports whether the
// classes were different.
func (u *UF) Union(i, j int) bool {
    a, b := u.Find(i), u.Find(j)
    if a == b {
        return false
    }
    u.parent[max(a, b)] = min(a, b)
    return true
}
```

Step 3 does not compare all pairs of terms. For each term $f(t_1, \dots, t_n)$ it forms a signature: the symbol $f$ and the roots of the classes of the $t_i$. Two terms with the same signature must be merged, and a table finds the first term with each signature:

```go file=examples/F2/termmodel/termmodel.go region=closure
for _, e := range eqs {
    uf.Union(index[e[0].String()], index[e[1].String()])
}
for changed := true; changed; {
    changed = false
    // sig maps a function symbol with the classes of the arguments to the first term with them
    sig := make(map[string]int)
    for i, t := range terms {
        if len(t.Args) == 0 {
            continue
        }
        key := t.Fun
        for _, a := range t.Args {
            key += " " + strconv.Itoa(uf.Find(index[a.String()]))
        }
        if j, ok := sig[key]; !ok {
            sig[key] = i
        } else if uf.Union(i, j) {
            changed = true
        }
    }
}
```

Each merge lowers the number of classes by one, so there are fewer than $|S|$ merges, and the loop stops after at most $|S|$ passes. In the last pass no merge happens, so the roots do not change during it. Then any two terms with the same signature are in one class.

::: proposition prop:henk-closure-correct (Congruence closure is correct)
For terms $t$ and $u$ of $S$, @alg:henk-congruence-closure puts $t$ and $u$ in one class if and only if $E \vdash t = u$.
:::

::: proof
Write $t \approx u$ if the output puts $t$ and $u$ in one class.

If $t \approx u$, then $E \vdash t = u$. Each merge in step 2 joins two terms with $E \vdash t = u$. Each merge in step 3 joins two terms whose arguments are in one class. If these arguments are provably equal, then so are the two terms, by part 2 of @prop:henk-congruence. Two terms of one class are joined by a chain of merges, and transitivity gives the claim, by induction on the number of merges.

If $E \vdash t = u$, then $t \approx u$. We build a model $\mathfrak{B}$ of $E$ in which $t$ and $u$ have the values $[t]$ and $[u]$, the classes of $\approx$. Its universe is the set of classes of $\approx$ together with one more element $\star$. Let $c^{\mathfrak{B}} = [c]$. Let $f^{\mathfrak{B}}(x_1, \dots, x_n) = [f(t_1, \dots, t_n)]$ if some term $f(t_1, \dots, t_n)$ of $S$ has $[t_i] = x_i$ for each $i$, and $\star$ otherwise. This does not depend on the term, since the last pass of step 3 put all such terms in one class. Let each relation be empty. For each term $v$ of $S$, $v^{\mathfrak{B}} = [v]$, by induction on $v$, since the subterms of $v$ are in $S$. Each equation $t' = u'$ of $E$ has $t' \approx u'$ by step 2, so $\mathfrak{B} \models E$. If $E \vdash t = u$, then $\mathfrak{B} \models t = u$ by soundness, so $[t] = [u]$.
:::

So the classes of the output are the classes of $\sim_E$ restricted to $S$, and they give the part of the term model $\mathfrak{A}_E$ that the terms of depth at most $d$ name. The structure $\mathfrak{B}$ is a model of $E$ that refutes each equation that $E$ does not derive. The function `Structure` of the package builds it, and the tests check that it is a model of $E$. For $E = \{f^n(c) = c\}$ and $d = 3n$, the tests confirm the $n$ classes of $f^i(c)$ with $i$ modulo $n$. For $E = \{f^2(c) = c, f^3(c) = c\}$ they find one class, since $f(c) = f^3(c) = f(f^2(c))$ and $f^2(c) = c$ give $f(c) = c$.

::: check chk:henk-term-model
1. In @ex:henk-term-model, which class contains $f^{10}(c)$?
2. Let $T = \{c = d\}$ in the language $\{c, d, f\}$ with $f$ unary. How many elements does $\mathfrak{A}_T$ have? Give the classes.
3. In the proof of @prop:henk-closure-correct, why do we need the element $\star$? Find a term $f(v)$ with $v \in S$ and $f(v) \notin S$.
:::
