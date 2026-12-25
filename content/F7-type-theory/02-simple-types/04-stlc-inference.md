---
title: Type inference
---

This section asks, for a pure λ-term in the style of Curry, which types it has. It turns the question into a set of equations between types, solves them by Robinson's unification, and proves that a typable term has one type of which all its types are instances. The algorithm prints each equation and each step of the solution.

## Substitutions and instances

A substitution of types is a map $s$ from finitely many type variables to types. It acts on a type $A$ by putting $s(\alpha)$ for each variable $\alpha$ of $A$ in its domain, and it leaves the base types and the other variables as they are; $s(A)$ is the result. A type $A$ is an instance of a type $B$ if $A = s(B)$ for some substitution $s$. So $o \to (o \to o) \to o$ is an instance of $\alpha \to \beta \to \alpha$, with $s(\alpha) = o$ and $s(\beta) = o \to o$, and $\alpha \to \alpha$ is an instance of $\alpha \to \beta$, but not the other way round. If each of two types is an instance of the other, they differ only in the names of their variables.

Substitution keeps derivations: if $\Gamma \vdash M : A$, then $s(\Gamma) \vdash M : s(A)$, where $s(\Gamma)$ applies $s$ to each type in $\Gamma$. Applying $s$ to every type in the derivation gives the new derivation, since each rule stays a rule. So the types of a closed term are closed under instances, and the best answer to the question "which types does $M$ have?" is one type with all the others as instances.

::: definition def:stlc-unifier (Unifier and principal type)
1. A type equation is a pair of types, written $A = B$. A **unifier** of a finite set $E$ of type equations is a substitution $s$ with $s(A) = s(B)$ for each equation $A = B$ in $E$.
2. A unifier $\sigma$ of $E$ is most general if every unifier $s$ of $E$ factors through it: $s(A) = s(\sigma(A))$ for every type $A$.
3. A **principal type** of a closed pure term $M$ is a type $A$ with $\vdash M : A$ such that every type $B$ with $\vdash M : B$ is an instance of $A$.
:::

::: lean def:stlc-unifier
:::

The identity $\lambda x.x$ has the principal type $\alpha \to \alpha$: each of its types is $B \to B$ for some $B$, which is the instance $\alpha := B$. Two principal types of one term are instances of each other, so they differ only in the names of their variables, and we speak of the principal type.

In part 2 the condition says that $s = s \circ \sigma$, so $s$ first does what $\sigma$ does and then more. So $s(A)$ is an instance of $\sigma(A)$ for every $A$: the most general unifier makes the fewest choices.

## Type equations

To type a closed term $M$, give each bound variable of $M$ a new type variable, one for each $\lambda$, and give each application in $M$ a new type variable for its value. Then the rules of @def:stlc-typing say what the type of each subterm must be. The type $\tau(P)$ of a subterm $P$ is the variable of $x$ if $P$ is the variable $x$. It is $t_x \to \tau(Q)$ if $P = \lambda x.Q$ and $t_x$ is the variable of $x$, and it is the new variable $t_P$ if $P$ is an application $Q R$. Each application $Q R$ gives the equation
$$ \tau(Q) = \tau(R) \to t_{Q R}, $$
which says that $Q$ is a function that takes the type of $R$ to the type of $Q R$. The set $E(M)$ of these equations has one equation for each application in $M$.

The function `Equations` of the package computes $\tau(M)$ and $E(M)$ in one walk over the term.

For $S = \lambda x.\lambda y.\lambda z.x z(y z)$ the variables of $x$, $y$ and $z$ are $t_1$, $t_2$ and $t_3$, and the applications $x z$, $y z$ and $x z(y z)$ get $t_4$, $t_5$ and $t_6$. The three equations are
$$ t_1 = t_3 \to t_4, \qquad t_2 = t_3 \to t_5, \qquad t_4 = t_5 \to t_6, $$
and $\tau(S) = t_1 \to t_2 \to t_3 \to t_6$.

::: proposition prop:stlc-equations (Types are the solutions of the equations) {lean="none: the type equations are defined on named terms with distinct bound variables, and the proof of both parts is long"}
Let $M$ be a closed pure term whose bound variables are all different, and $\tau(M)$ and $E(M)$ as above.

1. If $s$ is a unifier of $E(M)$, then $\vdash M : s(\tau(M))$.
2. If $\vdash M : B$, then there is a unifier $s$ of $E(M)$ with $s(\tau(M)) = B$.
:::

::: proof
For a subterm $P$ of $M$, let $\Gamma_P$ be the context that gives each variable bound by a $\lambda$ above $P$ its type variable. Part 1 follows from the statement $s(\Gamma_P) \vdash P : s(\tau(P))$ for each subterm $P$, which is proved by induction on $P$. For a variable it is the rule var. For $P = \lambda x.Q$ it follows from the statement for $Q$, whose context is $\Gamma_P, x : t_x$, by ${\to}\mathrm{I}$. For $P = Q R$ the statements for $Q$ and $R$ give the types $s(\tau(Q))$ and $s(\tau(R))$, and since $s$ is a unifier, $s(\tau(Q)) = s(\tau(R)) \to s(t_P)$; so ${\to}\mathrm{E}$ applies. For $P = M$ the context is empty.

For part 2, take a derivation of $\vdash M : B$. Each subterm $P$ of $M$ is the term of exactly one judgement of the derivation, since the rules follow the tree of the term. Each $\lambda x$ of $M$ is taken apart by one rule ${\to}\mathrm{I}$, which gives $x$ a type. Let $s(t_x)$ be this type of $x$, and $s(t_P)$ the type of the judgement of the application $P$. By induction on $P$, the judgement of $P$ has the type $s(\tau(P))$; at the root this gives $s(\tau(M)) = B$. For an application $Q R$, the rule ${\to}\mathrm{E}$ gives $Q$ the type $s(\tau(R)) \to s(t_{Q R})$, which is also $s(\tau(Q))$, so $s$ satisfies the equation of $Q R$.
:::

So the types of $M$ are the values $s(\tau(M))$ of the unifiers of $E(M)$, and finding them is solving equations between trees.

## Unification

::: algorithm alg:stlc-infer (Type inference by unification)
Input: a closed pure term $M$. Output: the principal type of $M$, or the answer that $M$ has no type.

1. Rename the bound variables of $M$ so that they are all different. Compute $\tau(M)$ and the list $E = E(M)$, and let $\sigma$ be the empty substitution.
2. If $E$ is empty, stop: the output is $\sigma(\tau(M))$, with its variables renamed $\alpha, \beta, \gamma, \dots$ in the order in which they first occur.
3. Take the first equation $A = B$ off $E$.
4. If $A$ and $B$ are the same type, drop the equation.
5. Otherwise, if one side is a variable $\alpha$ and the other side is a type $C$: if $\alpha$ occurs in $C$, fail. If not, put $C$ for $\alpha$ in every equation of $E$ and in every type $\sigma(\beta)$, and add $\alpha \mapsto C$ to $\sigma$.
6. Otherwise, if $A = A_1 \to A_2$ and $B = B_1 \to B_2$, put the two equations $A_1 = B_1$ and $A_2 = B_2$ at the front of $E$.
7. Otherwise fail: the equation sets a base type equal to another base type or to an arrow.
8. Go to step 2.
:::

::: lean alg:stlc-infer
:::

Step 5 is the step that solves for a variable, and the test in it is the occurs check. The equation $t_1 = t_1 \to t_2$ of the term $\lambda x.x x$ fails there: no tree equals a tree that has it as a proper part. Steps 4 to 7 are the function `Unify`, which writes a line of its log at each step: "drop" for step 4, "put" for step 5, "split" for step 6 and "fail".

```go file=examples/F7/stlc/infer.go region=stlc-unify
// Unify solves the equations by Robinson's method and logs each step. It
// takes the first equation: if both sides are equal it drops it; if one side
// is a variable that does not occur in the other side, it puts the other
// side for the variable everywhere; if both sides are arrows it replaces the
// equation by the equations of the two halves; otherwise there is no
// solution.
func Unify(eqs []Equation, log *[]string) (Subst, error) {
    s := Subst{}
    todo := append([]Equation(nil), eqs...)
    for len(todo) > 0 {
        e := todo[0]
        todo = todo[1:]
        l, r := e.L, e.R
        switch {
        case TEqual(l, r):
            *log = append(*log, "drop "+e.String())
        case l.Kind == TVar || r.Kind == TVar:
            if l.Kind != TVar {
                l, r = r, l
            }
            if occurs(l.Name, r) {
                *log = append(*log, fmt.Sprintf("fail %s: %s occurs in %s", e, l, r))
                return nil, fmt.Errorf("no solution: %s occurs in %s", l, r)
            }
            *log = append(*log, fmt.Sprintf("put %s for %s", r, l))
            one := Subst{l.Name: r}
            for x, b := range s {
                s[x] = one.Apply(b)
            }
            s[l.Name] = r
            for k := range todo {
                todo[k] = Equation{one.Apply(todo[k].L), one.Apply(todo[k].R)}
            }
        case l.Kind == r.Kind && l.Kind != Base:
            *log = append(*log, "split "+e.String())
            todo = append([]Equation{{l.L, r.L}, {l.R, r.R}}, todo...)
        default:
            *log = append(*log, "fail "+e.String())
            return nil, fmt.Errorf("no solution: %s", e)
        }
    }
    return s, nil
}

```

::: proposition prop:stlc-unification (Robinson's unification) {lean="none: the proof of termination and of the most general unifier needs a long measure argument on the equations"}
Steps 3 to 8 of @alg:stlc-infer stop on every finite list $E$ of type equations. If they fail, $E$ has no unifier. If they stop with $E$ empty, the substitution $\sigma$ is a most general unifier of the list that they started with.
:::

::: proof
For termination, let $v$ be the number of different type variables in $E$ at the start of a round, the chosen equation included. Let $n$ be the number of symbols in $E$ at that time, with each atom and each arrow a symbol. Step 4 does not increase $v$ and lowers $n$. Step 5 lowers $v$. After it, $\alpha$ no longer occurs in $E$, since $C$ was put for each of its occurrences and $C$ does not contain $\alpha$, and the variables of $C$ were in $E$ before. Step 6 does not change $v$ and lowers $n$ by $2$, the two arrows of $A$ and $B$. So the pair $(v, n)$ goes down in the lexicographic order at each step that does not stop, and a strictly decreasing sequence of pairs of natural numbers in this order is finite.

For the rest, let $E_0$ be the starting list, and write $\bar{\sigma}$ for the set of equations $\alpha = \sigma(\alpha)$ with $\alpha$ in the domain of $\sigma$. The invariant is: a substitution $s$ is a unifier of $E_0$ exactly when it is a unifier of $E \cup \bar{\sigma}$, and no variable in the domain of $\sigma$ occurs in $E$ or in any type $\sigma(\beta)$. It holds at the start, when $E = E_0$ and $\sigma$ is empty. Step 4 removes an equation that every substitution satisfies. Step 6 replaces $A_1 \to A_2 = B_1 \to B_2$ by $A_1 = B_1$ and $A_2 = B_2$, and two arrow types are equal exactly when their two halves are. In step 5, a substitution $s$ with $s(\alpha) = s(C)$ gives $s(D) = s(D')$ for each type $D$ and the type $D'$ that comes from $D$ by putting $C$ for $\alpha$. So $s$ satisfies the old equations exactly when it satisfies $\alpha = C$ and the new ones. After step 5, $\alpha$ does not occur in $E$ or in the types of $\sigma$, and $C$ contains no variable of the domain of the old $\sigma$, since $C$ was in $E$. So the second half of the invariant holds again.

If step 5 fails, then $\alpha$ occurs in $C$ and $C \ne \alpha$, so for every $s$ the tree $s(C)$ has $s(\alpha)$ as a proper part, and $s(\alpha) \ne s(C)$. If step 7 fails, the equation is $o = o'$ for two different base types or $o = B_1 \to B_2$ or $B_1 \to B_2 = o$, and no substitution changes a base type. In both cases some equation of $E$ has no unifier, and by the invariant $E_0$ has none.

If the steps stop with $E$ empty, the invariant says that the unifiers of $E_0$ are the unifiers of $\bar{\sigma}$. The substitution $\sigma$ is one: $\sigma(\sigma(\alpha)) = \sigma(\alpha)$, since $\sigma(\alpha)$ contains no variable of the domain of $\sigma$. Every unifier $s$ satisfies $s(\alpha) = s(\sigma(\alpha))$ for $\alpha$ in the domain of $\sigma$, and for any other variable $\sigma(\alpha) = \alpha$. So $s(\sigma(A)) = s(A)$ for every type $A$, and $\sigma$ is most general.
:::

::: theorem thm:stlc-principal (Principal types) {lean="none: the proof needs the correctness of unification and of the type equations, which are not yet in Lean"}
A closed pure term $M$ is typable exactly when @alg:stlc-infer succeeds on it, and then the output is a principal type of $M$.
:::

::: proof
If the algorithm fails, then $E(M)$ has no unifier by @prop:stlc-unification, and $M$ has no type by part 2 of @prop:stlc-equations. If it succeeds, it ends with a most general unifier $\sigma$ of $E(M)$. By part 1 of @prop:stlc-equations, $\vdash M : \sigma(\tau(M))$, and the renaming of the variables in step 2 keeps this, since a renaming is a substitution. If $\vdash M : B$, then part 2 gives a unifier $s$ with $s(\tau(M)) = B$. Since $\sigma$ is most general, $B = s(\tau(M)) = s(\sigma(\tau(M)))$, which is an instance of $\sigma(\tau(M))$.
:::

## Runs

The report of the package prints the equations, the log of unification and the type. @fig:stlc-unification sets out the run on $S$.

::: figure fig:stlc-unification {fig=f7-stlc-unification width=1.0}
Type inference for $S = \lambda x.\lambda y.\lambda z.x z(y z)$. Left, the tree of $S$ with the type variable of each bound variable and of each application. Middle, the three equations, one for each application. Right, the three steps of unification, each of which puts a type for a variable, and the principal type that results after the variables are renamed.
:::

`ExampleReport` runs the inference on seven terms; its output begins

```text
λx.x
  type α → α
λx.λy.x
  type α → β → α
λx.λy.λz.xz(yz)
  equation t1 = t3 → t4
  equation t2 = t3 → t5
  equation t4 = t5 → t6
  put t3 → t4 for t1
  put t3 → t5 for t2
  put t5 → t6 for t4
  type (α → β → γ) → (α → β) → α → γ
```

$I$ and $K$ have no applications, so they have no equations, and their types are $\tau$ itself. For $S$ the three steps solve for $t_1$, $t_2$ and $t_4$ in turn, and $\sigma(\tau(S))$ is $(t_3 \to t_5 \to t_6) \to (t_3 \to t_5) \to t_3 \to t_6$, which the renaming prints with $\alpha$, $\beta$, $\gamma$. This is the shape of the axiom H2 of the Hilbert system of F2, $(\varphi \to (\psi \to \chi)) \to ((\varphi \to \psi) \to (\varphi \to \chi))$, and the type $\alpha \to \beta \to \alpha$ of $K$ has the shape of its axiom H1, $\varphi \to (\psi \to \varphi)$, as Curry saw in 1934 [@curry1934]. On $\lambda f.\lambda x.f(f x)$ the two equations are $t_1 = t_2 \to t_3$ and $t_1 = t_3 \to t_4$. After $t_1$ is solved, the second becomes $t_2 \to t_3 = t_3 \to t_4$, and the split forces $t_2 = t_3 = t_4$: a function that is applied to its own value must have the same type for its argument and its value. On $\lambda x.x x$ the one equation $t_1 = t_1 \to t_2$ fails at the occurs check. The run on $S K K$ has $5$ equations and $15$ steps and ends with $\alpha \to \alpha$, the type of the identity, the function that $S K K$ computes (@exr:stlc-skk).

The principal type of the erasure of a Church-style term tells which Church-style types are possible: if $\vdash M : A$ in the style of Church, then $A$ is an instance of the principal type of $|M|$. The test `TestChurchCurry` checks this on four terms, with a function `Instance` that matches a type against another.

## Let and Lean

The term $(\lambda i.i\,i)(\lambda x.x)$ has no type, since $i\,i$ has none, though its reduct $\lambda x.x$ has one. A program often wants to name a function and use it at two types, as $i$ is used here. Milner's language ML adds a form $\operatorname{let} x = N \operatorname{in} M$, which is typed as if each $x$ in $M$ were a copy of $N$. The principal type of $N$ is computed first, its type variables are made general, and each occurrence of $x$ in $M$ gets its own instance [@milner1978]. Then $\operatorname{let} i = \lambda x.x \operatorname{in} i\,i$ has the type $\alpha \to \alpha$. Milner proved that a typed ML program does not go wrong as it runs, and gave the algorithm W, which extends @alg:stlc-infer to $\operatorname{let}$. Damas and Milner proved in 1982 that W still finds principal types [@damasmilner1982]. This is the type inference of ML, OCaml and Haskell. @exr:stlc-milner works through it.

Lean does not infer principal types. It is in the style of Church. When a binder has no type, the elaborator solves for the missing type from the rest of the term, by unification as in step 5. The elaborator is the part of Lean that F4 describes under [[elaboration|elaboration]]. It does not make the remaining variables general. So `#check fun f x => f (f x)` is an error, with the message that a function is expected at `f`: nothing fixes the type of `f`, and Lean does not make it a type variable. A polymorphic function must take its type as an argument, as Chapter 5 explains.

```lean
example : (Nat → Nat) → Nat → Nat := fun f x => f (f x)
def twice {α : Type} (f : α → α) (x : α) : α := f (f x)
#check @twice
```

The first line checks: the elaborator gets the types of `f` and `x` from the expected type. The second gives the type variable as an implicit argument, and `#check @twice` prints `@twice : {α : Type} → (α → α) → α → α`, the principal type of $\lambda f.\lambda x.f(f x)$ with $\alpha$ as a parameter.

::: check chk:stlc-inference
1. Write the equations of $\lambda x.\lambda y.y x$, solve them, and give its principal type.
2. Is $o \to o \to o$ an instance of $\alpha \to \beta \to \alpha$? Is $(o \to o) \to o \to o$? Is $\alpha \to \alpha$ an instance of $\alpha \to \beta \to \alpha$?
3. Which step of @alg:stlc-infer fails on $\lambda x.\lambda y.x y(y x)$?
:::
