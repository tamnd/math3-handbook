---
title: Solutions
---

## Check yourself

::: answer chk:stlc-rules
1. With $\Gamma = x : o, y : o \to o$,
$$ \dfrac{\dfrac{\dfrac{\dfrac{}{\Gamma \vdash y : o \to o}\ \mathrm{var} \quad \dfrac{}{\Gamma \vdash x : o}\ \mathrm{var}}{\Gamma \vdash y x : o}\ {\to}\mathrm{E}}{x : o \vdash \lambda y{:}o \to o.y x : (o \to o) \to o}\ {\to}\mathrm{I}}{\vdash \lambda x{:}o.\lambda y{:}o \to o.y x : o \to (o \to o) \to o}\ {\to}\mathrm{I} $$
2. Only the second. For the first, ${\to}\mathrm{E}$ would need $x : A \to o$ and $x : A$, and the context gives $x$ the one type $o \to o$. So $A \to o = o \to o$, which gives $A = o$, and $A = o \to o$, which together give $o = o \to o$. The second has the derivation var, var, ${\to}\mathrm{E}$ for $f x : o$ in $f : o \to o, x : o$, and then ${\to}\mathrm{I}$. In the third, the inner $\lambda x$ binds the $x$ of the body. After the renaming to $\lambda x{:}o.\lambda x'{:}o \to o.x'$ that a context with distinct variables needs, the body has the type $o \to o$, so the term has the type $o \to (o \to o) \to o \to o$ and not $o \to (o \to o) \to o$.
3. $M = \lambda x{:}o \to o.x$.
:::

::: answer chk:stlc-properties
1. Let $\vdash \lambda x.\lambda y.x y(y x) : C$. Part 3 of @prop:stlc-generation, used twice, gives $x : A, y : B \vdash x y(y x) : D$. Part 2 gives types for $x y$ and $y x$, and then part 2 again and part 1 give $A = B \to E$ for $x y$ and $B = A \to F$ for $y x$, for some $E$ and $F$. So $A = (A \to F) \to E$, and $A$ would be a part of itself, as in the proof of @prop:stlc-no-omega. No such type exists.
2. The term $(\lambda x.x)(\lambda y.y)$ has the principal type $\alpha \to \alpha$ too: the argument takes some type $A \to A$, and the function the type $(A \to A) \to A \to A$. The two terms have the same types, all types $A \to A$, so this step does not make the set larger.
3. In the case $M = \lambda y.P$. There $y \notin \operatorname{FV}(N)$ makes $M[x := N] = \lambda y.P[x := N]$, with no renaming by @def:ulc-substitution, and $y \notin \operatorname{dom}(\Gamma)$ makes $\Gamma, y : C$ a context, in which $N$ keeps its type by @prop:stlc-weakening.
:::

::: answer chk:stlc-inference
1. With $t_1$ for $x$, $t_2$ for $y$ and $t_3$ for $y x$, $\tau = t_1 \to t_2 \to t_3$ and $E = \{ t_2 = t_1 \to t_3 \}$. Step 5 puts $t_1 \to t_3$ for $t_2$, and the principal type is $t_1 \to (t_1 \to t_3) \to t_3$, renamed $\alpha \to (\alpha \to \beta) \to \beta$.
2. Yes: put $o$ for $\alpha$ and for $\beta$. No: $\alpha \to \beta \to \alpha$ is $\alpha \to (\beta \to \alpha)$, and matching it with $(o \to o) \to (o \to o)$ needs $\alpha = o \to o$ and $\alpha = o$. No: an instance of a type has at least as many occurrences of atoms as the type, and $\alpha \to \alpha$ has two, against three.
3. Step 5, at the occurs check. The equations are $t_1 = t_2 \to t_3$, $t_2 = t_1 \to t_4$ and $t_3 = t_4 \to t_5$. The first puts $t_2 \to t_3$ for $t_1$, and the second becomes $t_2 = (t_2 \to t_3) \to t_4$, with $t_2$ on both sides.
:::

::: answer chk:stlc-weak
1. $\delta(o \to o \to o) = 3$, $\delta((o \to o) \to o) = 3$, and $\delta(N_{o \to o}) = 4$, since $N_{o \to o} = N \to N$ and $\delta(N) = 3$.
2. The step gives $(\lambda z{:}o.z)\,y$, a new redex, by case 3: the body $x y$ has the subterm $x\,y$, and $Q = \lambda z{:}o.z$ is an abstraction. Its degree is $\delta(o \to o) = 2$, smaller than the degree $\delta((o \to o) \to o) = 3$ of the redex contracted.
3. The leftmost redex of the largest degree can have another redex of the same degree in its argument, and the step copies that redex once for each occurrence of the variable. Then the number $n$ goes up, and the pair does not go down. @exr:stlc-creation gives an example.
:::

::: answer chk:stlc-tait
1. Let $N \in \mathrm{Red}_o = \mathrm{SN}$. A reduction of $(\lambda x.x) N$ makes steps inside $N$, and perhaps once the step at the root, which gives a reduct of $N$; after it, the steps are steps of a reduct of $N$. Since $N$ and its reducts are in SN, every reduction of $(\lambda x.x) N$ is finite. So $(\lambda x.x) N \in \mathrm{Red}_o$, and $\lambda x.x \in \mathrm{Red}_{o \to o}$.
2. Yes: $\lambda x.x x$ is normal, so it is in $\mathrm{SN} = \mathrm{Red}_o$. No: $\lambda x.x x \in \mathrm{SN} = \mathrm{Red}_o$, and $(\lambda x.x x)(\lambda x.x x) = \Omega$ is not in SN.
3. CR1 for $A$ gives $N \in \mathrm{SN}$, so $\nu(N)$ exists. CR2 for $A$ gives $N' \in \mathrm{Red}_A$.
:::

::: answer chk:stlc-expressive
1. $\mathit{zero}\,\overline{0} \to_\beta \lambda f.\lambda x.\overline{0}\,(\lambda y.x)\,(f x) \to_\beta \lambda f.\lambda x.(\lambda x'.x')(f x) \to_\beta \lambda f.\lambda x.f x = \overline{1}$, in $3$ steps, with the types left out. And $\mathit{zero}\,\overline{2} \to_\beta \lambda f.\lambda x.\overline{2}\,(\lambda y.x)\,(f x)$, which reduces to $\lambda f.\lambda x.(\lambda y.x)((\lambda y.x)(f x))$ and then to $\lambda f.\lambda x.x = \overline{0}$.
2. It applies $\lambda y.f x$ to $x$, $n$ times. For $n = 0$ the result is $x$, and for $n \ge 1$ it is $f x$. So it is the function that is $0$ at $0$ and $1$ elsewhere, the extended polynomial $\operatorname{ifzero}(n, 0, 1)$.
3. A numeral has two $\lambda$ at its root, and $\lambda f{:}o \to o.f$ has one. It is η-equal to $\overline{1} = \lambda f{:}o \to o.\lambda x{:}o.f x$, which η-reduces to it.
:::

## Exercises

::: solution exr:stlc-first-types
1. With $\Gamma = x : o \to o, y : o$: var gives $\Gamma \vdash x : o \to o$ and $\Gamma \vdash y : o$, ${\to}\mathrm{E}$ gives $\Gamma \vdash x y : o$, and ${\to}\mathrm{I}$ twice gives the judgement.
2. With $\Gamma = x : o, f : o \to o \to o$: var gives $\Gamma \vdash f : o \to o \to o$ and $\Gamma \vdash x : o$, ${\to}\mathrm{E}$ gives $\Gamma \vdash f x : o \to o$, ${\to}\mathrm{E}$ again with $\Gamma \vdash x : o$ gives $\Gamma \vdash f x x : o$, and ${\to}\mathrm{I}$ twice gives the judgement.
3. With $\Gamma = g : (o \to o) \to o$: var gives $\Gamma, z : o \vdash z : o$, and ${\to}\mathrm{I}$ gives $\Gamma \vdash \lambda z{:}o.z : o \to o$. Var gives $\Gamma \vdash g : (o \to o) \to o$, ${\to}\mathrm{E}$ gives $\Gamma \vdash g(\lambda z{:}o.z) : o$, and ${\to}\mathrm{I}$ gives the judgement.
4. Not derivable. The last rule would be ${\to}\mathrm{I}$, from $x : o \to o \vdash x x : o$, and that would come from ${\to}\mathrm{E}$ with $x : A \to o$ and $x : A$. Part 1 of @prop:stlc-generation makes both types $o \to o$, so $A = o$ and then $A = o \to o$, which is impossible. The command `stlc` prints `(→E) x needs an argument of type o, but x has type o → o`.
:::

::: solution exr:stlc-typable
1. $\alpha \to (\alpha \to \beta) \to \beta$.
2. $((\alpha \to \alpha) \to \beta) \to \beta$.
3. $(\alpha \to \alpha \to \beta) \to \alpha \to \beta$: both arguments of $x$ are $y$, so they have one type.
4. No type: the subterm $z z$ has none (@prop:stlc-no-omega). @alg:stlc-infer fails at the occurs check, at the equation $t_3 = t_3 \to t_4$ of $z z$. Its reduct $\lambda y.y$ has the type $\alpha \to \alpha$.
5. $\alpha \to \beta \to \beta$.

The command `stlc -infer` prints these types and the failure.
:::

::: solution exr:stlc-twice
1. $\overline{0} : \alpha \to \beta \to \beta$, $\overline{1} : (\alpha \to \beta) \to \alpha \to \beta$, and $\overline{2}$ and $\overline{3}$ both have $(\alpha \to \alpha) \to \alpha \to \alpha$. In $\overline{1}$ the function $f$ is applied once, so nothing ties the type of its value to the type of its argument. In $\overline{2}$ the value of $f$ is again an argument of $f$, and the equation for $f(f x)$ makes the two types equal.
2. The principal type of $\mathit{twice}\,\mathit{twice}$ is $(\alpha \to \alpha) \to \alpha \to \alpha$. In its derivation the second copy has the type $N_\alpha = (\alpha \to \alpha) \to \alpha \to \alpha$, and the first copy the type $N_{\alpha \to \alpha} = ((\alpha \to \alpha) \to \alpha \to \alpha) \to (\alpha \to \alpha) \to \alpha \to \alpha$, as for $2_{o \to o}\,2_o$ in @sec:stlc-weak. In the style of Curry one term can take both types; in the style of Church the two copies are different terms.
:::

::: solution exr:stlc-church-s
$S_{A,B,C} = \lambda x{:}A \to B \to C.\lambda y{:}A \to B.\lambda z{:}A.x z(y z)$ has the type $(A \to B \to C) \to (A \to B) \to A \to C$, and $K_{A,B} = \lambda x{:}A.\lambda y{:}B.x$ has the type $A \to B \to A$. For $S K K : A \to A$ take $C = A$. The first $K$ must have the type $A \to B \to A$ and the second the type $A \to B$, so $B$ must be an arrow $B' \to A$ for the second $K$, which is $K_{A,B'}$. So
$$ S_{A,\,B' \to A,\,A}\;K_{A,\,B' \to A}\;K_{A,\,B'} : A \to A $$
for every type $B'$. For $A = B' = o$, the command `go run ./F7/stlc/cmd/stlc '(λx:o->(o->o)->o.λy:o->o->o.λz:o.xz(yz))(λx:o.λy:o->o.x)(λx:o.λy:o.x)'` prints a derivation whose first line, the conclusion, ends with `: o → o`.
:::

::: solution exr:stlc-expansion
1. $(\lambda x.\lambda y.y)(\lambda z.z z) \to_\beta \lambda y.y$, of the type $\alpha \to \alpha$. The term has the subterm $z z$, so it has no type by @prop:stlc-no-omega.
2. The reduct $(\lambda x.x)(\lambda x.x)$ has the type $\alpha \to \alpha$, with the two copies at $(\alpha \to \alpha) \to \alpha \to \alpha$ and $\alpha \to \alpha$. The term has the subterm $i\,i$, so it has no type: before the step the two copies are one argument with one type.
3. By induction on $P$, for all $\Gamma$ and $B$ at once. If $P = x$, then $\Gamma \vdash Q : B$, so $B = A$ by @prop:stlc-unique-type, and var gives $\Gamma, x : A \vdash x : A$. If $P = y \ne x$, weakening gives $\Gamma, x : A \vdash y : B$. If $P = P_1 P_2$ or $P = \lambda y{:}C.P_1$, with $y$ renamed away from $x$ and $\operatorname{dom}(\Gamma)$, parts 2 and 3 of @prop:stlc-generation take the derivation of $P[x := Q]$ apart. The induction hypothesis (with weakening of $Q$ to $\Gamma, y : C$ in the second case) gives the same judgements for the parts of $P$ in the context with $x : A$. The rule ${\to}\mathrm{E}$ or ${\to}\mathrm{I}$ puts them together. Then ${\to}\mathrm{I}$ and ${\to}\mathrm{E}$ give $\Gamma \vdash (\lambda x{:}A.P) Q : B$. The case $P = x$ uses @prop:stlc-unique-type, which fails in the style of Curry; that is where parts 1 and 2 escape.
:::

::: solution exr:stlc-skk
The variables of $x$, $y$ and $z$ in $S$ are $t_1$, $t_2$ and $t_3$, and its three applications get $t_4$, $t_5$ and $t_6$. The first $K$ has $t_7$ and $t_8$, the application $S K$ gets $t_9$, the second $K$ has $t_{10}$ and $t_{11}$, and the whole term gets $t_{12}$. The equations are
$$ \begin{gathered} t_1 = t_3 \to t_4, \quad t_2 = t_3 \to t_5, \quad t_4 = t_5 \to t_6, \\ t_1 \to t_2 \to t_3 \to t_6 = (t_7 \to t_8 \to t_7) \to t_9, \quad t_9 = (t_{10} \to t_{11} \to t_{10}) \to t_{12}. \end{gathered} $$
The command `go run ./F7/stlc/cmd/stlc -infer '(λx.λy.λz.xz(yz))(λx.λy.x)(λx.λy.x)'` prints them and the $15$ steps of unification, and ends with `type α → α`. On the way it puts $(t_7 \to t_8) \to t_7 \to t_7$ for $t_9$, the type of $S K$, then $t_{10}$ for $t_7$, $t_{11} \to t_{10}$ for $t_8$ and $t_{10} \to t_{10}$ for $t_{12}$. The type of the whole term is $\tau(M) = t_{12}$, so it is $t_{10} \to t_{10}$, which the command prints as `α → α`. So the first $K$ is used at the type $t_{10} \to (t_{11} \to t_{10}) \to t_{10}$ and the second at $t_{10} \to t_{11} \to t_{10}$, as in @exr:stlc-church-s with $A = t_{10}$ and $B' = t_{11}$.
:::

::: solution exr:stlc-weak-trace
Both redexes have functions of the type $(o \to o) \to o \to o$, so both have degree $3$: the root, whose function is $\lambda x{:}o \to o.\lambda y{:}o.x(x y)$, and the argument $(\lambda z{:}o \to o.z)(\lambda w{:}o.w)$, at the path `a`. The command `stlc -weak` prints

```text
0   (3,2)  contract degree 3 at "a"  (λx.λy.x(xy))((λz.z)(λw.w))
1   (3,1)  contract degree 3 at ""  (λx.λy.x(xy))(λw.w)
2   (2,2)  contract degree 2 at "ba"  λy.(λw.w)((λw.w)y)
3   (2,1)  contract degree 2 at "b"  λy.(λw.w)y
4   (0,0)  normal  λy.y
```

The redex at `a` starts to the right of the root and is contracted first. The step at the root creates two redexes of degree $2$, by case 3 of @lem:stlc-created, since $x$ is in a function place twice. The normal form is $\lambda y{:}o.y$, after $4$ steps. If the root is contracted first, the result is $\lambda y{:}o.((\lambda z.z)(\lambda w.w))(((\lambda z.z)(\lambda w.w))\,y)$, with two copies of the redex of degree $3$, so the pair stays $(3, 2)$ and does not go down.
:::

::: solution exr:stlc-closed-normal
As in the proof of @lem:stlc-closed-normal, a normal term is an abstraction or $y\,Q_1 \cdots Q_m$ with $m \ge 0$ and $y$ in the context, since an abstraction applied to an argument is a redex. In each part, the variables bound so far have the type $o$, except $f$ in parts 2 and 3, which is bound last, when the type left is $o$. So while the type left is an arrow type, a term $y\,Q_1 \cdots Q_m$ would have the type $o$, and the term is an abstraction. This is why each term begins with one λ for each arrow at the top of its type.

1. The term is $\lambda x{:}o.\lambda y{:}o.Q$ with $Q$ normal of the type $o$ in $x : o, y : o$. The head of $Q$ has the type $o$, so $m = 0$, and $Q$ is $x$ or $y$. The terms are $\lambda x{:}o.\lambda y{:}o.x$ and $\lambda x{:}o.\lambda y{:}o.y$.
2. The term is $\lambda f{:}o \to o.Q$ with $Q$ of the type $o$ in $f : o \to o$. Then $Q = f\,Q_1$ with $Q_1$ again of the type $o$ in the same context, and a shortest such $Q$ would give a shorter one. So there is none. Chapter 3 reads this as the fact that $(o \to o) \to o$ has no proof.
3. The term is $\lambda x{:}o.\lambda f{:}o \to o.Q$ with $Q$ of the type $o$ in $x : o, f : o \to o$, so $Q = x$ or $Q = f\,Q_1$, and $Q = f^n x$. The terms are $\lambda x{:}o.\lambda f{:}o \to o.f^n x$ for $n \ge 0$, the numerals with their arguments in the other order.
:::

::: solution exr:stlc-infer-combinators
For $C$, with $t_1, t_2, t_3$ for $x, y, z$ and $t_4, t_5$ for $x z$ and $x z y$, the equations are $t_1 = t_3 \to t_4$ and $t_4 = t_2 \to t_5$, and the type is $(t_3 \to t_2 \to t_5) \to t_2 \to t_3 \to t_5$. For $B$, with $t_4$ for $y z$ and $t_5$ for $x(y z)$, they are $t_2 = t_3 \to t_4$ and $t_1 = t_4 \to t_5$. The command prints

| Term | Principal type |
| --- | --- |
| $S K$ | $(\alpha \to \beta) \to \alpha \to \alpha$ |
| $K I$ | $\alpha \to \beta \to \beta$ |
| $C$ | $(\alpha \to \beta \to \gamma) \to \beta \to \alpha \to \gamma$ |
| $B$ | $(\alpha \to \beta) \to (\gamma \to \alpha) \to \gamma \to \beta$ |
| $\lambda x.\lambda y.x(\lambda z.y)$ | $((\alpha \to \beta) \to \gamma) \to \beta \to \gamma$ |

The type of $S K$ is an instance of the type of $K I$, with $\alpha \to \beta$ for $\alpha$ and $\alpha$ for $\beta$. Both terms reduce to a term that returns its second argument, but $S K$ applies its first argument to the second, and so asks more of it. No other type is an instance of another. An instance has at least as many occurrences of atoms, so only a type with fewer or as many could be more general. Matching each of the last three with $\alpha \to \beta \to \beta$ or $(\alpha \to \beta) \to \alpha \to \alpha$ asks one variable to equal two different types. Among the last three, the types of $C$ and $B$ have six occurrences of atoms each. So one is an instance of the other only if the substitution puts an atom for each variable, which keeps the shape, and their shapes differ. The type of $\lambda x.\lambda y.x(\lambda z.y)$ has five, so it is the only candidate for a type more general than one of the other two. Its first argument type is $(\alpha \to \beta) \to \gamma$, and the first argument types of $C$ and $B$ begin with a variable, $\alpha \to \beta \to \gamma$ and $\alpha \to \beta$. A substitution would have to make the arrow $\alpha \to \beta$ equal to that variable, and no substitution does.
:::

::: solution exr:stlc-tower-count
The commands, with `N` for the type $(o \to o) \to o \to o$ of $2_o$ and $3_o$ as in @sec:stlc-weak, are `stlc -weak '(λf:N.λx:o->o.f(fx))(λf:o->o.λx:o.f(f(fx)))'` and the like. They give

| Term | Steps | First pairs | Normal form |
| --- | --- | --- | --- |
| $2_{o \to o}\,3_o$ | $6$ | $(4,1), (3,2), (3,1), (2,3)$ | $\overline{9}$ |
| $3_{o \to o}\,2_o$ | $10$ | $(4,1), (3,3), (3,2), (3,1)$ | $\overline{8}$ |
| $3_{o \to o}\,3_o$ | $16$ | $(4,1), (3,3), (3,2), (3,1)$ | $\overline{27}$ |

and $3^2 = 9$, $2^3 = 8$ and $3^3 = 27$. The first step makes as many redexes of degree $3$ as the first numeral has occurrences of $f$. Then the rounds of degree $2$ have $3$, $6$ and $12$ steps: the term $3_{o \to o}\,2_o$ has a smaller value than $2_{o \to o}\,3_o$, but its reduction is longer.
:::

::: solution exr:stlc-lean-numerals
The file below was checked with Lean 4.

```lean
def Num (α : Type) := (α → α) → α → α

def num {α : Type} : Nat → Num α
  | 0 => fun _ x => x
  | n + 1 => fun f x => f (num n f x)

def two {α : Type} : Num α := fun f x => f (f x)
def four {α : Type} : Num α := fun f x => f (f (f (f x)))

example : two (α := Nat → Nat) two = (four : Num Nat) := rfl
example : (two : Num Nat) = num 2 := rfl

def pow {α : Type} (m : Num (α → α)) (n : Num α) : Num α := m n

example : pow (num 3) (num 2) = (num 8 : Num Nat) := rfl
example : pow (num 2) (num 3) = (num 9 : Num Nat) := rfl

def toNat (n : Num Nat) : Nat := n Nat.succ 0

example : toNat (pow (num 3) (num 3)) = 27 := rfl

#reduce two (α := Nat → Nat) two
```

The last line prints `fun x x_1 => x (x (x (x x_1)))`, the numeral $4$. The function `pow` computes $n^m$ from numerals at two types, as $2_{o \to o}\,2_o$ does in @sec:stlc-weak; @sec:stlc-expressive shows that no term does this at one type. The term `two (α := Nat) two` gives an error: the argument `two` has the type `Num ?m.1`, but the first `two` expects an argument of the type `Nat → Nat`. This is the fact that $2_o\,2_o$ has no type: at one type, a numeral cannot be applied to a numeral.
:::

::: solution exr:stlc-strengthening
By induction on the derivation of $\Gamma \vdash M : A$, for all $\Gamma$ and $A$ at once. For var, $\Gamma'$ is $x : A$. For ${\to}\mathrm{E}$, with $M = P Q$, the induction hypothesis types $P$ and $Q$ in the parts of $\Gamma$ with their free variables. Both parts are contained in $\Gamma'$, since $\operatorname{FV}(P Q) = \operatorname{FV}(P) \cup \operatorname{FV}(Q)$, so part 2 of @prop:stlc-weakening and ${\to}\mathrm{E}$ give $\Gamma' \vdash P Q : A$. For ${\to}\mathrm{I}$, with $M = \lambda x.P$, $A = B \to C$ and $x \notin \operatorname{dom}(\Gamma)$, the induction hypothesis types $P$ in a part of $\Gamma, x : B$ that is contained in $\Gamma', x : B$, since $\operatorname{FV}(P) \subseteq \operatorname{FV}(\lambda x.P) \cup \{ x \}$. Part 2 and ${\to}\mathrm{I}$ give $\Gamma' \vdash \lambda x.P : B \to C$.
:::

::: solution exr:stlc-unify-size
1. With $t_1, t_2$ for $y, f$ and $t_3, t_4$ for $f y$ and $f y y$, the equations are $t_2 = t_1 \to t_3$ and $t_3 = t_1 \to t_4$, and the type is $t_1 \to (t_1 \to t_1 \to t_4) \to t_4$, that is, $\alpha \to (\alpha \to \alpha \to \beta) \to \beta$. The term $D$ has $2$ abstractions, $2$ applications and $3$ variables, so its size is $7$. The term $M_k$ has the $\lambda x$, $k$ copies of $D$, $k$ applications and the variable $x$, so its size is $1 + 7k + k + 1 = 8k + 2$.
2. Let $A_0 = \alpha$ and $A_{j + 1} = (A_j \to A_j \to \gamma_{j + 1}) \to \gamma_{j + 1}$, with new variables $\gamma_j$. A copy of $D$ has the type $t \to (t \to t \to t') \to t'$ with its own $t$ and $t'$, so applied to a term of the type $A_j$ it has the type $A_{j + 1}$. Hence the principal type of $M_k$ is $\alpha \to A_k$. The number $a_j$ of atoms in $A_j$ satisfies $a_0 = 1$ and $a_{j + 1} = 2 a_j + 2$, so $a_k = 3 \cdot 2^k - 2$, and the type of $M_k$ has $3 \cdot 2^k - 1$ atoms, against the size $8k + 2$ of the term. As a graph that shares equal parts, the type has a size linear in $k$.
3. The command `stlc -infer` gives $\alpha \to (\alpha \to \alpha \to \beta) \to \beta$ for $M_1$, $\alpha \to (((\alpha \to \alpha \to \beta) \to \beta) \to ((\alpha \to \alpha \to \beta) \to \beta) \to \gamma) \to \gamma$ for $M_2$, and for $M_3$ a type with $23$ atoms, as the formula says for $k = 1, 2, 3$: $5$, $11$ and $23$.
:::

::: solution exr:stlc-creation
1. $M$ has two redexes, both with a function of the type $N$, so both of degree $3$: $3_o(2_o\,x)$ at the path `b` and $2_o\,x$ at the path `ba`. The pair is $(3, 2)$.
2. The leftmost one is at `b`. Contracting it gives $\lambda x{:}o \to o.\lambda y{:}o.(2_o\,x)((2_o\,x)((2_o\,x)\,y))$, with three copies of the redex $2_o\,x$ of degree $3$. The pair is $(3, 3)$.
3. Let $R$ be a redex of degree $d$, the largest degree, with no redex of degree $d$ inside it. The other redexes of degree $d$ are outside $R$ or contain $R$, so each has one residual, of degree $d$. The residuals of the redexes inside $R$ have degrees below $d$, and by @lem:stlc-created the created redexes do too. So $n$ goes down by one, and the rest of the proof of @thm:stlc-weak-normalization is unchanged. A redex inside $R = (\lambda x.P) Q$ starts to the right of the first symbol of $R$. So if $R$ is the redex of degree $d$ that starts furthest to the right, no redex of degree $d$ is inside it.
:::

::: solution exr:stlc-products
1. Each new form is the conclusion of one rule, so generation extends: from $\Gamma \vdash \operatorname{fst} \langle M, N \rangle : A$ it gives $\Gamma \vdash \langle M, N \rangle : A \times B$ and then $\Gamma \vdash M : A$, which is the new case of subject reduction. The case of $\operatorname{snd}$ is the same, and a step inside a pair or a projection uses the induction hypothesis.
2. CR1: an infinite reduction of $M$ would give one of $\operatorname{fst} M \in \mathrm{Red}_A \subseteq \mathrm{SN}$. CR2: if $M \to M'$, then $\operatorname{fst} M \to \operatorname{fst} M'$, and CR2 for $A$ applies. CR3: if $M$ is neutral, it is not a pair, so the one-step reducts of $\operatorname{fst} M$ are the terms $\operatorname{fst} M'$ with $M \to M'$; they are in $\mathrm{Red}_A$, and CR3 for $A$ gives $\operatorname{fst} M \in \mathrm{Red}_A$. The same holds for $\operatorname{snd}$. The old proofs still hold, since an application of a term that is neither an abstraction nor a pair is not a redex at the root.
3. Show $\operatorname{fst} \langle M, N \rangle \in \mathrm{Red}_A$ by CR3 and induction on $\nu(M) + \nu(N)$: its one-step reducts are $M$ and the terms $\operatorname{fst} \langle M', N \rangle$ and $\operatorname{fst} \langle M, N' \rangle$. The same works for $\operatorname{snd}$. This gives the case ${\times}\mathrm{I}$ of @thm:stlc-tait, the definition of $\mathrm{Red}_{A \times B}$ gives the cases ${\times}\mathrm{E}_1$ and ${\times}\mathrm{E}_2$, and @thm:stlc-strong-normalization follows as before.
:::

::: solution exr:stlc-extended
With the types left out, $\mathit{add}\,\overline{m}\,\overline{n} \twoheadrightarrow_\beta \lambda f.\lambda x.f^m(f^n x) = \overline{m + n}$ and $\mathit{mul}\,\overline{m}\,\overline{n} \twoheadrightarrow_\beta \lambda f.\lambda x.(\lambda x.f^n x)^m x \twoheadrightarrow_\beta \overline{m n}$. The term $\mathit{zero}\,\overline{n}$ is $\overline{1}$ for $n = 0$ and $\overline{0}$ otherwise, and $\mathit{nz}\,\overline{n}$ is the other way round (@chk:stlc-expressive).

Write $\lambda \vec{n}$ for $\lambda n_1{:}N \cdots \lambda n_k{:}N$. By induction on the rules, each extended polynomial $f$ has a term $F$ that defines it. The constants are $\lambda \vec{n}.\overline{0}$ and $\lambda \vec{n}.\overline{1}$, and the projections are $\lambda \vec{n}.n_i$. If $F$ and $G$ define $f$ and $g$, then $\lambda \vec{n}.\mathit{add}\,(F \vec{n})\,(G \vec{n})$ defines $f + g$, since $=_\beta$ is a congruence, and $\mathit{mul}$ gives $f \cdot g$ in the same way. For rule 3, $\operatorname{ifzero}(f, g, h) = \mathit{zero}(f) \cdot g + \mathit{nz}(f) \cdot h$, and the term $\lambda \vec{n}.\mathit{add}\,(\mathit{mul}\,(\mathit{zero}\,(F \vec{n}))\,(G \vec{n}))\,(\mathit{mul}\,(\mathit{nz}\,(F \vec{n}))\,(H \vec{n}))$ defines it. Each of these terms has the type $N \to \cdots \to N \to N$.
:::

::: solution exr:stlc-tait1967
CR1 to CR3 hold for $\mathbb{N}$ as for an atom, and for arrows as before, since the new neutral terms are not abstractions: a neutral $M$ applied to $N$ makes no redex at the root. The terms $0$ and $S\,n$ for $n \in \mathrm{SN}$ are in $\mathrm{SN} = \mathrm{Red}_{\mathbb{N}}$.

A term $n \in \mathrm{SN}$ has finitely many reducts, since each term has finitely many one-step reducts and the tree of reductions from $n$ has no infinite path, so by König's lemma the tree is finite. For such $n$ of the type $\mathbb{N}$, let $\ell(n)$ be the largest number of $S$ at the head of a reduct of $n$. If $n \to n'$, then $\ell(n') \le \ell(n)$, since the reducts of $n'$ are reducts of $n$. If $n = S\,m$, then $\ell(m) < \ell(n)$, since $m \to^* m'$ gives $S\,m \to^* S\,m'$. This needs no confluence. Prove $R_A\,a\,g\,n \in \mathrm{Red}_A$ by induction on the pair $(\ell(n), \nu(a) + \nu(g) + \nu(n))$ in the lexicographic order. The term is neutral, so by CR3 it is enough to show that its one-step reducts are in $\mathrm{Red}_A$. A step inside $a$, $g$ or $n$ keeps the three terms reducible by CR2, does not increase $\ell(n)$, and lowers the sum, so the hypothesis applies. If $n = 0$, the step at the root gives $a \in \mathrm{Red}_A$. If $n = S\,m$, the step at the root gives $g\,m\,(R_A\,a\,g\,m)$. Here $m \in \mathrm{SN}$ and $\ell(m) < \ell(n)$, so the hypothesis gives $R_A\,a\,g\,m \in \mathrm{Red}_A$; then $g\,m \in \mathrm{Red}_{A \to A}$ and $g\,m\,(R_A\,a\,g\,m) \in \mathrm{Red}_A$. The first component is needed here: $\nu(m) = \nu(S\,m)$, so the sum does not go down from $R_A\,a\,g\,(S\,m)$ to $R_A\,a\,g\,m$.

The proof of @thm:stlc-tait then gets three more cases: $0$, $S\,n$ and $R_A\,a\,g\,n$, each from the induction hypothesis and the facts above, and @thm:stlc-strong-normalization follows as before. Girard's account proves strong normalization of System T in this form [@girard1989, Chapter 7].
:::

::: solution exr:stlc-milner
1. With $\Gamma = i : \forall \alpha.\alpha \to \alpha$, var gives $i$ the two instances $(\alpha \to \alpha) \to \alpha \to \alpha$ and $\alpha \to \alpha$, and ${\to}\mathrm{E}$ gives $\Gamma \vdash i\,i : \alpha \to \alpha$. Since $\vdash \lambda x.x : \alpha \to \alpha$ and $\alpha$ is not free in the empty context, the rule let gives $\vdash \operatorname{let} i = \lambda x.x \operatorname{in} i\,i : \alpha \to \alpha$.
2. Let $A$ be the principal type of $N$ and $\sigma = \forall \vec{\alpha}.A$. If the let term has the type $B$, each use of var for $x$ gives an instance of a type of $N$, so a type of $N$. Putting a derivation of $N$ at each place gives $\vdash M[x := N] : B$. Conversely, if $\vdash N : A'$ and $\vdash M[x := N] : B$, each copy of $N$ has a type that is an instance of $A$, and replacing the copies by $x$, as in part 3 of @exr:stlc-expansion, gives $x : \sigma \vdash M : B$. Then the rule let gives the judgement. The hypothesis $\vdash N : A'$ is needed when $x$ does not occur in $M$.
3. For a variable, W takes a new instance of its scheme. For $\lambda x$ and for an application it works as @alg:stlc-infer, but it unifies at once. For $\operatorname{let} x = N \operatorname{in} M$ it finds a substitution $s_1$ and a type $A$ for $N$, makes general the variables of $A$ that are not free in $s_1(\Gamma)$, and goes on with $M$ in $s_1(\Gamma), x : \forall \vec{\alpha}.A$.
:::
