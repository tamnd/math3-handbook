---
title: Tait's method
---

This section proves that every reduction of a typed term stops, whatever redex is contracted at each step. The proof of @sec:stlc-weak does not give this, since it follows one strategy. The method is Tait's: define for each type a set of terms, the reducible terms of that type, and prove that they are strongly normalizing and that every typed term is reducible. The section starts with a plan and a table of the properties.

The terms in this section are pure λ-terms, and the typing is in the style of Curry. A reduction of a Church-style term erases to a reduction of its erasure, step for step, so the results hold for Church-style terms too. SN is the set of strongly normalizing pure terms, and $\nu(M)$ for $M \in \mathrm{SN}$ is the length of the longest reduction of $M$ (@def:ulc-normalizing).

## Why induction on terms fails

A proof that every typed term is in SN by induction on the term breaks at the application. If $M$ and $N$ are in SN, then $M N$ need not be: $\lambda x.x x$ is in normal form, and $(\lambda x.x x)(\lambda x.x x) = \Omega$ has no normal form. The typing must enter the induction, and it must say something stronger about a term of a function type than that it is in SN. It must say that the term gives a strongly normalizing term when it is applied to a strongly normalizing argument of the right type. Tait's idea is to make this the definition, by induction on the type.

::: definition def:stlc-reducible (Reducible term)
For each type $A$ define a set $\mathrm{Red}_A$ of pure terms by induction on $A$:

1. $\mathrm{Red}_A = \mathrm{SN}$ for an atom $A$;
2. $\mathrm{Red}_{A \to B}$ is the set of the terms $M$ such that $M N \in \mathrm{Red}_B$ for every $N \in \mathrm{Red}_A$.

A term in $\mathrm{Red}_A$ is a **reducible term** of type $A$. A term is neutral if it is not an abstraction, that is, if it is a variable or an application.
:::

::: lean def:stlc-reducible
:::

The sets $\mathrm{Red}_A$ hold pure terms, typed or not. A neutral term $M$ has the property that putting it in front of an argument creates no redex: the redexes of $M N$ are those of $M$ and of $N$, since $M$ is not a $\lambda$.

## The plan

The proof has four steps.

1. Prove three properties of each set $\mathrm{Red}_A$, by induction on $A$ (@prop:stlc-reducible-sn). The first says that reducible terms are strongly normalizing; the other two are what the induction needs to go through.
2. Prove that an abstraction is reducible when its body is reducible after any reducible term is put for its variable (@lem:stlc-abstraction).
3. Prove that a typed term, with reducible terms put for its free variables, is reducible (@thm:stlc-tait), by induction on the typing derivation. Step 2 is the case of ${\to}\mathrm{I}$.
4. Put the variables themselves for the free variables (@thm:stlc-strong-normalization). Variables are reducible by step 1, so every typed term is reducible, and so strongly normalizing.

The table lists the predicates. Each row is defined or proved by induction on the type.

| Predicate | For an atom $A$ | For $A \to B$ |
| --- | --- | --- |
| $M \in \mathrm{Red}_A$ | $M \in \mathrm{SN}$ | $M N \in \mathrm{Red}_B$ for all $N \in \mathrm{Red}_A$ |
| CR1: $\mathrm{Red}_A \subseteq \mathrm{SN}$ | the definition | from CR1 for $B$ and CR3 for $A$ |
| CR2: closed under $\to_\beta$ | a reduct of a term in SN is in SN | from CR2 for $B$ |
| CR3: a neutral term with all its one-step reducts in $\mathrm{Red}_A$ is in $\mathrm{Red}_A$ | an infinite reduction passes through a one-step reduct | from CR1 and CR2 for $A$ and CR3 for $B$ |

@fig:stlc-reducibility draws the sets.

::: figure fig:stlc-reducibility {fig=f7-stlc-reducibility width=1.0}
The reducible terms of three types. For each type $A$, the outer box is the set of all pure terms, the middle box is SN, and the inner box is $\mathrm{Red}_A$; the term $\Omega$ is outside SN. For the atom $o$ the inner box is all of SN. For $o \to o$ it is smaller: $\lambda x.x x$ is in SN but not in $\mathrm{Red}_{o \to o}$, since applied to $\lambda x.x x$, which is in SN, it gives $\Omega$. For $(o \to o) \to o$, with $\omega = \lambda x.x x$, the term $\lambda f.f\,\omega\,\omega$ is in SN but not in $\mathrm{Red}_{(o \to o) \to o}$, since applied to $\lambda a.a$, which is in $\mathrm{Red}_{o \to o}$, it reduces to $\Omega$. But $\lambda x.x x$ is in $\mathrm{Red}_{(o \to o) \to o}$, since $N N \in \mathrm{SN}$ for each $N \in \mathrm{Red}_{o \to o}$. The variable $y : o$, $\lambda x.x$ and $\lambda f.f y$ are typed terms of the three types, and they lie in the inner boxes.
:::

## Step 1: the three properties

::: proposition prop:stlc-reducible-sn (Properties of reducible terms)
For every type $A$:

1. (CR1) $\mathrm{Red}_A \subseteq \mathrm{SN}$.
2. (CR2) If $M \in \mathrm{Red}_A$ and $M \to_\beta M'$, then $M' \in \mathrm{Red}_A$.
3. (CR3) If $M$ is neutral and every $M'$ with $M \to_\beta M'$ is in $\mathrm{Red}_A$, then $M \in \mathrm{Red}_A$.

In particular, by CR3, every variable is in $\mathrm{Red}_A$, since a variable is neutral and has no one-step reduct.
:::

::: proof
By induction on $A$, proving the three properties together.

Let $A$ be an atom, so that $\mathrm{Red}_A = \mathrm{SN}$. CR1 holds by the definition. For CR2, an infinite reduction of $M'$ would give one of $M$, with the step $M \to_\beta M'$ in front. For CR3, an infinite reduction of $M$ starts with a step $M \to_\beta M'$ and goes on as an infinite reduction of $M'$; so if every such $M'$ is in SN, then so is $M$.

Let the type be $A \to B$, with the three properties known for $A$ and for $B$.

For CR1, let $M \in \mathrm{Red}_{A \to B}$, and let $x$ be a variable. Then $x \in \mathrm{Red}_A$ by CR3 for $A$, so $M x \in \mathrm{Red}_B$, and $M x \in \mathrm{SN}$ by CR1 for $B$. An infinite reduction $M \to_\beta M_1 \to_\beta M_2 \to_\beta \cdots$ would give the infinite reduction $M x \to_\beta M_1 x \to_\beta M_2 x \to_\beta \cdots$, so there is none, and $M \in \mathrm{SN}$.

For CR2, let $M \in \mathrm{Red}_{A \to B}$, $M \to_\beta M'$ and $N \in \mathrm{Red}_A$. Then $M N \in \mathrm{Red}_B$ and $M N \to_\beta M' N$, so $M' N \in \mathrm{Red}_B$ by CR2 for $B$. So $M' \in \mathrm{Red}_{A \to B}$.

For CR3, which carries the idea, let $M$ be neutral with all its one-step reducts in $\mathrm{Red}_{A \to B}$, and let $N \in \mathrm{Red}_A$. We must show $M N \in \mathrm{Red}_B$. By CR1 for $A$, $N \in \mathrm{SN}$, and we prove the claim by induction on $\nu(N)$. The term $M N$ is neutral, so by CR3 for $B$ it is enough to show that each one-step reduct of $M N$ is in $\mathrm{Red}_B$. Since $M$ is not an abstraction, $M N$ is not a redex, and a step of $M N$ is a step inside $M$ or a step inside $N$. A step $M N \to_\beta M' N$ gives $M' \in \mathrm{Red}_{A \to B}$ by the hypothesis, so $M' N \in \mathrm{Red}_B$. A step $M N \to_\beta M N'$ gives $N' \in \mathrm{Red}_A$ by CR2 for $A$, and $\nu(N') < \nu(N)$, so $M N' \in \mathrm{Red}_B$ by the induction hypothesis.
:::

::: lean prop:stlc-reducible-sn
:::

CR3 is where neutral terms are needed. If $M$ were an abstraction $\lambda x.P$, then $M N$ would have the step $(\lambda x.P) N \to_\beta P[x := N]$ at the root, which is not a step inside $M$ or $N$. The hypothesis on the reducts of $M$ would say nothing about this step. Step 2 deals with this case.

## Step 2: abstractions

The step uses a fact about substitution and reduction.

::: lemma lem:stlc-subst-step (Substitution keeps steps)
If $P \to_\beta P'$, then $P[x := N] \to_\beta P'[x := N]$ for every term $N$ and variable $x$.
:::

::: proof
By induction on the definition of $\to_\beta$. For a step at the root, $P = (\lambda y.Q) R$ and $P' = Q[y := R]$, with $y$ renamed so that $y \ne x$ and $y \notin \operatorname{FV}(N)$. Then $P[x := N] = (\lambda y.Q[x := N])(R[x := N])$, which steps to $Q[x := N][y := R[x := N]]$, and this is $Q[y := R][x := N] = P'[x := N]$ by the substitution lemma (@thm:ulc-substitution-lemma). A step inside a part of $P$ becomes a step inside the same part of $P[x := N]$, by the induction hypothesis.
:::

::: lean lem:stlc-subst-step
:::

::: lemma lem:stlc-abstraction (Reducible abstractions)
If $P[x := N] \in \mathrm{Red}_B$ for every $N \in \mathrm{Red}_A$, then $\lambda x.P \in \mathrm{Red}_{A \to B}$.
:::

::: proof
Let $N \in \mathrm{Red}_A$; we must show $(\lambda x.P) N \in \mathrm{Red}_B$. The variable $x$ is in $\mathrm{Red}_A$, so $P = P[x := x] \in \mathrm{Red}_B$, and $P \in \mathrm{SN}$ by CR1; also $N \in \mathrm{SN}$. We prove the claim by induction on $\nu(P) + \nu(N)$, for all $P$ with the property of the lemma and all $N \in \mathrm{Red}_A$.

The term $(\lambda x.P) N$ is neutral, so by CR3 for $B$ it is enough to show that each of its one-step reducts is in $\mathrm{Red}_B$. There are three kinds.

1. The step at the root gives $P[x := N]$, which is in $\mathrm{Red}_B$ by the property of $P$.
2. A step inside $P$ gives $(\lambda x.P') N$ with $P \to_\beta P'$. For every $N'' \in \mathrm{Red}_A$, $P[x := N''] \to_\beta P'[x := N'']$ by @lem:stlc-subst-step, so $P'[x := N''] \in \mathrm{Red}_B$ by CR2. So $P'$ has the property of the lemma, and $\nu(P') < \nu(P)$; the induction hypothesis gives $(\lambda x.P') N \in \mathrm{Red}_B$.
3. A step inside $N$ gives $(\lambda x.P) N'$ with $N \to_\beta N'$. Then $N' \in \mathrm{Red}_A$ by CR2 and $\nu(N') < \nu(N)$, so the induction hypothesis gives $(\lambda x.P) N' \in \mathrm{Red}_B$.
:::

::: lean lem:stlc-abstraction
:::

## Step 3: every typed term is reducible

The induction of step 3 puts terms for all the free variables at once. For different variables $x_1, \dots, x_n$ and terms $N_1, \dots, N_n$, the simultaneous substitution $M[x_1 := N_1, \dots, x_n := N_n]$ is defined by the clauses of @def:ulc-substitution with all the variables at once. A variable $x_i$ becomes $N_i$, another variable stays, and an application is done part by part. For an abstraction, $(\lambda y.P)[x_1 := N_1, \dots, x_n := N_n] = \lambda y.P[x_1 := N_1, \dots, x_n := N_n]$ after $y$ is renamed to differ from each $x_i$ and from the free variables of each $N_i$. Write $\vec{x} := \vec{N}$ for the list. With $y$ renamed in this way,
$$ P[\vec{x} := \vec{N}][y := N] = P[\vec{x} := \vec{N}, y := N] $$ {#eq:stlc-simultaneous}
for every term $N$, by induction on $P$. Both sides put $N_i$ for $x_i$ and $N$ for $y$, and since $y$ is not free in any $N_i$, the second substitution changes nothing inside the copies of the $N_i$.

::: theorem thm:stlc-tait (Typed terms are reducible)
Let $x_1 : A_1, \dots, x_n : A_n \vdash M : B$, and let $N_i \in \mathrm{Red}_{A_i}$ for $i = 1, \dots, n$. Then $M[x_1 := N_1, \dots, x_n := N_n] \in \mathrm{Red}_B$.
:::

::: proof
By induction on the derivation of $\Gamma \vdash M : B$, with $\Gamma = x_1 : A_1, \dots, x_n : A_n$, for all lists $\vec{N}$ at once.

If the last rule is var, then $M = x_i$ and $B = A_i$ for some $i$, and $M[\vec{x} := \vec{N}] = N_i \in \mathrm{Red}_{A_i}$.

If the last rule is ${\to}\mathrm{E}$, then $M = P Q$ with $\Gamma \vdash P : C \to B$ and $\Gamma \vdash Q : C$. By the induction hypothesis, $P[\vec{x} := \vec{N}] \in \mathrm{Red}_{C \to B}$ and $Q[\vec{x} := \vec{N}] \in \mathrm{Red}_C$, so by the definition of $\mathrm{Red}_{C \to B}$ their application, which is $M[\vec{x} := \vec{N}]$, is in $\mathrm{Red}_B$.

If the last rule is ${\to}\mathrm{I}$, which carries the idea, then $M = \lambda y.P$ and $B = C \to D$ with $\Gamma, y : C \vdash P : D$. Rename $y$ in the term and in the derivation, as in the proof of @prop:stlc-weakening, so that $y$ differs from each $x_i$ and is not free in any $N_i$. Then $M[\vec{x} := \vec{N}] = \lambda y.P[\vec{x} := \vec{N}]$. Let $N \in \mathrm{Red}_C$. By @eq:stlc-simultaneous, $P[\vec{x} := \vec{N}][y := N] = P[\vec{x} := \vec{N}, y := N]$, and the induction hypothesis for the derivation of $\Gamma, y : C \vdash P : D$, with the list $\vec{N}, N$, says that this term is in $\mathrm{Red}_D$. So @lem:stlc-abstraction gives $\lambda y.P[\vec{x} := \vec{N}] \in \mathrm{Red}_{C \to D}$.
:::

::: lean thm:stlc-tait
:::

The induction is on the derivation, and the statement holds for all substitutions at once. This is the reason for the substitution: with the plain statement "if $\Gamma \vdash M : B$ then $M \in \mathrm{Red}_B$", the case of ${\to}\mathrm{I}$ needs $P[y := N] \in \mathrm{Red}_D$, which is not about $P$ itself, and the induction hypothesis would not apply.

## Step 4: strong normalization

::: theorem thm:stlc-strong-normalization (Strong normalization)
Every typable term of the simply typed λ-calculus, in the style of Church or of Curry, is strongly normalizing.
:::

::: proof
Let $x_1 : A_1, \dots, x_n : A_n \vdash M : B$. Each variable $x_i$ is in $\mathrm{Red}_{A_i}$ by @prop:stlc-reducible-sn. So @thm:stlc-tait, with $N_i = x_i$, gives $M = M[x_1 := x_1, \dots, x_n := x_n] \in \mathrm{Red}_B$, and $M \in \mathrm{SN}$ by CR1. A Church-style term has a strongly normalizing erasure, and each of its reductions erases to a reduction of the same length, so it is strongly normalizing too.
:::

::: lean thm:stlc-strong-normalization
:::

Weak normalization (@thm:stlc-weak-normalization) follows again, and so does more: every strategy reaches the normal form, and by the Church-Rosser theorem of Chapter 1 it is the same normal form. So two typed terms are β-convertible exactly when they have the same normal form, and this can be decided by normalizing both. Lean checks its definitional equality by reduction in a similar way, with more rules, although its check is not a decision procedure in general, and Chapter 12 comes back to it.

`ExampleLongest_typed` checks the theorem on the $6376$ typable closed terms of size at most $10$. For each of them, `Longest` of Chapter 1 searches the whole reduction graph and finds that it is finite; the largest $\nu$ is $3$, for the term $\lambda x.(\lambda y.y(y x))(\lambda y.y)$ of type $\alpha \to \alpha$. The test confirms the theorem on these terms, and the proof covers all the others.

The method is the method of the later normalization proofs. Tait introduced it in 1967 for Gödel's System T, which adds the natural numbers with a recursor to the simply typed calculus [@tait1967]; @sec:stlc-expressive shows why the recursor is needed, and @exr:stlc-tait1967 follows Tait's proof. Girard extended it to System F, where a type can be a quantified type $\forall \alpha.A$ and the induction on types no longer works as it stands. His reducibility candidates replace the sets $\mathrm{Red}_A$ by all sets that satisfy CR1 to CR3 [@girard1989]; Chapter 6 gives the proof. The three properties CR1, CR2 and CR3 take their names from Girard's account.

::: check chk:stlc-tait
1. Show that $\lambda x.x$ is in $\mathrm{Red}_{o \to o}$ from the definition, without @thm:stlc-tait.
2. Is $\lambda x.x x$ in $\mathrm{Red}_o$? Is it in $\mathrm{Red}_{o \to o}$?
3. In the proof of CR3 for $A \to B$, which property of $A$ makes the induction on $\nu(N)$ possible, and which property of $A$ gives $N' \in \mathrm{Red}_A$?
:::
