---
title: A game of two terms
---

In evidence for $\neg A$ something should happen. If you claim that $A$ is false, then you should be able to answer each attempt to defend $A$. In 1958 Gödel published an interpretation that does this, in the journal *Dialectica*, and the journal gave it its name. Each formula becomes a game with two moves. You name a witness $u$. Your opponent looks at it and names a challenge $x$. Then a computation decides who has won.

## The definition

::: definition def:dial-dialectica (Dialectica interpretation) {lean="none: planned in math3-lean for propositions of Lean"}
The **Dialectica interpretation** gives each formula $A$ of $\mathsf{HA}^\omega$ a formula $A^D = \exists u \, \forall x \, A_D(u, x)$. Here $u$ and $x$ are lists of variables, which may be empty, and $A_D$ has neither quantifiers nor $\vee$. The free variables of $A$ may also occur in $A_D$. If $A$ is atomic, then $A^D = A_D = A$. For $A^D = \exists u \, \forall x \, A_D(u, x)$ and $B^D = \exists v \, \forall y \, B_D(v, y)$ we put
$$ \begin{aligned} (A \wedge B)^D &= \exists u, v \; \forall x, y \; \bigl( A_D(u, x) \wedge B_D(v, y) \bigr) , \\ (A \vee B)^D &= \exists z, u, v \; \forall x, y \; \bigl( (z = 0 \rightarrow A_D(u, x)) \wedge (\neg \, z = 0 \rightarrow B_D(v, y)) \bigr) , \\ (A \rightarrow B)^D &= \exists V, X \; \forall u, y \; \bigl( A_D(u, X u y) \rightarrow B_D(V u, y) \bigr) , \\ (\forall z \, A(z))^D &= \exists U \; \forall z, x \; A_D(U z, x, z) , \\ (\exists z \, A(z))^D &= \exists z, u \; \forall x \; A_D(u, x, z) . \end{aligned} $$ {#eq:dial-clauses}
:::

We call $u$ the *witnesses* and $x$ the *challenges* of $A$. Four of the five clauses are no surprise. For $\wedge$ both games are played side by side. For $\vee$ the witness begins with the side. For $\forall z$ the opponent chooses $z$, and the witness may depend on it. For $\exists z$ the witness contains $z$. If $P$ has neither quantifiers nor $\vee$, then all lists are empty and $P^D = P$.

The clause for $\rightarrow$ needs an explanation. Two things are asked of a witness for $A \rightarrow B$. The term $V$ turns a witness $u$ of $A$ into a witness $V u$ of $B$. This we know from the other readings. The term $X$ is new. Suppose that somebody attacks the witness $V u$ with the challenge $y$. Then $X u y$ is an attack on $u$. If $u$ survives this one attack, then $V u$ survives $y$. Turned around: if $y$ is a counterexample to $V u$, then $X u y$ is a counterexample to $u$.

::: figure fig:dial-game {fig=f13-dial-game width=0.95}
The implication as a game. The opponent claims $A$ and names a witness $u$. You answer with $V u$ as a witness for $B$. The opponent attacks it with $y$. You pass the attack on as $X u y$. You win if $u$ fails at $X u y$ or $V u$ holds at $y$.
:::

## Four steps to the implication

How does one find this clause? Begin with $\exists u \, \forall x \, A_D(u, x) \rightarrow \exists v \, \forall y \, B_D(v, y)$ and bring the quantifiers to the front, one after the other. Each time choose the way that asks for the least.

1. The witness $u$ of the premise is given to us. So the formula is equivalent to $\forall u \, \bigl( \forall x \, A_D(u, x) \rightarrow \exists v \, \forall y \, B_D(v, y) \bigr)$, by intuitionistic logic.
2. We name $v$ before we know if $\forall x \, A_D$ holds: $\forall u \, \exists v \, \bigl( \forall x \, A_D(u, x) \rightarrow \forall y \, B_D(v, y) \bigr)$. This step uses the *independence of universal premises*. Then $\forall y$ comes to the front by logic: $\forall u \, \exists v \, \forall y \, \bigl( \forall x \, A_D(u, x) \rightarrow B_D(v, y) \bigr)$.
3. The premise $\forall x \, A_D(u, x)$ is used for one $x$ only: $\forall u \, \exists v \, \forall y \, \exists x \, \bigl( A_D(u, x) \rightarrow B_D(v, y) \bigr)$. This step uses Markov's principle. If $B_D$ holds, any $x$ will do. If $B_D$ fails, then not all $x$ satisfy $A_D$, so by the principle there is an $x$ with $\neg A_D$.
4. Now $v$ depends on $u$, and $x$ depends on $u$ and $y$. The axiom of choice gives functions $V$ and $X$, and we arrive at the clause in @eq:dial-clauses.

So three principles stand behind the interpretation, for all types and with $P$, $B$ without quantifiers:
$$ \begin{aligned} \mathsf{MP}^\omega &: \ \neg \neg \exists x \, P(x) \rightarrow \exists x \, P(x) , \\ \mathsf{IP}_\forall &: \ \bigl( \forall x \, B(x) \rightarrow \exists y \, A(y) \bigr) \rightarrow \exists y \, \bigl( \forall x \, B(x) \rightarrow A(y) \bigr) , \\ \mathsf{AC} &: \ \forall x \, \exists y \, A(x, y) \rightarrow \exists Y \, \forall x \, A(x, Y x) . \end{aligned} $$ {#eq:dial-principles}
In $\mathsf{IP}_\forall$ the variable $y$ is not free in $B$. With these three axioms each formula $A$ is equivalent to $A^D$ in $\mathsf{HA}^\omega$. For $\rightarrow$ we have seen this, and for the other connectives logic and $\mathsf{AC}$ are enough.

## Falsity and double negation

Let us read off the negation. The formula $\bot$ has empty lists, so $V$ and $y$ disappear:
$$ (\neg A)^D = \exists X \, \forall u \; \neg A_D(u, X u) , \qquad (\neg \neg A)^D = \exists U \, \forall X \; \neg \neg A_D \bigl( U X, X (U X) \bigr) . $$ {#eq:dial-double-negation}
A witness for $\neg A$ is a function that finds a counterexample to each witness $u$ of $A$. In a game about $\neg \neg A$, the opponent brings such a function $X$, and you must find a witness $u = U X$ on which $X$ fails. This is weaker than a witness $u$ of $A$, which is good against all challenges.

::: example ex:dial-bounded (A function is bounded)
Let $f$ be a variable of type $\mathbb{N} \to \mathbb{N}$, and let $A$ be the formula $\exists b \, \forall x \, (f x \le b)$. It has the right form already, with the witness $b$ and the challenge $x$. For its double negation, @eq:dial-double-negation gives
$$ \exists B \, \forall X \; \bigl( f (X (B X)) \le B X \bigr) , $$
where we left out the two negations before an equation. Here $X$ has the type $\mathbb{N} \to \mathbb{N}$ and $B$ has the type $(\mathbb{N} \to \mathbb{N}) \to \mathbb{N}$, of level 2. A function $X$ says to each proposed bound $b$: "look at the place $X(b)$". The witness must produce a $b$ that survives this one test.

If $f$ has the values $0, 3, 1, 5, 2$ and then only 0, the number 5 passes all tests. For $X(b) = b + 1$ also $b = 1$ is good enough, since $f(2) = 1$.
:::

::: example ex:dial-markov (Markov's principle gets a term)
Let $P(y)$ be without quantifiers and $\vee$. The formula $\exists y \, P(y)$ has the witness $y$ and no challenge. So $(\neg \exists y \, P)^D$ is $\forall y \, \neg P(y)$, with no witness, and $(\neg \neg \exists y \, P)^D$ is $\exists y \, \neg \neg P(y)$. The witness $y$ is back. For Markov's principle the clause for $\rightarrow$ gives
$$ \bigl( \neg \neg \exists y \, P(y) \rightarrow \exists y \, P(y) \bigr)^D = \exists Y \, \forall y \; \bigl( \neg \neg P(y) \rightarrow P(Y y) \bigr) . $$
The term $Y = \lambda y . \, y$ is a witness. So the double negation kept what we need, and Markov's principle has nothing more to do.
:::

In modified realizability the premise $\neg \neg \exists y \, P(y)$ has empty evidence, and then $y$ would have to come from nowhere. In the clause of Gödel a claim $\neg A$ carries a function that attacks, and this is the place where the witness of $A$ goes in.

For our sentence $E$ the interpretation gives the same three functions as in @ex:dial-even-modified, since $E$ contains no implication. A sentence $\forall x \, \exists y \, \forall z \, P(x, y, z)$ becomes $\exists Y \, \forall x, z \; P(x, Y x, z)$. So here a theorem of $\mathsf{HA}$ of this form gives a function $Y$ that is good for all $z$. After the negative translation the same sentence becomes
$$ \exists Y \, \forall x, Z \; P \bigl( x, Y x Z, Z (Y x Z) \bigr) , $$ {#eq:dial-three-quantifiers}
and this is what a proof in $\mathsf{PA}$ will give us. In @sec:dial-opening the function $K$ played the part of $Z$.

::: check chk:dial-interpretation
1. Write down $A^D$ for $A = \forall x \, (f x = 0) \rightarrow \forall y \, (g y = 0)$. What does the term $X$ do?
2. In step 3 the premise is used for one $x$ only. A proof may use $\forall x \, A_D$ for two different $x$. What could one do? The next section answers this.
3. Give a $B$ as in @ex:dial-bounded that works for each $X$, if you know that $f$ has values at most 7.
:::
