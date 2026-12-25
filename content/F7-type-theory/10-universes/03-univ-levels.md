---
title: "Level expressions"
---

A declaration such as `List` should work in every universe at once. Lean gives it a level variable, `List.{u} : Type u → Type u`, and computes the universes of types with expressions in such variables. This section defines the expressions, gives the rule that puts a Π-type into its universe, and decides when one expression is at most another for all values of the variables.

## Levels and imax

::: definition def:univ-level (Level expression)
A **level expression** is a term of the grammar
$$ l ::= 0 \mid u \mid l + 1 \mid \max\,l\,l \mid \mathrm{imax}\,l\,l, $$
where $u$ ranges over level variables. A numeral $n$ stands for $0 + 1 + \cdots + 1$. A valuation $\rho$ sends each variable to a natural number, and $[\![l]\!]_\rho$ is the value of $l$, with $\max$ and $\mathrm{imax}$ read as in @def:univ-imax. We write $l \le m$ when $[\![l]\!]_\rho \le [\![m]\!]_\rho$ for every valuation $\rho$, and $l \equiv m$ when $l \le m$ and $m \le l$.
:::

::: lean def:univ-level
:::

Lean writes the universe of level $l$ as `Sort l`, so `Prop` is `Sort 0` and `Type u` is `Sort (u + 1)`. In the type theory of Lean, two sorts `Sort l` and `Sort m` are definitionally equal exactly when $l \equiv m$ [@carneiro2019], and the kernel tests this, by a normal form of levels, whenever it compares two types. The new operation is `imax`.

::: definition def:univ-imax (imax)
For natural numbers $a$ and $b$, let $\mathrm{imax}\,a\,b = 0$ if $b = 0$, and $\mathrm{imax}\,a\,b = \max\,a\,b$ if $b \ge 1$. Lean types a Π-type by the rule
$$ \dfrac{\Gamma \vdash A : \mathrm{Sort}\,u \qquad \Gamma, x : A \vdash B : \mathrm{Sort}\,v}{\Gamma \vdash \Pi x{:}A.\,B : \mathrm{Sort}\,(\mathrm{imax}\,u\,v)}. $$
:::

::: lean def:univ-imax
:::

On closed levels, this rule is a pure type system with the sorts $\mathrm{Sort}\,n$, the axioms $\mathrm{Sort}\,n : \mathrm{Sort}\,(n + 1)$ and the rules $(\mathrm{Sort}\,m, \mathrm{Sort}\,n, \mathrm{Sort}\,(\mathrm{imax}\,m\,n))$, in the sense of @def:dept-pts. @fig:univ-imax gives the table of the operation.

::: figure fig:univ-imax {fig=f7-univ-imax width=1.0}
The table of $\mathrm{imax}\,a\,b$ for $a, b \in \{0, 1, 2, 3\}$. The column $b = 0$ is all zeros, drawn in blue: a Π-type into `Prop` is a proposition. The other columns agree with $\max\,a\,b$. On the right, three types of Lean with their levels: `ℕ → Prop` at $\mathrm{imax}\,1\,1 = 1$, `∀ n : ℕ, n = n` at $\mathrm{imax}\,1\,0 = 0$, and `∀ α : Type, α → α` at $\mathrm{imax}\,2\,1 = 2$.
:::

::: proposition prop:univ-imax-prop (imax and propositions)
For all natural numbers $a$ and $b$:

1. $\mathrm{imax}\,a\,b = 0$ if and only if $b = 0$;
2. $\mathrm{imax}\,a\,b = \max\,a\,b$ if $b \ge 1$, and $\mathrm{imax}\,a\,b \le \max\,a\,b$ in all cases.

So a Π-type is a proposition exactly when its codomain is a proposition. When the codomain is a type, the Π-type lives in the larger of the universes of the domain and the codomain.
:::

::: proof
If $b = 0$, then $\mathrm{imax}\,a\,b = 0 \le \max\,a\,b$. If $b \ge 1$, then $\mathrm{imax}\,a\,b = \max\,a\,b \ge b \ge 1$. This gives both parts. For a Π-type with $A : \mathrm{Sort}\,u$ and $B : \mathrm{Sort}\,v$, part 1 says that $\mathrm{imax}\,u\,v = 0$ exactly when $v = 0$, and part 2 gives the level $\max\,u\,v$ when $v \ge 1$.
:::

::: lean prop:univ-imax-prop
:::

## Deciding constraints

When Lean checks a declaration, it meets constraints between levels. A definition asks that the universe of its body be the declared one, and a constructor of an inductive type in `Sort l` with $l \ge 1$ asks that the universe of each argument be at most $l$. Such constraints must hold for every value of the variables. The variables range over infinitely many values, but the next result reduces the check to finitely many cases.

::: algorithm alg:univ-levels (Comparing level expressions)
Input: level expressions $l$ and $m$ in the variables $u_1, \dots, u_n$. Output: whether $l \le m$, with one line of trace for each case.

1. For each set $Z$ of variables, take the case where the variables of $Z$ are 0 and the others are at least 1.
2. In this case, write $l$ and $m$ as $\max(c, u_{i_1} + k_1, \dots, u_{i_r} + k_r)$ with distinct $u_{i_j}$ outside $Z$. A variable of $Z$ gives the constant 0, $l + 1$ adds 1 to each part and to the constant, and $\max$ keeps the larger part for each variable. The expression $\mathrm{imax}\,l\,m$ is $0$ if the form of $m$ is $0$, and $\max\,l\,m$ otherwise. Drop $c$ when some part $u + k$ has $k + 1 \ge c$.
3. Compare the forms $\max(c, \dots)$ of $l$ and $\max(d, \dots)$ of $m$. Each part $u + k$ of the first needs a part $u + k'$ of the second with $k' \ge k$, and $c$ needs $d \ge c$ or a part $u + k'$ of the second with $k' + 1 \ge c$.
4. Return yes if step 3 succeeds in each case.
:::

::: lean alg:univ-levels
:::

::: theorem thm:univ-level-decidable (Level constraints are decidable)
@alg:univ-levels decides $l \le m$. So the relations $l \le m$ and $l \equiv m$ between level expressions are decidable.
:::

::: proof
In a case $Z$, each valuation $\rho$ of the case gives a form of step 2 the same value as the expression, by induction on the expression. For $\mathrm{imax}\,l\,m$, the form of $m$ is $0$ or it has a part $u + k$ or a constant $c \ge 1$. In the first case the value of $m$ is 0, and in the other cases it is at least 1, since $u \ge 1$ in the case. So the rule of step 2 agrees with @def:univ-imax. Dropping $c$ keeps the value, since $u + k \ge k + 1 \ge c$.

If step 3 succeeds, each part of the first form is at most a part of the second for each $\rho$ of the case, so $l \le m$ there. Suppose step 3 fails. If a part $u + k$ has no part $u + k'$ with $k' \ge k$, set $u = N$ and the other variables outside $Z$ to 1. The first form is at least $N + k$, and the second is at most the larger of a constant and $N + k - 1$, or a constant if $u$ is missing. For large $N$ this gives $[\![l]\!]_\rho > [\![m]\!]_\rho$. If $c$ fails, set all variables outside $Z$ to 1: the first form is at least $c$, and the second is $\max(d, 1 + k'_1, \dots) < c$. So $l \le m$ holds exactly when step 3 succeeds in each of the $2^n$ cases.
:::

::: lean thm:univ-level-decidable
:::

The check of step 3 is `leq` in `examples/F7/univ`:

```go file=examples/F7/univ/levels.go region=univ-levels
func leq(a, b Norm) bool {
    for u, k := range a.Off {
        if k2, ok := b.Off[u]; !ok || k2 < k {
            return false
        }
    }
    if a.C == 0 || b.C >= a.C {
        return true
    }
    for _, k := range b.Off {
        if k+1 >= a.C {
            return true
        }
    }
    return false
}
```

`univ -leq "max u v" -than "imax u v"` prints the four cases and the verdict. The case $u \ge 1$, $v = 0$ fails, since $\max\,u\,0 = u$ and $\mathrm{imax}\,u\,0 = 0$:

```text
u≥1 v≥1: max(u, v) ≤ max(u, v) yes
u=0 v≥1: v ≤ v yes
u≥1 v=0: u ≤ 0 no
u=0 v=0: 0 ≤ 0 yes
max u v ≤ imax u v: false
```

The other direction succeeds in each case, and this is part 2 of @prop:univ-imax-prop with variables. @fig:univ-constraints shows the program on a set of constraints. The kernel of Lean compares levels by a normal form of its own, with no split into cases. We use the split since its proof is short.

::: figure fig:univ-constraints {fig=f7-univ-constraints width=1.0}
A graph of level constraints and the verdicts of @alg:univ-levels. Each arrow from $l$ to $m$ asks $l \le m$. The blue arrows hold for all values: $u \le u + 1$, $\mathrm{imax}\,u\,v \le \max\,u\,v$ and $1 \le \max\,1\,(u + 1)$. The orange arrows fail, each labelled with a case where it fails: $\max\,u\,v \le \mathrm{imax}\,u\,v$ fails at $u = 1$, $v = 0$, and $2 \le \max\,1\,(u + 1)$ fails at $u = 0$.
:::

## Universe polymorphism

A declaration with level variables is a family of declarations, one for each choice of the levels. This is **universe polymorphism**. Lean lists the variables of a declaration after its name: `List.{u}`, `ULift.{r, s}`. A use of the constant chooses the levels, and Lean finds them by unification where the user writes none.

::: proposition prop:univ-polymorphism (Instances of a polymorphic declaration) {lean="none: no kernel with level parameters is defined in Lean"}
Let the kernel accept a declaration `c : A := t` with the level variables $u_1, \dots, u_n$. For any level expressions $l_1, \dots, l_n$, the instance with $u_i := l_i$ in $A$ and in $t$ is accepted as well.
:::

::: proof
Let $\theta$ be the substitution $u_i := l_i$. For a valuation $\rho$, let $\rho'$ send $u_i$ to $[\![l_i]\!]_\rho$ and each other variable to its value under $\rho$. By induction on level expressions, $[\![k\theta]\!]_\rho = [\![k]\!]_{\rho'}$. The typing rules mention levels in four places: `Sort k : Sort (k + 1)`, the Π-rule of @def:univ-imax, an instance $d.\{\vec{k}\}$ of a constant, and the checks $k \equiv k'$ and $k \le k'$. The first two commute with $\theta$. The type of $d.\{\vec{k}\}$ is the type of $d$ with its variables replaced by $\vec{k}$, and $\theta$ sends it to the type of $d.\{\vec{k}\theta\}$, since the two substitutions compose. A check that holds for all valuations holds at $\rho'$, so its instance holds at $\rho$, for every $\rho$. So $\theta$ maps each step of the derivation for $t$ to a step of the same rule.
:::

The variables of a declaration are its parameters, not terms. No type of Lean quantifies over levels, and `∀ u, Sort u` is not a type. Harper and Pollack showed how a checker can infer such parameters and solve the constraints between them [@harper1991].

::: check chk:univ-levels
1. Compute $\mathrm{imax}\,3\,0$, $\mathrm{imax}\,0\,3$ and $\mathrm{imax}\,u\,(v + 1)$.
2. Does $\max\,u\,u \equiv u$ hold? Does $\mathrm{imax}\,u\,u \equiv u$?
:::
