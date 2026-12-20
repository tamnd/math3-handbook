---
title: Solutions
---

## Check yourself

::: answer chk:girsn-candidates
1. $(\lambda x.x)\,y$ is in $\mathrm{N}_0$: its reductions end in $(\lambda x.x)\,y$ or in $y$. $(\lambda x.x)\,(\lambda y.y)$ is not, since it reduces to the abstraction $\lambda y.y$.
2. The term $x\,y$ is neutral and normal, so it has no reduct, and CR3 puts it in each candidate.
3. CR2 fails: $(\lambda x.x)\,(\lambda y.y)$ is neutral and in SN, and its reduct $\lambda y.y$ is not neutral.
:::

::: answer chk:girsn-interpretation
1. No. The set is $\mathrm{SN} \to \mathrm{SN}$, and $\lambda x.x\,x \in \mathrm{SN}$, but $(\lambda x.x\,x)\,(\lambda x.x\,x)$ is $\Omega$, which is not in SN.
2. $[\![\forall Y.X]\!]\rho[X \mapsto R] = \bigcap_{S \in \mathcal{C}} R = R$, since $Y$ is not free in $X$. So $[\![\forall X.\forall Y.X]\!]\rho = \bigcap_{R \in \mathcal{C}} R = \mathrm{N}_0$ by @prop:girsn-forall.
3. By part 1 of @prop:girsn-substitution: two valuations agree on the empty set $\operatorname{FTV}(A)$.
:::

## Solutions

::: solution exr:girsn-sets
1. Not a candidate. CR3 fails at $(\lambda x.x)\,y$, which is neutral and has the one reduct $y$ in the set, as `ExampleUniverse` shows.
2. Not a candidate. CR2 fails at $(\lambda x.x)\,(\lambda y.y)$, with the reduct $\lambda y.y$.
3. A candidate. CR1 holds by the definition, and CR2 holds since a term and its reduct have the same normal form. For CR3, let $M$ be neutral with all its reducts in the set. Then $M \in \mathrm{SN}$. If $M$ is normal, its normal form is $M$, which is neutral. Otherwise its normal form is that of a reduct, which is not $\lambda x.\lambda y.y$.
4. Not a candidate. CR3 fails at $(\lambda z.z)^4\,x$, the application of four copies of $\lambda z.z$ in a row to $x$, written $(\lambda z.z)\,((\lambda z.z)\,(\cdots\,x))$. It is neutral with $\nu = 4$, and each of its reducts has three copies, with $\nu = 3$.
:::

::: solution exr:girsn-universe
The universe of $(\lambda x.x\,x)\,(\lambda y.y)$ is this term, $(\lambda y.y)\,(\lambda y.y)$ and $\lambda y.y$, and none is in $\mathrm{N}_0$: the abstraction is not neutral, and the two applications reduce to it. The universe of $(\lambda x.\lambda y.y)\,((\lambda z.z)\,w)$ is this term, $(\lambda x.\lambda y.y)\,w$ and $\lambda y.y$, and none is in $\mathrm{N}_0$ for the same reason. In the universe of $x\,((\lambda y.y)\,z)$ both terms, the given one and $x\,z$, are in $\mathrm{N}_0$: they are neutral, and every reduct has the head variable $x$.
:::

::: solution exr:girsn-arrow-example
Let $N \in \mathrm{N}_0$. The term $(\lambda x.x\,x)\,N$ is neutral, so by CR3 for $\mathrm{N}_0$ it is enough that its reducts are in $\mathrm{N}_0$, and we use induction on $\nu(N)$. The reducts are $(\lambda x.x\,x)\,N'$ with $N \to_\beta N'$, which is in $\mathrm{N}_0$ by the induction hypothesis, and $N\,N$. The term $N\,N$ is in SN: a reduction of $N\,N$ never makes a redex at the root, since $N$ never reduces to an abstraction, so it consists of reductions of the two copies of $N$. For the same reason it never ends in an abstraction. So $N\,N \in \mathrm{N}_0$. For the second part, $\lambda x.x\,x \in \mathrm{SN}$ and $(\lambda x.x\,x)\,(\lambda x.x\,x) = \Omega \notin \mathrm{SN}$.
:::

::: solution exr:girsn-church-steps
Let $z : B$ and $M = (\Lambda X.\lambda x{:}X.x)\,[B]\,((\Lambda Y.\lambda y{:}Y.y)\,[B]\,z)$, of the type $B$. The reduction contracts the first $\beta\forall$-redex, then the second, and then the $\beta$-redex $(\lambda x{:}B.x)\,((\lambda y{:}B.y)\,z)$, which gives $(\lambda y{:}B.y)\,z$. The erasures of the four terms are $(\lambda x.x)\,((\lambda y.y)\,z)$, the same twice more, and $(\lambda y.y)\,z$: one step. The two $\beta\forall$-steps lower $\Lambda$ from $2$ to $1$ and to $0$, and the $\beta$-step leaves it at $0$.
:::

::: solution exr:girsn-k
Let $R$ and $S$ be candidates. For $N \in R$ the term $\lambda y.N$ is in $S \to R$ by @lem:girsn-abstraction, since $N[y := P] = N \in R$ for each $P \in S$, with $y$ not free in $N$ after a renaming. So $x[x := N] = N$ gives, by the lemma again, $\lambda x.\lambda y.x \in R \to (S \to R)$. This holds for all $R$ and $S$, so the term is in both intersections. For $\lambda x.\lambda y.y$, take $R = \mathrm{N}_0$, $S = \mathrm{SN}$, $N = x \in \mathrm{N}_0$ and $P = \lambda z.z \in \mathrm{SN}$. The term $(\lambda x.\lambda y.y)\,x\,(\lambda z.z)$ reduces to the abstraction $\lambda z.z$, so it is not in $\mathrm{N}_0$.
:::

::: solution exr:girsn-neutral
The neutral terms are $x$, $x\,(\lambda y.y)$, $(\lambda x.\lambda y.y)\,z$ and $(\lambda x.x\,x)\,y$: a variable and three applications. The terms $\lambda x.x$ and $\lambda x.(\lambda y.y)\,x$ are abstractions. The empty reduction of a term ends in the term itself, so no abstraction is in $\mathrm{N}_0$. The terms $x$ and $x\,(\lambda y.y)$ are normal and not abstractions, so they are in $\mathrm{N}_0$. The term $(\lambda x.x\,x)\,y$ has the one reduct $y\,y$, which is normal, so it is in $\mathrm{N}_0$. The term $(\lambda x.\lambda y.y)\,z$ is neutral, but it reduces to the abstraction $\lambda y.y$, so it is not in $\mathrm{N}_0$.
:::

::: solution exr:girsn-cr-graph
Write $I$ for $\lambda z.z$ and for $\lambda u.u$, which differ only in the name of the bound variable, so that $M = (\lambda x.x\,y)\,(I\,(I\,w))$. The graph has six terms. The term $M$ has two reducts: $I\,(I\,w)\,y$, from the outer redex, and $(\lambda x.x\,y)\,(I\,w)$, from either redex of $I\,(I\,w)$. Both redexes of $I\,(I\,w)\,y$ give $I\,w\,y$. The term $(\lambda x.x\,y)\,(I\,w)$ has the reducts $I\,w\,y$ and $(\lambda x.x\,y)\,w$. Each of $I\,w\,y$ and $(\lambda x.x\,y)\,w$ has the one reduct $w\,y$, which is normal. So $\nu(w\,y) = 0$, the two terms above it have $\nu = 1$, the two reducts of $M$ have $\nu = 2$, and $\nu(M) = 3$. All six terms are applications, so they are neutral. Let $R$ be a candidate. CR3 puts $w\,y$ in $R$, since it has no reduct. Then $I\,w\,y$ and $(\lambda x.x\,y)\,w$ have all their reducts in $R$, so CR3 puts them in. Then CR3 puts in the two reducts of $M$, and last $M$. The order is the order of increasing $\nu$.
:::

::: solution exr:girsn-tait-agree
By induction on $A$. For an atom, $[\![X]\!]\rho = \mathrm{SN} = \mathrm{Red}_X$. For $A \to B$, both sides are the set of the $M$ with $M N$ in the set of $B$ for every $N$ in the set of $A$. The induction hypothesis makes the sets of $A$ and of $B$ equal. Then @prop:girsn-arrow is the case $A \to B$ of @prop:stlc-reducible-sn, @lem:girsn-abstraction is @lem:stlc-abstraction, and @thm:girsn-adequacy without the cases of $\forall$ and for this $\rho$ is @thm:stlc-tait.
:::

::: solution exr:girsn-reach
1. CR1 holds by the definition. For CR2, a reduction of a reduct $M'$ of $M$, with the step $M \to_\beta M'$ in front, is a reduction of $M$. For CR3, let $M$ be neutral with all its reducts in $R_E$. Then $M \in \mathrm{SN}$. The empty reduction ends in $M$, which is not an abstraction and so not in $E$, and every other reduction of $M$ goes on from a reduct, so it does not end in $E$.
2. For $E$ the set of all abstractions this is the definition of $\mathrm{N}_0$. For $E$ empty the condition holds for every term.
3. $E = \{\lambda a.a\}$ and $E' = \{\lambda a.\lambda b.b\}$. The term $\lambda a.\lambda b.b$ is in $R_E$ and not in $R_{E'}$, and $\lambda a.a$ is in $R_{E'}$ and not in $R_E$.
:::

::: solution exr:girsn-nu
Let $I = \lambda y.y$ and $M = (\lambda x.x\,x)\,(I\,z)$. The reduction $M \to (I\,z)\,(I\,z) \to z\,(I\,z) \to z\,z$ has three steps. No reduction is longer: the other first step gives $(\lambda x.x\,x)\,z$, then $z\,z$, and from $(I\,z)\,(I\,z)$ each step removes one of the two redexes. So $\nu(M) = 3$, and `girsn -nu` gives $\nu = 3$ with $6$ terms. For $\overline{2}\,\overline{0} = (\lambda f.\lambda x.f\,(f\,x))\,(\lambda f.\lambda x.x)$ a longest reduction is
$$ \overline{2}\,\overline{0} \to \lambda x.\overline{0}\,(\overline{0}\,x) \to \lambda x.\overline{0}\,(\lambda x'.x') \to \lambda x.\lambda x'.x', $$
with three steps. Normal order contracts the outer $\overline{0}\,(\cdots)$ first, which discards the inner redex, and needs two steps. `girsn -nu` gives $\nu = 3$ with $4$ terms.
:::

::: solution exr:girsn-ack-steps
`girsn -ack 3,4` gives $A(3, 4) = 125$ in $15765$ steps, and `girsn -ack 4,0` gives $A(4, 0) = 13$ in $195$ steps. Along the row $m = 3$ the ratio of steps to value is about $7.4$, $14.7$, $30.4$, $62.2$ and $126.1$. So it grows about as fast as the value, and the steps grow about as the square of the value. $A(4, 1) = A(3, 13) = 2^{16} - 3 = 65533$, so by this ratio the computation needs more than $10^9$ steps on terms with more than $10^5$ symbols, since the numeral of $65533$ by itself has more than $1.3 \cdot 10^5$.
:::

::: solution exr:girsn-ack-stlc
In $G = \lambda f.\lambda n.n\,f\,(f\,\overline{1})$ with $f : N_A \to N_A$, the term $n$ is applied to $f$ and to $f\,\overline{1} : N_A$, so $n : (N_A \to N_A) \to N_A \to N_A = N_{N_A}$, and $G : (N_A \to N_A) \to N_{N_A} \to N_A$. For the type $B \to B$ with $B = N_A \to N_A$ we would need $N_{N_A} = N_A$. The type $N_{N_A}$ contains $N_A$ as a proper part, so the two types differ. In $\mathrm{ack}$ two instances use impredicativity. In $m\,[\mathrm{Nat} \to \mathrm{Nat}]$ and in $n\,[\mathrm{Nat}]$ the quantifier of $\mathrm{Nat} = \forall X.(X \to X) \to X \to X$ is instantiated by a type that contains $\mathrm{Nat}$. The instance $n\,[\mathrm{Nat}]$ is the one that blocks the simple typing above, since it makes the type of $n$ equal to the type of the result.
:::

::: solution exr:girsn-lean-cr2
Inside the namespace `Girsn` of @sec:girsn-lean:

```lean
variable (App : T → T → T)

def Arrow (R S : T → Prop) : T → Prop :=
  fun m => ∀ n, R n → S (App m n)

theorem arrow_cr2 (hApp : ∀ m m' n, Step m m' → Step (App m n) (App m' n))
    (R S : T → Prop) (hS : Candidate Step Neutral S) :
    ∀ m m', Arrow App R S m → Step m m' → Arrow App R S m' :=
  fun m m' h hs n hn => hS.cr2 _ _ (h n hn) (hApp m m' n hs)
```

The proof is the case CR2 of @prop:girsn-arrow: for `n` in `R`, `App m n` is in `S`, and it steps to `App m' n`. With Lean 4.36.0 the file checks, and `#print axioms Girsn.arrow_cr2` reports no axioms. CR1 needs a variable in `R`, and CR3 needs an induction on $\nu$, which needs the reducts of `App m n` and so more structure on `T`.
:::

::: solution exr:girsn-closed
1. CR1 holds by the definition. A reduct of a closed term is closed, since reduction adds no free variable, and a reduct of a term in SN is in SN, so CR2 holds. The variable $x$ is neutral and has no reduct, so all its reducts are in $S_c$, but $x$ is not closed. So CR3 fails at $x$.
2. CR1 and CR2 hold for the empty set, since they are statements about its members. CR3 fails at $x$, as in part 1. The condition of $\emptyset \to \mathrm{SN}$ asks something of each $N \in \emptyset$, so every term is in $\emptyset \to \mathrm{SN}$, among them $\Omega$, which is not in SN.
3. The proof of CR1 in @prop:girsn-arrow puts a variable $x$ in $R$ to get $M\,x \in S$. The proof of @thm:girsn-girard puts the variable $x_i$ in $[\![A_i]\!]\rho$ to apply @thm:girsn-adequacy with $N_i = x_i$. Both steps use CR3, through the remark after @def:girsn-candidate.
:::

::: solution exr:girsn-adequacy-trace
Let $\Gamma = f : X \to X, x : X$. The derivation has seven distinct judgements: $\Gamma \vdash f : X \to X$, used twice, and $\Gamma \vdash x : X$ by var, $\Gamma \vdash f\,x : X$ and $\Gamma \vdash f\,(f\,x) : X$ by ${\to}\mathrm{E}$, $f : X \to X \vdash \lambda x.f\,(f\,x) : X \to X$ and $\vdash \lambda f.\lambda x.f\,(f\,x) : (X \to X) \to X \to X$ by ${\to}\mathrm{I}$, and $\vdash \lambda f.\lambda x.f\,(f\,x) : \mathrm{Nat}$ by ${\forall}\mathrm{I}$, since the context is empty. Let $R$ be a candidate and let $\rho X = R$. Take $F \in R \to R$ and $N \in R$, with $x$ not free in $F$. The three cases var give $F$, $N$ and $F$ again. The first case ${\to}\mathrm{E}$ gives $F\,N \in R$, and the second gives $F\,(F\,N) \in R$. This holds for each $N \in R$, so the first case ${\to}\mathrm{I}$ gives $\lambda x.F\,(F\,x) \in R \to R$ by @lem:girsn-abstraction. This holds for each $F \in R \to R$, so the second case ${\to}\mathrm{I}$ gives $\lambda f.\lambda x.f\,(f\,x) \in (R \to R) \to R \to R$ by the lemma again. The case ${\forall}\mathrm{I}$ takes all candidates $R$, and puts the term in $\bigcap_{R \in \mathcal{C}} (R \to R) \to R \to R = [\![\mathrm{Nat}]\!]\rho$, the set at the root of @fig:girsn-interpretation.
:::

::: solution exr:girsn-predicative
Let $d(A)$ be the number of symbols $\forall$ in $A$. If $C$ has no $\forall$, then $d(A[X := C]) = d(A) < d(\forall X.A)$, so the recursion on $d(A)$, and inside it on $A$, is well founded. Each set $\mathrm{Red}_A$ is a candidate, by induction in the same order. SN is a candidate (@prop:girsn-sn-candidate), the arrow by @prop:girsn-arrow, and the intersection by part 1 of @prop:girsn-forall, since the family is nonempty (take $C = X$). Let a substitution $\theta$ put a type with no $\forall$ for each type variable. Prove by induction on the derivation of $x_1 : A_1, \dots, x_n : A_n \vdash M : B$ in System F$_0$: for every such $\theta$ and all $N_i \in \mathrm{Red}_{A_i\theta}$, $|M|[\vec{x} := \vec{N}] \in \mathrm{Red}_{B\theta}$. The cases of a variable, ${\to}\mathrm{I}$ (with @lem:girsn-abstraction) and ${\to}\mathrm{E}$ are as in @thm:girsn-adequacy. For a type $\forall X.A$, rename $X$ so that it occurs in no type $\theta Y$ with $Y \ne X$, and let $\theta_X$ be $\theta$ with $X$ left fixed; then $(\forall X.A)\theta = \forall X.A\theta_X$. In the case ${\forall}\mathrm{I}$, $B = \forall X.A$ with $X$ free in no $A_i$. For each $C$ with no $\forall$, the hypothesis with $\theta[X \mapsto C]$, which does not change $A_i\theta$, gives the term in $\mathrm{Red}_{(A\theta_X)[X := C]}$, so it is in the intersection $\mathrm{Red}_{\forall X.A\theta_X}$. In the case ${\forall}\mathrm{E}$, $B = A[X := C]$ with $C$ free of $\forall$, and the hypothesis puts the term in $\mathrm{Red}_{\forall X.A\theta_X} \subseteq \mathrm{Red}_{(A\theta_X)[X := C\theta]} = \mathrm{Red}_{B\theta}$, since $C\theta$ has no $\forall$. Take $\theta$ the identity and $N_i = x_i$, which is in each candidate by CR3. Then $|M| \in \mathrm{Red}_B \subseteq \mathrm{SN}$, and @lem:girsn-erasure gives $M \in \mathrm{SN}$. The intersection in the clause for $\forall$ ranges over a family indexed by the types with no $\forall$, each of whose sets is defined before the set of $\forall X.A$, and not over all candidates. So each $\mathrm{Red}_A$ is defined as in Tait's method, from sets that come before it.
:::

::: solution exr:girsn-monotone
1. By induction on $A$, for all pairs $\rho$, $\rho'$ as in the statement at once. If $A = X$, the occurrence is positive and $\rho X \subseteq \rho' X$. If $A = Y \ne X$, both sides are $\rho Y$. Let $A = B \to C$ with no negative free occurrence of $X$. Then $B$ has no positive one and $C$ has no negative one, so the induction hypothesis gives $[\![B]\!]\rho' \subseteq [\![B]\!]\rho$ and $[\![C]\!]\rho \subseteq [\![C]\!]\rho'$. Let $M \in [\![B \to C]\!]\rho$ and $N \in [\![B]\!]\rho'$. Then $N \in [\![B]\!]\rho$, so $M\,N \in [\![C]\!]\rho \subseteq [\![C]\!]\rho'$. So $M \in [\![B \to C]\!]\rho'$. Let $A = \forall Y.B$, with $Y$ renamed to differ from $X$. For each candidate $R$, the valuations $\rho[Y \mapsto R]$ and $\rho'[Y \mapsto R]$ agree except at $X$, and the induction hypothesis gives $[\![B]\!]\rho[Y \mapsto R] \subseteq [\![B]\!]\rho'[Y \mapsto R]$. The intersections over $R$ keep the inclusion. The case with no positive occurrence is the same, with the inclusions turned around; there $A = X$ cannot occur, since $X$ is positive in $X$.
2. In $(X \to Y) \to Y$, the occurrence of $X$ is negative in $X \to Y$, so it is positive in the whole type. It stays positive under $\forall Y$, and part 1 applies.
3. The term $\lambda x.x\,x$ is in $\mathrm{N}_0 \to \mathrm{N}_0$ and not in $\mathrm{SN} \to \mathrm{SN}$, by @exr:girsn-arrow-example. The term $\lambda x.\lambda y.y$ is in $\mathrm{SN} \to \mathrm{SN}$: for $N \in \mathrm{SN}$, a reduction of $(\lambda x.\lambda y.y)\,N$ reduces $N$ for some steps and may then contract the head redex, which gives the normal term $\lambda y.y$, so it is finite. It is not in $\mathrm{N}_0 \to \mathrm{N}_0$, since $x \in \mathrm{N}_0$ and $(\lambda x.\lambda y.y)\,x$ reduces to the abstraction $\lambda y.y$. Here $X$ occurs in $X \to X$ with both signs.
:::

::: solution exr:girsn-gallier1990
SN contains each $x\,N_1 \cdots N_k$ with $N_i \in \mathrm{SN}$, since its reductions are reductions of the $N_i$. For the third condition, a reduction of $(\lambda x.P)\,N\,\vec{N}$ either contracts the head redex at some point and goes on from a reduct of $P[x := N]\,\vec{N}$. Or it reduces $P$, $N$ and the $N_i$ only, and each of these is in SN. So an infinite reduction is not possible. For the arrow $S \to T$ of saturated sets: a variable $x$ is in $S$, so $M \in S \to T$ gives $M\,x \in T \subseteq \mathrm{SN}$ and $M \in \mathrm{SN}$. The term $x\,\vec{N}$ applied to $P \in S \subseteq \mathrm{SN}$ gives $x\,\vec{N}\,P \in T$. If $P[x := N]\,\vec{N} \in S \to T$, then for $Q \in S$ the term $P[x := N]\,\vec{N}\,Q$ is in $T$, so $(\lambda x.P)\,N\,\vec{N}\,Q \in T$. Each condition passes to nonempty intersections. For @lem:girsn-abstraction, if $P[x := N] \in T$ for all $N \in S$, then $(\lambda x.P)\,N \in T$ by the third condition with $k = 0$, since $N \in \mathrm{SN}$. With these three facts in place of @prop:girsn-arrow, @prop:girsn-forall and @lem:girsn-abstraction, and with $\mathcal{C}$ replaced by the set of saturated sets, @thm:girsn-adequacy and @thm:girsn-girard go through unchanged. Every candidate $R$ is saturated. A term $x\,\vec{N}$ is neutral, and its reducts have the same form, so it is in $R$ by CR3 and an induction on $\sum \nu(N_i)$. For $(\lambda x.P)\,N\,\vec{N}$ with $P[x := N]\,\vec{N} \in R$ and $N \in \mathrm{SN}$, use CR3 and an induction on $\nu(P[x := N]\,\vec{N}) + \nu(N)$. The head step gives a term of $R$, and every other step gives a term of the same form whose head reduct is in $R$ by CR2 and has a smaller measure. The converse fails: the least saturated set that contains $\lambda a.(\lambda b.b)\,a$ does not contain its reduct $\lambda a.a$, so it is not a candidate.
:::
