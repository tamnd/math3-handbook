---
title: Inhabitation
---

By @thm:cuho-curry-howard, a formula is derivable in intuitionistic logic if and only if, as a type, it has a closed term. This section asks the second question directly: given a type, find a closed term or show that there is none. For the formulas without $\vee$ a search through normal terms answers it, and the search tree that fails explains why a formula such as Peirce's law has no proof.

## The problem

A type $A$ is *inhabited* if there is a closed term $M$ with $\vdash M : A$, and $M$ is an inhabitant of $A$. The **inhabitation problem** asks, for a given type, whether it is inhabited. It is the type checking problem of Chapter 2 turned round: there the term is given and the type is sought, and here the type is given and a term is sought. Under the correspondence it is the problem of deciding $\vdash_{\mathrm{i}} A$, the provability problem of intuitionistic logic.

The search has two facts to work with. By @thm:cuho-normalization, if $A$ is inhabited then it has a normal inhabitant, so the search can look at normal terms only. And by @thm:cuho-subformula, all the types in a normal inhabitant of $A$ are subformulas of $A$, so the search sees only the finitely many formulas of $\operatorname{Sub}(A)$. In this section the formulas have no $\vee$; @sec:cuho-kripke deals with all formulas.

## Goals and the search

The search works on goals. A *goal* $\Gamma \vdash A$ is a set $\Gamma$ of formulas and a formula $A$, and it asks for a term of $A$ in a context with one variable for each formula of $\Gamma$. Only the set of formulas matters: two variables of the same formula can be used in the same places.

The shape of a normal term (@lem:cuho-normal-shape) says how a goal can be met. If $A = B \to C$, the term can be taken to be $\lambda x{:}B.N$, and the goal becomes $\Gamma, B \vdash C$. If $A = B \wedge C$, the term can be taken to be a pair, and there are two goals $\Gamma \vdash B$ and $\Gamma \vdash C$. If $A$ is a variable or $\bot$, the term is a spine $x\,E_1 \cdots E_k$, or the abort of a spine of $\bot$. The head $x$ has a type $H$ in $\Gamma$, and the eliminations $E_1, \dots, E_k$ follow a *path* in $H$: at an implication $D \to D'$ the path goes to $D'$ and asks for an argument of $D$, and at a conjunction $D \wedge D'$ it goes to $D$ by $\operatorname{fst}$ or to $D'$ by $\operatorname{snd}$. The path must end at $A$ itself, or at $\bot$ if $A$ is not $\bot$. The arguments become new goals with the same $\Gamma$.

That the term can be "taken to be" a $\lambda$ or a pair when $A$ is an implication or a conjunction is a claim, since a normal term of $B \to C$ can also be a spine. The proof of @thm:cuho-inhabitation-decidable below shows that nothing is lost.

::: algorithm alg:cuho-inhabit (Search for an inhabitant)
Input: a formula $A$ without $\vee$. Output: a closed normal term of $A$, or the answer that there is none, and the search tree.

1. Search the goal $\vdash A$ with the empty list of goals above it. To search a goal $\Gamma \vdash A$:
2. If the goal is in the list of the goals above it, fail.
3. If $A = B \to C$, search $\Gamma, B \vdash C$ with a new variable $x$ for $B$; if it gives $N$, return $\lambda x{:}B.N$.
4. If $A = B \wedge C$, search $\Gamma \vdash B$ and $\Gamma \vdash C$; if they give $N_1$ and $N_2$, return $\langle N_1, N_2 \rangle$.
5. If $A$ is a variable or $\bot$: for each variable $x$ of $\Gamma$, the latest first, and each path in its type that ends at $A$, or at $\bot$ when $A \neq \bot$, search the goals $\Gamma \vdash D$ of the arguments of the path. If all of them give terms, return the spine, with an abort around it if the path ends at $\bot \neq A$.
6. If no case gives a term, fail.

In steps 3 to 5, the goal $\Gamma \vdash A$ is added to the list of the goals above for the searches it starts.
:::

```go file=examples/F7/cuho/inhabit.go region=cuho-inhabit
// Inhabit searches for a closed term of the type a, a formula built with →, ∧ and ⊥. It gives the term, or nil if
// there is none, and the search tree. A goal Γ ⊢ A → B becomes Γ, x : A ⊢ B, and Γ ⊢ A ∧ B becomes two goals. For
// a goal Γ ⊢ p with p a variable or ⊥, each y : H of Γ is tried with each way of eliminating H down to p, or down
// to ⊥ followed by abort, the latest y first, and the arguments become goals in the same Γ. A goal that is already
// on the path from the root fails.
func Inhabit(a *Prop) (*Term, *Node, error) {
    for _, b := range Subformulas(a) {
        if b.Kind == Or {
            return nil, nil, fmt.Errorf("the search is for formulas without ∨")
        }
    }
    onPath := map[string]bool{}
    var search func(g Context, a *Prop) (*Term, *Node)
    search = func(g Context, a *Prop) (*Term, *Node) {
        k := key(g, a)
        n := &Node{Goal: k}
        if onPath[k] {
            n.Note = "repeats a goal above: fail"
            return nil, n
        }
        onPath[k] = true
        defer delete(onPath, k)
        switch a.Kind {
        case Imp:
            x := fmt.Sprintf("x%d", len(g)+1)
            m, kid := search(g.extend(x, a.A), a.B)
            n.Kids = []*Node{kid}
            if m == nil {
                n.Note = "λ" + x + ": fail"
                return nil, n
            }
            n.Note = "λ" + x
            return La(x, a.A, m), n
        case And:
            m1, k1 := search(g, a.A)
            n.Kids = []*Node{k1}
            if m1 == nil {
                n.Note = "pair: fail"
                return nil, n
            }
            m2, k2 := search(g, a.B)
            n.Kids = append(n.Kids, k2)
            if m2 == nil {
                n.Note = "pair: fail"
                return nil, n
            }
            n.Note = "pair"
            return &Term{Kind: Pair, M: m1, N: m2}, n
        }
        var tried []string
        for i := len(g) - 1; i >= 0; i-- {
            b := g[i]
            for _, q := range paths(b.Type) {
                abort := false
                switch {
                case Equal(q.target, a):
                case q.target.Kind == Bot && a.Kind != Bot:
                    abort = true
                default:
                    continue
                }
                m := Va(b.Name)
                ok := true
                for _, s := range q.steps {
                    switch s.kind {
                    case "fst":
                        m = &Term{Kind: Fst, M: m}
                    case "snd":
                        m = &Term{Kind: Snd, M: m}
                    default:
                        arg, kid := search(g, s.arg)
                        n.Kids = append(n.Kids, kid)
                        if arg == nil {
                            ok = false
                        } else {
                            m = Ap(m, arg)
                        }
                    }
                    if !ok {
                        break
                    }
                }
                if abort {
                    m = &Term{Kind: Abort, T: a, M: m}
                }
                tried = append(tried, b.Name)
                if ok {
                    n.Note = "try " + strings.Join(tried, ", then ") + ": " + m.String()
                    return m, n
                }
            }
        }
        if len(tried) == 0 {
            n.Note = "no hypothesis ends in " + a.String() + ": fail"
        } else {
            n.Note = "try " + strings.Join(tried, ", then ") + ": fail"
        }
        return nil, n
    }
    m, root := search(nil, a)
    return m, root, nil
}
```

The function `key` writes a goal with its formulas sorted, so that two contexts with the same set of formulas give the same goal, and `paths` lists the paths in a type. `ExampleInhabit` prints the search tree of the syllogism, with the goal and the note of each node:

```text
⊢ (p → q) → (q → r) → p → r   λx1
  p → q ⊢ (q → r) → p → r   λx2
    p → q, q → r ⊢ p → r   λx3
      p, p → q, q → r ⊢ r   try x2: x2 (x1 x3)
        p, p → q, q → r ⊢ q   try x1: x1 x3
          p, p → q, q → r ⊢ p   try x3: x3
term: λx1:p → q.λx2:q → r.λx3:p.x2 (x1 x3)
```

The first three steps introduce $\lambda$s until the goal is the variable $r$. Then the only formula that ends in $r$ is $q \to r$, so the term is $x_2$ applied to an argument of $q$, and the same reasoning gives $x_1 x_3$ for $q$. This is the term that @fig:cuho-opening drew. On $p \to p \to p$ the search returns $\lambda x_1{:}p.\lambda x_2{:}p.x_2$, since it tries the latest variable first; $\lambda x_1{:}p.\lambda x_2{:}p.x_1$ is the other normal inhabitant. A goal can repeat. On $\neg\neg\neg p \to \neg p$ the tree reaches the goal $p, \neg p, \neg\neg\neg p \vdash p$ and tries $x_3 : \neg p$ first, since $p \to \bot$ ends at $\bot$ and an abort would give $p$; but the argument of $x_3$ is the same goal again, and that branch fails before the search uses $x_2 : p$.

## Peirce's law

F2 proved with a table of three truth values that Peirce's law $((p \to q) \to p) \to p$ has no intuitionistic derivation (@prop:psc-peirce-not-intuitionistic). The table shows that a derivation does not exist, but not why. The search tree shows why:

```text
⊢ ((p → q) → p) → p   λx1: fail
  (p → q) → p ⊢ p   try x1: fail
    (p → q) → p ⊢ p → q   λx2: fail
      (p → q) → p, p ⊢ q   no hypothesis ends in q: fail
```

@fig:cuho-search draws this tree beside the tree of the syllogism. In the tree of the syllogism each goal has one way to succeed; in the tree of Peirce's law the only way at each goal leads to a goal that no hypothesis can meet.

::: figure fig:cuho-search {fig=f7-cuho-search width=1.0}
Two search trees of @alg:cuho-inhabit, with the root at the top. Each node is a goal $\Gamma \vdash A$, and each edge is marked with what the search does: a $\lambda$ for an implication, or the variable at the head of a spine. Left: the syllogism $(p \to q) \to (q \to r) \to p \to r$, where every goal is met and the term $\lambda x_1.\lambda x_2.\lambda x_3.x_2(x_1 x_3)$ can be read off the edges. Right: Peirce's law $((p \to q) \to p) \to p$, where the leaf goal $(p \to q) \to p, p \vdash q$ fails, since no hypothesis ends in $q$, and the failure goes back to the root.
:::

::: proposition prop:cuho-peirce (Peirce's law is not inhabited)
The type $((p \to q) \to p) \to p$ has no closed term. So $\nvdash_{\mathrm{i}} ((p \to q) \to p) \to p$.
:::

::: proof
Suppose it has a closed term. By @thm:cuho-normalization it has a closed normal term $N$, and by @lem:cuho-normal-shape $N$ is an introduction, since a closed term is not a spine, an abort or a case. So $N = \lambda x{:}(p \to q) \to p.N_1$ with $x : (p \to q) \to p \vdash N_1 : p$. The term $N_1$ is not an introduction, since $p$ is a variable, and it is not a case, since there is no $\vee$. A spine in this context has the head $x$, and its type is $(p \to q) \to p$ or $p$; none ends at $\bot$, so $N_1$ is not an abort, and $N_1 = x\,M$ with $x : (p \to q) \to p \vdash M : p \to q$. A spine in this context does not have the type $p \to q$, and $M$ is not an abort, since no spine type ends at $\bot$, nor a case, since there is no $\vee$; so $M$ is an introduction, $M = \lambda y{:}p.M_1$ with $x : (p \to q) \to p, y : p \vdash M_1 : q$. Now $M_1$ is not an introduction, since $q$ is a variable, and it is not a spine or an abort of a spine, since the types of the spines with the heads $x$ and $y$ are $(p \to q) \to p$, $p$ and $p$, none of which is $q$ or $\bot$. This is a contradiction.
:::

The proof follows the tree: to prove $p$, the only way is to use $(p \to q) \to p$, which asks for $p \to q$; to prove that, we may assume $p$, but nothing then gives $q$. The classical proof uses the excluded middle at this place: if $p$ holds we are done, and if $\neg p$ holds then $p \to q$ holds and the hypothesis gives $p$.

## Decidability

::: theorem thm:cuho-inhabitation-decidable (Inhabitation is decidable)
For each formula $A$ without $\vee$, @alg:cuho-inhabit stops, and it returns a closed term of $A$ if and only if $A$ is inhabited. So the provability of formulas without $\vee$ in intuitionistic propositional logic is decidable.
:::

::: proof
The search stops. Each goal $\Gamma \vdash B$ in the tree has $B$ and the formulas of $\Gamma$ in $\operatorname{Sub}(A)$: this holds at the root, and steps 3 to 5 only make goals from parts of $B$ and of the formulas of $\Gamma$. Along a branch the set $\Gamma$ only grows, since step 3 adds a formula and steps 4 and 5 keep $\Gamma$, so it changes at most $s$ times, where $s$ is the number of formulas in $\operatorname{Sub}(A)$. While $\Gamma$ stays the same, the goals on the branch differ by step 2, so there are at most $s$ of them. So each branch has at most $s(s + 1)$ nodes, and each node has finitely many children. So the tree is finite.

The search is sound: each step returns a term of the goal by the typing rules, so a term that it returns is a closed term of $A$.

The search is complete. Call a *search tree* for a goal a finite tree of goals that follows steps 3 to 5 and succeeds at each node, without the test of step 2. We show three things.

(a) If $\Gamma \vdash N : B$ with $N$ normal, then the goal $\Gamma \vdash B$ has a search tree. The difficulty is a normal term of an implication or a conjunction that is a spine, since step 5 makes spines only for variables and $\bot$. We first show: if a formula $H$ of $\Gamma$ has a path to $B$ whose argument goals have search trees, then $\Gamma \vdash B$ has a search tree, and if the path ends at $\bot$, then so has $\Gamma \vdash C$ for each $C$. The proof is by induction on $B$, or on $C$. If $B$ is a variable or $\bot$, step 5 uses the path. If $B = D \to D'$, step 3 gives the goal $\Gamma, D \vdash D'$; the path extended by an argument of $D$ goes from $H$ to $D'$, the goal $\Gamma, D \vdash D$ of the new argument has a search tree by the claim for the shorter formula $D$ with the empty path from $D$, and the old argument goals have the same trees with $D$ added to each context. The claim for $D'$ then gives a tree. If $B = D \wedge D'$, step 4 and the paths extended by $\operatorname{fst}$ and $\operatorname{snd}$ give it in the same way, and the case of $C$ is the same. With this claim, (a) follows by induction on $N$, using the forms of @lem:cuho-normal-shape without the case.

(b) If a goal has a search tree, it has one in which no goal repeats on a branch. If a goal $G$ appears at a node $u$ and again at a node $v$ below $u$, put the subtree at $v$ in place of the subtree at $u$. It is a search tree for $G$ at the place of $u$, since a search tree depends only on the goals, and the tree has fewer nodes. Repeat until no goal repeats.

(c) If a goal $G$ has a search tree in which no goal repeats on a branch and no goal is in a list $L$, then the search of $G$ with the list $L$ above it returns a term. This is by induction on the height of the tree. The root of the tree uses some case of steps 3 to 5 with some subgoals, and each subgoal has a subtree with the same property for the list $L$ with $G$ added. The search tries the cases in some order. If it reaches the case that the tree uses, it searches the same subgoals with the same list, and by the induction hypothesis they all return terms. So the search returns a term, at that case or at an earlier one.

If $A$ is inhabited, then it has a normal closed term by @thm:cuho-normalization, the goal $\vdash A$ has a search tree by (a), and one without repeated goals by (b). By (c) with the empty list, the search returns a term.
:::

A branch is short, but the tree can be wide: a node can try many variables and paths, each with its own subtree, and the time of the search can grow exponentially with $A$. Statman proved that no method does much better, unless a well-known open question of complexity theory has an unexpected answer.

::: theorem thm:cuho-statman (Statman)
The inhabitation problem for the simply typed λ-calculus with $\to$ only, and so the provability problem of the implicational fragment of intuitionistic propositional logic, is PSPACE-complete [@statman1979].
:::

PSPACE is the class of problems that a machine can decide with an amount of memory that is bounded by a polynomial in the size of the input. The search of @alg:cuho-inhabit is in this class if it keeps only the current branch, of at most $s(s + 1)$ goals, and forgets each subtree when it has searched it. The program of the package keeps the whole tree so that it can print it, so it uses more memory. Statman's proof of the lower bound codes the truth of quantified Boolean formulas, a standard PSPACE-complete problem, into the inhabitation of implicational types. We do not prove it; @exr:cuho-statman1979 gives a simpler reduction of the same kind.

The program on twenty formulas, `cuho -twenty`, prints a term for each formula with an inhabitant and a countermodel of @sec:cuho-kripke for each without. Fifteen of the twenty are inhabited. The five others are Peirce's law, $\neg\neg p \to p$, $(\neg q \to \neg p) \to p \to q$, $(\neg p \to p) \to p$ and $((p \to q) \to q) \to (q \to p) \to p$, all of them classical tautologies.

::: check chk:cuho-inhabitation
1. Run the search by hand on $(p \to q \to r) \to q \to p \to r$ and give the term.
2. Which formulas end the paths of $p \wedge (q \to r)$, and which arguments does each path ask for?
3. Why does the goal $(p \to q) \to p, p \vdash q$ fail in the tree of Peirce's law?
:::
