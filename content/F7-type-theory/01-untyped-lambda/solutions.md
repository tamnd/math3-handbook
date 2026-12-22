---
title: Solutions
---

## Check yourself

::: answer chk:ulc-rules
1. The function is $\lambda x.\, 2x + 1$. Applied to $4$, it is $(\lambda x.\, 2x + 1)\, 4$, and the step of β gives $2 \cdot 4 + 1$, which is $9$ once the arithmetic is done.
2. $\lambda x.\, \lambda y.\, \lambda z.\, x + y z$.
3. One step gives $\lambda y.\, 5 - y$, the function that subtracts its argument from $5$.
:::

::: answer chk:ulc-terms
1. $(\lambda x.(\lambda y.((x y) x)))$. Its tree has two $\lambda$ nodes, two application nodes and three leaves, so its size is $7$.
2. $\{ y, z \}$. The first $y$ is free; the $y$ in $\lambda y.y z$ is bound; $z$ is free; $x$ is bound.
3. No: the free variables are $\{ y \}$ and $\{ x \}$, and α-equivalent terms have the same free variables (@prop:ulc-alpha). Yes: in both terms the inner $\lambda$ binds the last variable, and both translate to $\lambda.\lambda.0$.
:::

::: answer chk:ulc-substitution
1. Clause 5 applies, since $z$ is free in $z w$. The first of $z', z'', \dots$ that is not $x$ and is not in $\{ x, z, w \}$ is $z'$, so the result is $\lambda z'.z w z'$.
2. $y(\lambda x.x)$. The first $x$ is free and is replaced. The second is bound, and clause 3 stops at $\lambda x$.
3. Clause 3, since $x \notin \operatorname{FV}(y)$. The result is $\lambda y.y$.
:::

::: answer chk:ulc-de-bruijn
1. $\lambda.\lambda.0\,1$ and $\lambda.\lambda.1\,(1\,0)$.
2. $\lambda x.\lambda y.y(x y)$.
3. Under the $\lambda$ the cutoff is $2$, so $0$ and $1$ stay and $2$ becomes $4$: the result is $\lambda.0\,1\,4$.
:::

::: answer chk:ulc-beta-eta
1. $(\lambda x.\lambda y.y x)\,a\,(\lambda z.z) \to_\beta (\lambda y.y a)(\lambda z.z) \to_\beta (\lambda z.z)a \to_\beta a$.
2. Yes: it is $\lambda x.M x$ with $M = \lambda y.y$ and $x \notin \operatorname{FV}(M)$, and its contractum is $\lambda y.y$. The β-step inside it gives the same term. No: $\lambda x.f x x$ would need $M = f x$, and $x$ is free in $f x$.
3. It is weakly normalizing, since $K I \Omega \to_\beta (\lambda y.\lambda x.x)\,\Omega \to_\beta \lambda x.x$. It is not strongly normalizing, since contracting $\Omega$ gives $K I \Omega$ again, for ever.
:::

::: answer chk:ulc-confluence
1. The term has two redexes, the root and $(\lambda z.z)w$. Its parallel reducts are the term itself, $(\lambda x.y)w$, and $y$; contracting both redexes also gives $y$, since the root step deletes the argument. The complete development is $y[x := w] = y$.
2. No. The term $\lambda x.f x$ has one η-step, to $f$. Take this step twice, as $M \to_\eta N_1$ and $M \to_\eta N_2$ with $N_1 = N_2 = f$. The term $f$ has no step, so no $P$ has $f \to_\eta P$.
3. A term can have no normal form, as $\Omega$ shows. The proposition says that the number of normal forms is $0$ or $1$.
:::

::: answer chk:ulc-strategies
1. $K I \Omega \to_\beta (\lambda y.\lambda x.x)\,\Omega \to_\beta \lambda x.x$ in normal order. Applicative order also takes the first step, since $K I$ is the leftmost innermost redex, and then contracts $\Omega$ to itself for ever.
2. $(\lambda z.z)w((\lambda y.y)((\lambda z.z)w))$, then $w((\lambda y.y)((\lambda z.z)w))$, then $w((\lambda z.z)w)$, then $w w$.
3. Yes: it is a λ-abstraction, although it has a redex inside. No: $(\lambda y.y)(\lambda x.x)$ is a redex at the head, neither a λ-abstraction nor a variable applied to terms.
:::

## Exercises

::: solution exr:ulc-free-variables
1. $\lambda x.((x y)(\lambda y.(y x)))$. Both $x$ are bound by $\lambda x$. The first $y$ is free, and the second is bound by $\lambda y$. $\operatorname{FV} = \{ y \}$, and the size is $9$.
2. $((\lambda x.(x x))(\lambda y.(y z)))\,x$. The two $x$ in $\lambda x.x x$ are bound, $y$ is bound, and $z$ and the last $x$ are free. $\operatorname{FV} = \{ x, z \}$, and the size is $11$.
3. $(x(\lambda x.(\lambda y.(x z))))\,y$. The first $x$ is free, and the second is bound by $\lambda x$. The $\lambda y$ binds no occurrence, $z$ is free, and the last $y$ is free, since it is not in the body of $\lambda y$. $\operatorname{FV} = \{ x, y, z \}$, and the size is $9$.
4. $\lambda x.(\lambda y.(y(\lambda z.(z x))))$. Every occurrence is bound, so the term is closed, and its size is $8$.

Only the fourth term is closed.
:::

::: solution exr:ulc-reduce-k
$(\lambda x.\lambda y.x)a b \to_\beta (\lambda y.a)b \to_\beta a$, and $(\lambda x.\lambda y.y)a b \to_\beta (\lambda y.y)b \to_\beta b$. So $K$ applied to two arguments gives the first one. In normal order,
$$ S K K a \to_\beta (\lambda y.\lambda z.K z(y z))K a \to_\beta (\lambda z.K z(K z))a \to_\beta K a(K a) \to_\beta (\lambda y.a)(K a) \to_\beta a, $$
in $5$ steps. Since $a$ is any variable, $S K K$ behaves as the identity $I$, and indeed $S K K \twoheadrightarrow_\beta \lambda z.z$ (row 5 of the table of @sec:ulc-strategies).
:::

::: solution exr:ulc-indices
1. $\lambda.\lambda.1\,(\lambda.0\,1)$, then $\lambda.(\lambda.0\,1)\,(\lambda.1\,0)$, and $Y$ is $\lambda.(\lambda.1\,(0\,0))\,(\lambda.1\,(0\,0))$.
2. $\lambda x.\lambda y.y(\lambda z.x y z)$ and $(\lambda x.x x)(\lambda x.\lambda y.x)$, which is $\omega K$. Other names give α-equivalent answers; the package prints $\lambda x.\lambda x'.x'(\lambda x''.x x' x'')$ for the first term.
:::

::: solution exr:ulc-alpha
1. Yes. With @def:ulc-alpha, rename $x$ and $y$ on the left and $y$ and $x$ on the right to new variables $u$ and $v$; both bodies become $u v(\lambda z.z)$ and $u v(\lambda x.x)$, which are α-equivalent. Both terms translate to $\lambda.\lambda.1\,0\,(\lambda.0)$.
2. No. The free variables are $\{ z \}$ and $\{ x \}$. The translations are $\lambda.\lambda.1\,0\,z$ and $\lambda.\lambda.1\,0\,x$.
3. No. After renaming the outer variables to $u$, the bodies are $u(\lambda x.x)$ and $u(\lambda x.u)$, and $\lambda x.x \neq_\alpha \lambda x.u$. The translations are $\lambda.0\,(\lambda.0)$ and $\lambda.0\,(\lambda.1)$.
4. Yes. In both terms the inner $\lambda x$ binds the $x$, and the outer $\lambda$ binds nothing. Both translate to $\lambda.\lambda.0$.
:::

::: solution exr:ulc-rename
1. At $\lambda y$: $y \neq x$, $x$ is free in $x y$, and $y$ is free in $y z$, so clause 5 applies. The first candidate $y'$ is not $x$ and not in $\{ x, y \} \cup \{ y, z \}$. The result is $\lambda y'.(x y')[x := y z] = \lambda y'.y z y'$.
2. At $\lambda x$: $x \neq z$, $z$ is free in the body, and $x$ is free in $x y$, so clause 5 renames $x$ to $x'$, the first candidate not in $\{ x, z \} \cup \{ x, y \}$. The renaming $(\lambda y.x y z)[x := x']$ uses clause 4 at $\lambda y$, since $y \neq x$, $x$ is free in $x y z$ and $y$ is not free in $x'$, so the body becomes $\lambda y.x' y z$. Then for $[z := x y]$ clause 5 applies at $\lambda y$, since $y$ is free in $x y$, and renames $y$ to $y'$. The result is $\lambda x'.\lambda y'.x' y'(x y)$.
3. The variable $x$ is not free in $y(\lambda x.x y)$, so clause 3 applies at the outer $\lambda y$, and the term does not change: $\lambda y.y(\lambda x.x y)$.

The function `SubstNamed` gives the same three results, with the renamings $\lambda y$ to $\lambda y'$ in part 1, and $\lambda x$ to $\lambda x'$ and $\lambda y$ to $\lambda y'$ in part 2.
:::

::: solution exr:ulc-develop
1. By induction on $M$, following @def:ulc-development. A variable gives $x \Rightarrow x$ by rule 1. If $M = \lambda x.P$, the induction hypothesis $P \Rightarrow P^*$ and rule 2 give $M \Rightarrow \lambda x.P^*$. If $M = (\lambda x.P) Q$, the hypotheses $P \Rightarrow P^*$ and $Q \Rightarrow Q^*$ and rule 4 give $M \Rightarrow P^*[x := Q^*]$. Otherwise $M = P Q$, and rule 3 gives $M \Rightarrow P^* Q^*$.
2. $\Omega^* = (x x)[x := \omega] = \Omega$, since $\omega$ is in normal form. For the second term, $((\lambda y.y x)z)^* = z x$, so $M^* = (z x)[x := w] = z w$. For the third, with $D = \lambda x.x x x$, $M^* = (x x x)[x := D] = D D D$, the term $T_1$ of @prop:ulc-omega.
3. $(\lambda y.(\lambda z.z)y)^* = \lambda y.y$, so $M^* = (x x)[x := \lambda y.y] = (\lambda y.y)(\lambda y.y)$, which is a redex. Then $M^{**} = y[y := \lambda y.y] = \lambda y.y$, the normal form of row 13 of the table of @sec:ulc-strategies. The redex of $M^*$ was created by the substitution, so the development of $M$ could not contract it.
:::

::: solution exr:ulc-weak-not-strong
1. $K I \Omega$, which is closed. It reaches $\lambda x.x$ in two steps (row 6 of the table), and $K I \Omega \to_\beta K I \Omega$ by the step inside $\Omega$.
2. Let $P$ be a subterm of $M$, and let $P = P_0 \to_\beta P_1 \to_\beta \cdots$ be infinite. The three closure rules of @def:ulc-beta-eta allow each of these steps inside $M$, in the place of $P$, so $M$ has an infinite reduction too. By contraposition, if $M$ is strongly normalizing, so is $P$.
3. $(\lambda x.y)\,\Omega$ is weakly normalizing, and its subterm $\Omega$ has no normal form.
4. $M = N = \omega = \lambda x.x x$. It is in normal form, so it is strongly normalizing, and $\omega\,\omega = \Omega$ has no normal form.
:::

::: solution exr:ulc-eta
An η-step does not change the free variables: $\operatorname{FV}(\lambda x.P x) = \operatorname{FV}(P)$, since $x \notin \operatorname{FV}(P)$, and the closure rules keep the rest of the term. Now induct on the size of $M$, and look at the places of the two steps.

If both steps are at the same place, $N_1 = N_2$. If $M = P Q$ and the steps are in different parts, say $P \to_\eta P'$ and $Q \to_\eta Q'$, then $P' Q$ and $P Q'$ both step to $P' Q'$. If both steps are in the same part of an application, or both in the body of a $\lambda$, the induction hypothesis gives $N_1 = N_2$ or a common reduct in one step. The closure rules carry it to $M$.

The one remaining case has one step at the root: $M = \lambda x.P x \to_\eta P = N_1$, with $x \notin \operatorname{FV}(P)$, and the other step in the body $P x$. A variable has no step and $P x$ is not a λ-abstraction, so the step is inside $P$: $P \to_\eta P'$ and $N_2 = \lambda x.P' x$. Since $\operatorname{FV}(P') = \operatorname{FV}(P)$, the variable $x$ is not free in $P'$, so $N_2 \to_\eta P'$. And $N_1 = P \to_\eta P'$. So $P'$ is the common reduct.
:::

::: solution exr:ulc-substitution-lemma-fails
Take $M = y$, $N = z$ and $L = x$, so that $x \in \operatorname{FV}(L)$. The left side is $y[x := z][y := x] = y[y := x] = x$. The right side is $y[y := x][x := z[y := x]] = x[x := z] = z$. These differ. The proof uses the condition in the case $M = y$, where it needs $L[x := N[y := L]] = L$.
:::

::: solution exr:ulc-twenty
Write $K$ for $\lambda x.\lambda y.x$. Row 5, normal order:
$$ S K K \to_\beta (\lambda y.\lambda z.K z(y z))K \to_\beta \lambda z.K z(K z) \to_\beta \lambda z.(\lambda y.z)(K z) \to_\beta \lambda z.z. $$
Applicative order takes the same first step. Then the leftmost innermost redex is $K z$ inside the function, not the root:
$$ (\lambda y.\lambda z.K z(y z))K \to_\beta (\lambda y.\lambda z.(\lambda y.z)(y z))K \to_\beta (\lambda y.\lambda z.z)K \to_\beta \lambda z.z. $$
Both take $4$ steps. Row 13, normal order:
$$ (\lambda x.x x)(\lambda y.(\lambda z.z)y) \to_\beta (\lambda y.(\lambda z.z)y)(\lambda y.(\lambda z.z)y) \to_\beta (\lambda z.z)(\lambda y.(\lambda z.z)y) \to_\beta \lambda y.(\lambda z.z)y \to_\beta \lambda y.y, $$
in $4$ steps. Applicative order reduces the argument first: $(\lambda x.x x)(\lambda y.y) \to_\beta (\lambda y.y)(\lambda y.y) \to_\beta \lambda y.y$, in $3$ steps. Row 19 has one redex at each step, so the two strategies agree:
$$ \begin{aligned} (\lambda n.\lambda f.\lambda x.f(n f x))(\lambda f.\lambda x.f x) &\to_\beta \lambda f.\lambda x.f((\lambda f.\lambda x.f x)f x) \\ &\to_\beta \lambda f.\lambda x.f((\lambda x.f x)x) \to_\beta \lambda f.\lambda x.f(f x), \end{aligned} $$
in $3$ steps. The commands `go run ./F7/ulc/cmd/ulc 'S K K'` and `go run ./F7/ulc/cmd/ulc -a 'S K K'`, run in `examples`, print these traces, and so do the commands for the other two rows.
:::

::: solution exr:ulc-lean-shift
The file below was checked with Lean 4. The proof of `Tm.size_shift` is by induction on the term, for all cutoffs at once, as in the proof of @prop:ulc-shift. For an index, both branches of the `if` give a term of size $1$.

```lean
inductive Tm where
  | var : Nat → Tm
  | lam : Tm → Tm
  | app : Tm → Tm → Tm
  deriving Repr, DecidableEq

def Tm.shift (c : Nat) : Tm → Tm
  | .var i => if i < c then .var i else .var (i + 1)
  | .lam m => .lam (m.shift (c + 1))
  | .app m n => .app (m.shift c) (n.shift c)

def Tm.size : Tm → Nat
  | .var _ => 1
  | .lam m => m.size + 1
  | .app m n => m.size + n.size + 1

example : Tm.shift 0 (.var 3) = .var 4 := rfl
example : Tm.shift 1 (.var 0) = .var 0 := rfl
example : Tm.shift 0 (.app (.var 0) (.lam (.app (.var 0) (.var 1)))) =
    .app (.var 1) (.lam (.app (.var 0) (.var 2))) := rfl

theorem Tm.size_shift (m : Tm) (c : Nat) : (m.shift c).size = m.size := by
  induction m generalizing c with
  | var i =>
    simp only [Tm.shift]
    split <;> rfl
  | lam m ih => simp [Tm.shift, Tm.size, ih]
  | app m n ihm ihn => simp [Tm.shift, Tm.size, ihm, ihn]
```
:::

::: solution exr:ulc-substitution-alpha
1. By induction on the size of $M$. If $M$ is a variable, it is not $x$, and clause 1 gives $M$. If $M = P Q$, then $x$ is free in neither part, and clause 2 with the induction hypothesis gives $P Q$. If $M = \lambda y.P$, then $y = x$ or $x \notin \operatorname{FV}(P)$, and clause 3 gives $\lambda y.P$.

For the free variables, induct on the size of $M$, with $x \in \operatorname{FV}(M)$. If $M = x$, both sides are $\operatorname{FV}(N)$. If $M = P Q$, the parts in which $x$ is free follow from the induction hypothesis, and a part in which $x$ is not free is unchanged by part 1. If $M = \lambda y.P$ with $y \neq x$ and $x \in \operatorname{FV}(P)$, clause 4 gives $\operatorname{FV}(P[x := N]) \setminus \{ y \} = ((\operatorname{FV}(P) \setminus \{ x \}) \cup \operatorname{FV}(N)) \setminus \{ y \}$, which is $(\operatorname{FV}(M) \setminus \{ x \}) \cup \operatorname{FV}(N)$ since $y \notin \operatorname{FV}(N)$. Clause 5 is the same computation with $P[y := z]$ in place of $P$ and $z$ in place of $y$. The induction hypothesis applies to $P[y := z]$, which has the size of $P$, and $z$ is free in neither $P$ nor $N$.

2. First a lemma on renaming: if $w$ occurs in none of $P$, $N$, $P[x := N]$ and $x$, and $y \neq x$ and $y \notin \operatorname{FV}(N)$, then $(P[x := N])\{w/y\} =_\alpha P\{w/y\}[x := N]$. It holds by induction on the size of $P$. Here $N$ contains no free $y$ and no $w$, and the replacement of $y$ by $w$ on the left cannot be captured, because $w$ occurs nowhere in $P[x := N]$. The two sides can differ in the names that clause 5 picks, so they agree only up to α. The condition on $P[x := N]$ is needed: for $P = \lambda u.x y$, $N = u$ and $w = u'$, clause 5 renames $\lambda u$ to $\lambda u'$, the left side is $\lambda u'.u u'$, and the right side is $\lambda u''.u u'$. From the lemma, if $y \neq x$ and $x \in \operatorname{FV}(P)$, then for every such $w$,
$$ (\lambda y.P)[x := N] =_\alpha \lambda w.(P\{w/y\}[x := N]), $$
since in clause 4 the right side renames $y$ to $w$ in $\lambda y.P[x := N]$, and in clause 5 it renames $z$ to $w$.

Now induct on the size of $M$, with $M =_\alpha M'$. Variables and applications follow from the clauses of @def:ulc-alpha and the induction hypothesis. Let $M = \lambda y.P$ and $M' = \lambda y'.P'$. If $x$ is not free in $M$, it is not free in $M'$ either (@prop:ulc-alpha), and part 1 gives $M[x := N] = M =_\alpha M' = M'[x := N]$. Otherwise choose $w$ that occurs in none of $M$, $M'$, $N$, $M[x := N]$, $M'[x := N]$ and $x$. Then $P\{w/y\} =_\alpha P'\{w/y'\}$, since the choice of the new variable in clause 3 does not matter. These terms are smaller than $M$, so the induction hypothesis gives $P\{w/y\}[x := N] =_\alpha P'\{w/y'\}[x := N]$, and the display above gives $M[x := N] =_\alpha M'[x := N]$.
:::

::: solution exr:ulc-de-bruijn-proof
Two facts come first. If no name of $\Gamma$ is free in $N$, then $\ulcorner N \urcorner_\Gamma = \ulcorner N \urcorner$, by induction on $N$. And $\ulcorner N \urcorner$ has no index that points out of it, so every shift leaves it fixed. Indeed, at depth $e$ below its root an index is less than $e$, and the shift changes only indices at least $c + e$.

Now let the bound variables of $M$ differ from $x$ and from the free variables of $N$. We prove by induction on $M$, for every list $\Gamma$ of names of bound variables of $M$ of length $k$, that $\ulcorner M[x := N] \urcorner_\Gamma = \ulcorner M \urcorner_{x, \Gamma}[k := \ulcorner N \urcorner]$. In the list $x, \Gamma$, the name $x$ has the index $k$, and it is not in $\Gamma$.

If $M = x$, the left side is $\ulcorner N \urcorner_\Gamma = \ulcorner N \urcorner$, and the right side is $k[k := \ulcorner N \urcorner] = \ulcorner N \urcorner$. If $M$ is a variable $y \neq x$ in $\Gamma$, both sides are the same index $i < k$; if $y$ is not in $\Gamma$, both sides are $y$. Applications follow from the induction hypothesis. If $M = \lambda y.P$, then $y \neq x$ and $y \notin \operatorname{FV}(N)$, so $M[x := N] = \lambda y.P[x := N]$ by clause 4, or by clause 3 and part 1 of @exr:ulc-substitution-alpha. The left side is $\lambda.\ulcorner P[x := N] \urcorner_{\Gamma, y}$, which by the induction hypothesis, for the list $\Gamma, y$ of length $k + 1$, is $\lambda.(\ulcorner P \urcorner_{x, \Gamma, y}[k + 1 := \ulcorner N \urcorner])$. The right side is $(\lambda.\ulcorner P \urcorner_{x, \Gamma, y})[k := \ulcorner N \urcorner] = \lambda.(\ulcorner P \urcorner_{x, \Gamma, y}[k + 1 := \mathrm{shift}^1_0(\ulcorner N \urcorner)])$, and the shift leaves $\ulcorner N \urcorner$ fixed.

With $k = 0$ this gives $\ulcorner M[x := N] \urcorner = \ulcorner M \urcorner_x[0 := \ulcorner N \urcorner]$. In the theorem, $\mathrm{shift}^1_0(\ulcorner N \urcorner) = \ulcorner N \urcorner$, and the only indices of $\ulcorner M \urcorner_x$ that point out of it are those of $x$, which the substitution replaces, so $\mathrm{shift}^{-1}_0$ leaves the result fixed. By part 1 of the theorem, the choice of bound names does not change either side.
:::

::: solution exr:ulc-triangle-proof
First, $M \Rightarrow M'$ implies $\operatorname{FV}(M') \subseteq \operatorname{FV}(M)$, by induction on the rules. Rules 1 to 3 are direct. In rule 4, $\operatorname{FV}(M'[x := N']) \subseteq (\operatorname{FV}(M') \setminus \{ x \}) \cup \operatorname{FV}(N')$ by @exr:ulc-substitution-alpha and part 1 there, and this is contained in $\operatorname{FV}((\lambda x.M) N)$ by the induction hypotheses.

Now fix $N \Rightarrow N'$ and induct on the rules of $M \Rightarrow M'$. By the convention of @sec:ulc-terms, the bound variables of $M$ are not $x$ and are not free in $N$, so not free in $N'$ either.

1. $M = M'$ is a variable. If it is $x$, then $M[x := N] = N \Rightarrow N' = M'[x := N']$. Otherwise both sides are the variable, and rule 1 applies.
2. $M = \lambda y.P \Rightarrow \lambda y.P'$. Then $M[x := N] = \lambda y.P[x := N]$, and the induction hypothesis and rule 2 give $\lambda y.P[x := N] \Rightarrow \lambda y.P'[x := N'] = M'[x := N']$.
3. $M = P Q \Rightarrow P' Q'$. The induction hypothesis for both parts and rule 3.
4. $M = (\lambda y.P) Q \Rightarrow P'[y := Q']$, with $P \Rightarrow P'$ and $Q \Rightarrow Q'$. Then $M[x := N] = (\lambda y.P[x := N])\, Q[x := N]$, and rule 4 with the induction hypotheses gives $M[x := N] \Rightarrow P'[x := N'][y := Q'[x := N']]$. The substitution lemma (@thm:ulc-substitution-lemma), with the variables $y \neq x$ and the condition $y \notin \operatorname{FV}(N')$, says that this term is $P'[y := Q'][x := N'] = M'[x := N']$.
:::

::: solution exr:ulc-church-rosser-proof
The relation $\downarrow$ is reflexive (take $P = M$) and symmetric. For transitivity, let $M \twoheadrightarrow_\beta P_1$, $N \twoheadrightarrow_\beta P_1$, $N \twoheadrightarrow_\beta P_2$ and $L \twoheadrightarrow_\beta P_2$. By @thm:ulc-church-rosser applied to $N$, there is a $Q$ with $P_1 \twoheadrightarrow_\beta Q$ and $P_2 \twoheadrightarrow_\beta Q$, and then $M \twoheadrightarrow_\beta Q$ and $L \twoheadrightarrow_\beta Q$. If $M \to_\beta N$, then $N$ is a common reduct, so $\downarrow$ contains $\to_\beta$. Since $=_\beta$ is the least equivalence relation that contains $\to_\beta$, it is contained in $\downarrow$. Conversely, $M \twoheadrightarrow_\beta P$ and $N \twoheadrightarrow_\beta P$ give $M =_\beta P =_\beta N$. This is part 1 of @prop:ulc-unique-normal-form.

If $M =_\beta N$ with $N$ in normal form, part 1 gives $P$ with $M \twoheadrightarrow_\beta P$ and $N \twoheadrightarrow_\beta P$. A term in normal form has no step, so $P = N$, and $M \twoheadrightarrow_\beta N$.
:::

::: solution exr:ulc-nu
1. Let the tree be infinite. The root has finitely many children, and every node other than the root lies below one of them, so the subtree of some child is infinite. Choose such a child, and repeat at it. This gives an infinite path from the root, which the tree does not have.
2. Let the nodes of the tree be the finite reductions $M = M_0 \to_\beta \cdots \to_\beta M_n$, and let the children of such a reduction be its extensions by one step. A term has finitely many redexes, so each node has finitely many children, and an infinite path would be an infinite reduction of $M$. By part 1 the tree is finite, so its reductions have a largest length, $\nu(M)$. If $M \to_\beta N$, then $N \in \mathrm{SN}$, and a longest reduction of $N$ with the step $M \to_\beta N$ in front shows $\nu(M) \ge \nu(N) + 1$.
3. Every path in @fig:ulc-opening from the top term to $z z$ takes $2$ or $3$ steps, and $z z$ has no step, so the longest reduction has $3$ steps.
:::

::: solution exr:ulc-church1941
1. In $K = \lambda x.\lambda y.x$, the variable $y$ is not free in the body $x$. In $I = \lambda x.x$ and $\omega = \lambda x.x x$ the variable is free in the body, and $\Omega$ is an application of λI-terms. In $\lambda x.y$ the variable $x$ is not free in $y$.
2. By induction on the step. For a step at the root, $(\lambda x.M) N \to_\beta M[x := N]$ with $x \in \operatorname{FV}(M)$, @exr:ulc-substitution-alpha gives $\operatorname{FV}(M[x := N]) = (\operatorname{FV}(M) \setminus \{ x \}) \cup \operatorname{FV}(N) = \operatorname{FV}((\lambda x.M) N)$. Each $\lambda z.P$ inside $M[x := N]$ comes from one in $M$ or in $N$, or from a renaming in clause 5, and its body keeps the free variable $z$ by the same formula. A step inside $\lambda z.P$ keeps the free variables of $P$, so it keeps $z$ free in the body.
3. Since $x \in \operatorname{FV}(M)$, clause 1 of @def:ulc-substitution puts a copy of $N$ in $M[x := N]$; the renamings of clause 5 change only bound variables of $M$, and no free variable of $N$ is captured. An infinite reduction of $N$ runs inside this copy, by the closure rules.
4. In $(\lambda x.y)\,\Omega$, the step at the root deletes $\Omega$, which has an infinite reduction; this needs $\lambda x$ with $x$ not free in the body. In $K I \Omega$, the second step $(\lambda y.I)\,\Omega \to_\beta I$ deletes $\Omega$, and $\lambda y$ comes from $K$. By part 3 no step of a λI-term deletes such a subterm. Church and Rosser proved more: in the λI-calculus a term with a normal form is strongly normalizing [@churchrosser1936]. Barendregt gives this as the conservation theorem for λI [@barendregt1984, Section 11.3].
:::

::: solution exr:ulc-takahashi
Parallel reduction $\Rightarrow$ is the least relation with these four rules. First, $a \Rightarrow a$ for each variable and for $\mathsf{K}$ and $\mathsf{S}$. Second, if $P \Rightarrow P'$ and $Q \Rightarrow Q'$, then $P Q \Rightarrow P' Q'$. Third, if $P \Rightarrow P'$, then $\mathsf{K} P Q \Rightarrow P'$ for every $Q$. Fourth, if $P \Rightarrow P'$, $Q \Rightarrow Q'$ and $R \Rightarrow R'$, then $\mathsf{S} P Q R \Rightarrow P' R'(Q' R')$. As in @lem:ulc-parallel, $P \Rightarrow P$ for every term, a step is a parallel step, and a parallel step is a sequence of steps. The complete development is $a^* = a$ for each atom, $(\mathsf{K} P Q)^* = P^*$, $(\mathsf{S} P Q R)^* = P^* R^*(Q^* R^*)$, and $(P Q)^* = P^* Q^*$ for every other application.

Triangle property: if $M \Rightarrow N$, then $N \Rightarrow M^*$. By induction on the size of $M$. An atom has $N = M = M^*$. If $M = \mathsf{K} P Q$, there are two cases. Either $N = P'$ with $P \Rightarrow P'$, and the induction hypothesis gives $P' \Rightarrow P^* = M^*$. Or the last rule is the rule for application. Then, since $\mathsf{K} P$ is not of the form of a step, $N = \mathsf{K} P' Q'$, and the rule for $\mathsf{K}$ with $P' \Rightarrow P^*$ gives $N \Rightarrow P^*$. If $M = \mathsf{S} P Q R$, either $N = P' R'(Q' R')$, and the rule for application three times with the induction hypotheses gives $N \Rightarrow P^* R^*(Q^* R^*)$; or $N = \mathsf{S} P' Q' R'$, and the rule for $\mathsf{S}$ gives the same. For every other application $M = P Q$, only the rule for application applies, so $N = P' Q'$, and $N \Rightarrow P^* Q^* = M^*$. Unlike in the λ-calculus, no substitution lemma is needed, since the steps only move subterms.

So $\Rightarrow$ has the diamond property, and @lem:ulc-tiling, with the remark after it, shows that the steps are confluent.
:::
