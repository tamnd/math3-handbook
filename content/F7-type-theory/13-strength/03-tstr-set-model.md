---
title: "Set models"
---

The second method of @sec:tstr-ways interprets types as sets. This section proves such a model sound, checks the axioms of Lean in it, and computes it over a finite set.

## Types as sets

::: definition def:tstr-set-model (Set model)
A **set model** of a type theory gives each context $\Gamma$ a set $[\![\Gamma]\!]$ of environments, each type $A$ in $\Gamma$ a set $[\![A]\!]\gamma$ for each $\gamma \in [\![\Gamma]\!]$, and each term $\Gamma \vdash t : A$ a member $[\![t]\!]\gamma \in [\![A]\!]\gamma$. Definitionally equal terms must have equal values. The Π-types, λ and application are read as
$$ [\![\Pi x{:}A.B]\!]\gamma = \prod_{a \in [\![A]\!]\gamma} [\![B]\!](\gamma, a) , \qquad [\![\lambda x{:}A.\,t]\!]\gamma = \bigl( a \mapsto [\![t]\!](\gamma, a) \bigr) , \qquad [\![f\,u]\!]\gamma = [\![f]\!]\gamma\,\bigl([\![u]\!]\gamma\bigr) , $$ {#eq:tstr-pi}
where the product is the set of all functions $g$ on $[\![A]\!]\gamma$ with $g(a) \in [\![B]\!](\gamma, a)$ for each $a$.
:::

::: lean def:tstr-set-model
:::

In the set model of Lean, `Nat` is the set $\mathbb{N}$ and $\bot$ is $\emptyset$. A proposition is a set with at most one member, so `Prop` is the set $\{\emptyset, \{\emptyset\}\}$ of the two truth values, and each proof has the value $\emptyset$. All proofs of one proposition have the same value, which validates proof irrelevance (@prop:univ-irrelevance). A Π-type whose codomain is a proposition is also a proposition, but the product of @eq:tstr-pi is a set of functions, not a truth value. So Carneiro reads it as $\{\emptyset\}$ if each $[\![B]\!](\gamma, a)$ is not empty and as $\emptyset$ otherwise, and gives each λ into a proposition and each application of a proof the value $\emptyset$ [@carneiro2019]. `Type u` is the stage $V_{\kappa_u}$ of the cumulative hierarchy at an inaccessible cardinal, as in @sec:univ-sizes. @fig:tstr-set-model shows the reading of a Π-type.

::: figure fig:tstr-set-model {fig=f7-tstr-set-model width=1.0}
A dependent type in the set model. The type $A$ is a set of three members, and over each member $a$ stands the set $B(a)$. A member of $\Pi x{:}A.B$ is a function that picks one point $g(a)$ in each set $B(a)$, drawn as a path through the columns. Here $|\Pi x{:}A.B| = 2 \cdot 3 \cdot 2 = 12$.
:::

## Soundness for simple types

For the simply typed calculus, the model needs one set $X$ for the base type $o$. Then $[\![o]\!] = X$, and $[\![A \to B]\!]$ is the set of all functions from $[\![A]\!]$ to $[\![B]\!]$. An environment $\rho$ for $\Gamma$ gives each variable $x : A$ of $\Gamma$ a member $\rho(x) \in [\![A]\!]$. The value of a term is
$$ [\![x]\!]\rho = \rho(x) , \qquad [\![\lambda x{:}A.\,M]\!]\rho = \bigl( a \mapsto [\![M]\!]\rho[x \mapsto a] \bigr) , \qquad [\![M\,N]\!]\rho = [\![M]\!]\rho\,\bigl([\![N]\!]\rho\bigr) . $$ {#eq:tstr-stlc-value}

::: theorem thm:tstr-set-model (Soundness of the set model)
Let $X$ be a set, and let $\rho$ be an environment for $\Gamma$. In the → fragment of the simply typed calculus:

1. if $\Gamma \vdash M : A$, then $[\![M]\!]\rho \in [\![A]\!]$;
2. if $\Gamma \vdash M : A$ and $M =_{\beta\eta} N$, then $[\![M]\!]\rho = [\![N]\!]\rho$.
:::

::: proof
Part 1 is by induction on the derivation. A variable has the value $\rho(x) \in [\![A]\!]$. For $\lambda x{:}A.M$ of type $A \to B$, the induction hypothesis gives $[\![M]\!]\rho[x \mapsto a] \in [\![B]\!]$ for each $a \in [\![A]\!]$, so the value is a function from $[\![A]\!]$ to $[\![B]\!]$. For $M\,N$, a function in $[\![A \to B]\!]$ applied to a member of $[\![A]\!]$ is a member of $[\![B]\!]$.

For part 2, we first prove the substitution lemma $[\![M[x := N]]\!]\rho = [\![M]\!]\rho[x \mapsto [\![N]\!]\rho]$, by induction on $M$. For the variable $x$, both sides are $[\![N]\!]\rho$, and for another variable both are $\rho(y)$. For an application, both sides are the application of the values of the parts, by the induction hypothesis. For $\lambda y{:}B.M_1$ with $y$ fresh, both sides are the function that sends $b$ to $[\![M_1]\!]\rho[x \mapsto [\![N]\!]\rho][y \mapsto b]$. The two functions agree at each $b$, so they are equal sets.

A β-step at the root is then $[\![(\lambda x{:}A.M)\,N]\!]\rho = [\![M]\!]\rho[x \mapsto [\![N]\!]\rho] = [\![M[x := N]]\!]\rho$. An η-step at the root is $[\![\lambda x{:}A.\,M\,x]\!]\rho = (a \mapsto [\![M]\!]\rho\,(a)) = [\![M]\!]\rho$, since $x$ is not free in $M$. A step inside a term changes one part, and that part keeps its value by induction on the position of the step, with the root cases as the base. The value of the whole term is computed from the values of its parts, and a step under a λ changes the function at each argument by the same equation. So each step keeps the value, and so does $=_{\beta\eta}$, which is a chain of steps in both directions.
:::

::: lean thm:tstr-set-model
:::

So with $X = \emptyset$, the → fragment with a base type $o$ has no closed term of type $o$, since its value would be a member of $\emptyset$. With a nonempty $X$, terms with different values are not βη-equal. @exr:tstr-set-model-sums adds products and sums.

## The axioms in the set model

::: proposition prop:tstr-axioms-sound (The axioms of Lean hold in the set model) {lean="none: the set model of Lean is not defined in Lean"}
In the set model of Lean, the types of `propext`, `Classical.choice` and `Quot.sound` have members. So Lean with the three axioms is consistent if the set model exists.
:::

::: proof
The type `a = b` has a member exactly when $[\![a]\!] = [\![b]\!]$. The type of `propext : (a ↔ b) → a = b` is a Π-type into a proposition. By the reading above, $[\![a \leftrightarrow b]\!]$ is not empty exactly when $[\![a]\!]$ and $[\![b]\!]$ are both empty or both not empty. Each of them is $\emptyset$ or $\{\emptyset\}$, so then they are equal, and $[\![a = b]\!] = \{\emptyset\}$. So the type of `propext` has the value $\{\emptyset\}$, with the member $\emptyset$.

For `Classical.choice : Nonempty α → α`, the set $[\![\mathrm{Nonempty}\,\alpha]\!]$ is $\{\emptyset\}$ exactly when $[\![\alpha]\!]$ is not empty. The universe $V_{\kappa_u}$ is a set, so by the axiom of choice of ZFC it has a function $F$ that picks a member $F(A) \in A$ of each nonempty $A \in V_{\kappa_u}$. Read `Classical.choice` as the function that sends $A$ and the proof $\emptyset$ to $F(A)$. For `Quot.sound`, read `Quot r` as the set of the classes of the least equivalence relation that contains $r$, as in @thm:lkern-quot-sound. If $r\,a\,b$ holds, $a$ and $b$ have one class, which is what `Quot.sound` says.

A closed term of $\bot$ that uses the three axioms would have a value in $[\![\bot]\!] = \emptyset$.
:::

## A finite model

With a finite set $X$, the model of the simply typed calculus is finite, and a program can compute it. If $|X| = k$, then $|[\![o]\!]| = k$ and $|[\![A \to B]\!]| = |[\![B]\!]|^{|[\![A]\!]|}$. Over two elements, $o \to o$ has $2^2 = 4$ members and $(o \to o) \to o \to o$ has $4^4 = 256$. @fig:tstr-finite shows the four functions.

::: figure fig:tstr-finite {fig=f7-tstr-finite width=1.0}
The model over $X = \{0, 1\}$. Left, the four members of $o \to o$: the two constants, the identity and the swap, each drawn as arrows from $X$ to $X$. Right, the values of the numerals $0$ to $5$ at each of the four functions. The rows of $1$, $3$ and $5$ are equal and have one shade, and the rows of $2$ and $4$ are equal and have another.
:::

::: algorithm alg:tstr-finite-model (The finite set model) {lean="none: the algorithm needs a normalizer for the terms of the arrow fragment and a test of equal values, which are not yet in Lean"}
Input: a number $k \ge 1$, a context $\Gamma$ and a term $\Gamma \vdash M : A$ of the → fragment. Output: the normal form of $M$, and a check that $M$ and its normal form have the same value.

1. List the members of each type: $X = \{0, \ldots, k - 1\}$ for $o$, and for $A \to B$ every table of values from the list of $A$ to the list of $B$.
2. Compute the value of $M$ by @eq:tstr-stlc-value, with a function of Go for each λ.
3. Normalize $M$ with the procedure of Chapter 2 (@thm:stlc-weak-normalization).
4. For each environment $\rho$ of $\Gamma$, compare the values of $M$ and of its normal form. Two functions are equal when they agree at each member of the list of their domain.
:::

```go file=examples/F7/tstr/model.go region=tstr-eval
// Eval gives the value of a term of the → fragment. The list env holds the
// values of the bound variables, the innermost last, and rho holds the
// values of the free variables.
func (s Model) Eval(m *stlc.Tm, env []Value, rho map[string]Value) Value {
    switch m.Kind {
    case ulc.Var:
        return env[len(env)-1-m.Index]
    case ulc.Free:
        return rho[m.Name]
    case ulc.Lam:
        return Fun(func(x Value) Value {
            return s.Eval(m.Body, append(env[:len(env):len(env)], x), rho)
        })
    }
    return s.Eval(m.Fun, env, rho).(Fun)(s.Eval(m.Arg, env, rho))
}
```

On the terms of Chapter 2, `tstr -k 2 -sound` prints the type, the number of steps of the normalization, and the normal form. Each term passed the check of step 4.

```text
I         o → o               0 steps  λx.x
K         o → o → o           0 steps  λx.λy.x
S K I     o → o               5 steps  λz.z
twice f   o → o               1 step   λx.f(fx)
2         (o → o) → o → o     0 steps  λf.λx.f(fx)
add 2 1   (o → o) → o → o     6 steps  λf.λx.f(f(fx))
mult 2 2  (o → o) → o → o     6 steps  λf.λx.f(f(f(fx)))
2 2       (o → o) → o → o     5 steps  λx.λx'.x(x(x(xx')))
2 2 2     (o → o) → o → o    24 steps  λx.λx'.x(x(x(x(x(x(x(x(x(x(x(x(x(x(x(xx')))))))))))))))
```

The model is sound, but a finite model does not separate all normal forms. The numeral $\overline{n}$ of Chapter 2 has the value $f \mapsto f^n$. The command `tstr -k 2 -table 5` prints $f^n$ for each $f$ of $o \to o$, written as the list $f(0)\,f(1)$:

```text
     00 10 01 11
  0  01 01 01 01
  1  00 10 01 11
  2  00 01 01 11
  3  00 10 01 11
  4  00 01 01 11
  5  00 10 01 11
```

The rows of $1$, $3$ and $5$ are equal, and so are the rows of $2$ and $4$. So $\overline{2}$ and $2\,2\,2$ have the same value, although their normal forms $\overline{2}$ and $\overline{16}$ differ.

::: proposition prop:tstr-finite-model (Numerals in a finite model)
Let $|X| = k$ and $m < n$. The numerals $\overline{m}$ and $\overline{n}$ have the same value in the model over $X$ if and only if $m \ge k - 1$ and each of $1, \ldots, k$ divides $n - m$.
:::

::: proof
Let $f : X \to X$ and $x \in X$. The sequence $x, f(x), f^2(x), \ldots$ enters a cycle of some length $d \le k$ after at most $k - d \le k - 1$ steps. If $m \ge k - 1$ and $d$ divides $n - m$, then $f^m(x)$ is on the cycle, and $f^n(x) = f^{n-m}(f^m(x)) = f^m(x)$. So $f^m = f^n$ for each $f$.

Conversely, let $X = \{0, \ldots, k - 1\}$. If $m < k - 1$, take $f(x) = \min(x + 1, k - 1)$. Then $f^m(0) = m$ and $f^n(0) = \min(n, k - 1) \ne m$. If some $d \le k$ does not divide $n - m$, take $f$ that moves $0, 1, \ldots, d - 1$ around a cycle and fixes the other points. Then $f^m(0) \ne f^n(0)$.
:::

::: lean prop:tstr-finite-model
:::

At $k = 3$ the rule separates $\overline{2}$ and $\overline{4}$, by the cycle $0 \mapsto 1 \mapsto 2 \mapsto 0$. Over an infinite set the model separates all numerals (@exr:tstr-infinite-faithful).

::: check chk:tstr-set-model
1. Why does $[\![\mathrm{Prop}]\!] = \{\emptyset, \{\emptyset\}\}$ make all proofs of a proposition equal in the model?
2. By @prop:tstr-finite-model, which is the least $n > 0$ such that $\overline{0}$ and $\overline{n}$ have the same value over a set of one element?
:::
