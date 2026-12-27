---
title: Solutions
---

## Check yourself

::: answer chk:dial-opening

1. The values are $16, 9, 4, 1, 0, 0, \dots$. The second proof stops at $i = 4$, since $f(4) = 0 \le f(5) = 0$ and all earlier steps go down. The first proof can give each $i \ge 4$, since the smallest value 0 stands at all these places.
2. $i = 0$: $K(0) = 1$ and $f(1) = 6 < 7$, so go to 1. $i = 1$: $K(1) = 3$ and $f(3) = 4 < 6$, so go to 3. $i = 3$: $K(3) = 7$ and $f(7) = 4$ is not smaller than 4. The walk stops at $i = 3$.
3. For the input $s$ it runs $e$ for $s$ steps only and then gives its answer. It never waits for $e$ to halt.
:::

::: answer chk:dial-heyting

1. $\neg \forall x \, \neg \forall y \, (f(x) \le f(y))$. It says: it is impossible that each $x$ fails to be a place of the smallest value. It names no such place.
2. The rule RAA. The proof treats it with the case of RAA in @prop:cuho-double-negation: from a derivation of $\bot$ with $\neg A^N$ we get $\neg \neg A^N$, and @lem:dial-stable gives $A^N$.
3. $\neg \neg B$ is weaker than $B$ in $\mathsf{HA}$. It says that $B$ cannot be refuted, and to conclude $B$ we would need RAA. A theory can prove that no counterexample exists and still have no evidence.
:::

::: answer chk:dial-realizability

1. The number of a program that gives $\langle x \cdot x, 0 \rangle$ for the input $x$. The first part is the witness, and 0 realizes the true equation.
2. All numbers. By clause 1 no number realizes $A$, so the condition in clause 4 is never tested.
3. In the rule $\vee$-elimination the branch that is not chosen may be undefined. In $\rightarrow$-introduction the program $\Lambda b . \, t_1(b)$ may run forever if $b$ realizes nothing. And the function $r$ of the induction is defined for certain only if the $\vec{a}$ are realizers.
:::

::: answer chk:dial-friedman

1. $\bigl( ((x = 0) \vee C) \rightarrow C \bigr) \rightarrow C$. By part 3, for $P = \neg \neg (x = 0)$, this is equivalent to $\neg \neg (x = 0) \vee C$, and so to $x = 0 \vee C$.
2. The largest divisor of 84 below 84 is 42, then come 21 and 7. The number 7 has no divisor $e$ with $2 \le e < 7$. So the run is $84, 42, 21, 7$.
3. In the step from $\exists z \, (P \vee C)$ to $\exists z \, P \vee C$. The translation itself already asks for a $z$ that does not occur in $C$. If $z$ were free in $C$, we could not take $C$ out of the quantifier.
:::

::: answer chk:dial-modified

1. The premise has as evidence one function of type $\mathbb{N} \to \mathbb{N}$, and the conclusion one number. So the realizer is one term of type $(\mathbb{N} \to \mathbb{N}) \to \mathbb{N}$, of level 2.
2. The level of $\mathbb{N} \to \mathbb{N}$ is 1, of $(\mathbb{N} \to \mathbb{N}) \to \mathbb{N}$ it is 2, and so the whole type has level 3. The tree goes to the left three times.
3. It is a term of System T, and each term of System T has a normal form (@thm:indt-system-t-sn). A realizer of Kleene is any program, and the definition only asks that it halts on inputs that are evidence.
:::

::: answer chk:dial-interpretation

1. $A^D = \exists X \, \forall y \; \bigl( f (X y) = 0 \rightarrow g y = 0 \bigr)$. If $g y \ne 0$, so that $y$ is a counterexample to the conclusion, then $X y$ is a counterexample to the premise: $f(X y) \ne 0$.
2. Test $A_D(u, x)$ for the first $x$. If it fails, this $x$ is the challenge that we need. If it holds, take the second $x$.
3. $B = \lambda X . \, \underline{7}$. This $b$ is good against all challenges, so it does not have to look at $X$.
:::

::: answer chk:dial-soundness

1. Two, if we merge the last two challenges first. The first test chooses between the first challenge and the rest, the second one between the other two challenges.
2. The term $V$ goes down: it turns the witness $a$ of $A$ into the witness $V a$ of $B$. The term $X$ goes up: it turns the challenge $y$ to $V a$ into the challenge $X a y$ to $a$.
3. The value $S_i(S x, y)$ uses $S_i(x, \cdot)$ at another place than $y$, namely at $p(x, U(x), y)$. So the recursion must keep the whole function $\lambda y . \, S_i(x, y)$ and not only one of its values.
:::

::: answer chk:dial-system-t

1. The sentence $\forall x \, \exists y \, Q(x, y)$, where $Q(x, y)$ says that $y$ is a sequence of steps from $t \, \underline{x}$ to a numeral. The formulas are $C_{\mathbb{N}}$, $C_{\mathbb{N} \to \mathbb{N}}$ for $t$ and $\lambda r . \, S (S r)$, and $C_{\mathbb{N} \to \mathbb{N} \to \mathbb{N}}$ for the step function of the recursor.
2. We would need one formula $C(a, \sigma)$ for all types $\sigma$ at once, but $C_\sigma$ gets a new quantifier with each arrow. And the induction on the parts of $s$ would have to take place inside $\mathsf{PA}$ for such a formula.
3. No. Let $V$ be such a term. The function that takes a code $n$ of a closed term $t$ of type $\mathbb{N} \to \mathbb{N}$ to the code of $t \, \underline{n}$ is primitive recursive, so System T has a term $d$ for it. Then $t = \lambda n . \, S (V (d n))$ is a closed term. If $m$ is its code, then the value of $t \, \underline{m}$ is the value of $V (d m)$ plus 1, which is the value of $t \, \underline{m}$ plus 1.
:::

::: answer chk:dial-computing

1. The recursion on $m$ is the induction. The question "is $f(n) \le f(K n)$?" is the test of @lem:dial-contraction, since the assumption $h$ is used twice in the step. The term $K = \lambda n . \, S n$ comes in through modus ponens. The start $n = 0$ and the number $f(0)$ come from the last line of the proof, a use of $\forall$-elimination.
2. The walk stops at $n = 0$: all $a_i$ in the window from 0 to 5 are 1. But $n = 0$ does not satisfy @eq:dial-cauchy, since $a_0 - a_{20} = 1$. The window is calm, and the sequence has not settled.
3. It asks for a functional $Y$ of $g$ with $f(Y(g)) \le f \bigl( g(Y(g)) \bigr)$ for all $g$. This is @eq:dial-weak-minimum with $g$ in the place of $K$.
:::

## Exercises

::: solution exr:dial-excluded-middle-negative
$(P \vee \neg P)^N$ is $\neg (\neg P \wedge \neg \neg P)$. Assume $\neg P \wedge \neg \neg P$. The right part is $\neg P \rightarrow \bot$, and the left part is its premise. So $\bot$ follows, and we discharge the assumption. This derivation uses only rules for $\wedge$ and $\rightarrow$.
:::

::: solution exr:dial-swap
In the sense of Kleene the number $\Lambda a . \, \langle (a)_1, (a)_0 \rangle$ realizes the sentence. If $a$ realizes $A \wedge B$, then $(a)_1$ realizes $B$ and $(a)_0$ realizes $A$.

The modified realizers are lists. Let $s$ stand for evidence for $A$ and $t$ for evidence for $B$. The terms are $\lambda s . \lambda t . \, t$ and $\lambda s . \lambda t . \, s$.

In the interpretation of Gödel these two are the term $V$. A challenge to $B \wedge A$ is a pair $y, x$, with $y$ for $B$ and $x$ for $A$. The term $X$ must turn it into a challenge to $A \wedge B$: $X \, s \, t \, y \, x$ is the pair $x, y$. Then the premise $A_D(s, x) \wedge B_D(t, y)$ implies $B_D(t, y) \wedge A_D(s, x)$.
:::

::: solution exr:dial-realizer-types

1. One term of type $\mathbb{N} \to \mathbb{N}$, level 1.
2. The evidence for $\exists x \, \forall y \, P$ is one number $x$. So the realizer is one term of type $\mathbb{N} \to \mathbb{N}$, level 1.
3. The premise $\forall x \, \exists y \, P \rightarrow \exists z \, Q$ has evidence of type $(\mathbb{N} \to \mathbb{N}) \to \mathbb{N}$. So the realizer has type $\bigl( (\mathbb{N} \to \mathbb{N}) \to \mathbb{N} \bigr) \to \mathbb{N}$, level 3.
:::

::: solution exr:dial-forall-exists
The formula $\exists y \, P(x, y)$ is its own interpretation, with the witness $y$. The clause for $\forall$ gives $A^D = \exists Y \, \forall x \, P(x, Y x)$. By @eq:dial-double-negation
$$ (\neg A)^D = \exists X \, \forall Y \; \neg P \bigl( X Y, \, Y (X Y) \bigr) . $$
A witness of $\neg A$ is a functional $X$. Whenever somebody claims that a function $Y$ finds a $y$ for each $x$, then $X$ computes from $Y$ a place $x = X Y$ at which $Y$ is wrong.
:::

::: solution exr:dial-equality-decidable
*Each number is 0 or a successor.* Let $A(y)$ be $y = 0 \vee \exists z \, (y = S(z))$. $A(0)$ holds, since $0 = 0$. $A(S(y))$ holds with $z = y$, and we do not need the assumption $A(y)$. By the rule of induction $\mathsf{HA} \vdash A(y)$.

*The claim.* Let $B(x)$ be $\forall y \, (x = y \vee \neg \, x = y)$. We use induction on $x$. In both cases we apply $\vee$-elimination to $A(y)$.

For $B(0)$: if $y = 0$, then $0 = y$. If $y = S(z)$, then $0 = y$ would give $S(z) = 0$, which the first axiom refutes. So $\neg \, 0 = y$.

For $B(S(x))$ assume $B(x)$. If $y = 0$, then $S(x) = y$ would give $S(x) = 0$, so $\neg \, S(x) = y$. If $y = S(z)$, use $B(x)$ for $z$. If $x = z$, then $S(x) = S(z) = y$ by the rules for equality. If $\neg \, x = z$, then $S(x) = y$ would give $S(x) = S(z)$ and by the second axiom $x = z$. So $\neg \, S(x) = y$.

The symmetry of $=$ follows from the two rules for equality. For $s = t$ put any two terms in the place of $x$ and $y$.
:::

::: solution exr:dial-pa-not-ha
In $\mathsf{PA}$ the formula $C \vee \neg C$ is a theorem for each $C$. Take $C = \neg H(e)$.

Suppose that $\mathsf{HA}$ proves the sentence. By @thm:dial-realizability some number $d$ realizes it. Let $c = \varphi_d(e)$. If $(c)_0 = 0$, then $\neg H(\bar{e})$ is realized, so $H(\bar{e})$ is not. As in the proof of @cor:dial-no-excluded-middle, $e$ does not halt on $e$. If $(c)_0 \ne 0$, then $\neg \neg H(\bar{e})$ is realized. So $\neg H(\bar{e})$ is not realized, and this means that some number realizes $H(\bar{e})$. Then $e$ halts on $e$. So $e \mapsto (\varphi_d(e))_0$ decides the halting problem, and @thm:halt-halting excludes this.
:::

::: solution exr:dial-exists-to-exists
Neither side has challenges. So $A^D = \exists Y \, \forall x \; \bigl( P(x) \rightarrow Q(Y x) \bigr)$. The formula $Y \mathrel{\mathbf{mr}} A$ is $\forall x \, (P(x) \rightarrow Q(Y x))$. The two readings agree here. They differ only when a premise has challenges.

For the example take $Y = \lambda x . \, x$. If $x \cdot x = n$, then $x \cdot x \cdot x \cdot x = n \cdot n$.
:::

::: solution exr:dial-both-arguments

1. Let $A$ be $\exists u \, \forall x \, (x \le u)$. It is false, so $\neg A$ is true. A witness of $\neg A$ is an $X$ with $\neg (X u \le u)$ for all $u$. The term $X = \lambda u . \, S u$ is one. If $X u = c$ for all $u$, then the claim fails for $u = c$.
2. The interpretation asks for $X$ with $f(X f y) = 0 \rightarrow f y = 0$, and $X = \lambda f . \lambda y . \, y$ is a witness. Suppose that a closed term $X$ satisfies $f(X f) = 0 \rightarrow f y = 0$ for all $f$ and $y$. For a program $e$ let $f_e(s)$ be the characteristic term of $\mathrm{Run}(e, e, s)$. So $f_e$ is 0 everywhere if and only if $e$ does not halt on $e$. The number $c = X f_e$ can be computed from $e$ by steps of terms. If $f_e(c) \ne 0$, then $e$ halts on $e$. If $f_e(c) = 0$, then $f_e$ is 0 everywhere, and $e$ does not halt on $e$. So we could decide the halting problem, against @thm:halt-halting.
:::

::: solution exr:dial-induction-realizer
The evidence for the premise is a pair: $a$ of type $\sigma$ for $A(0)$ and $g$ of type $\mathbb{N} \to \sigma \to \sigma$ for the step. The conclusion needs a function of type $\mathbb{N} \to \sigma$. Take
$$ r = \lambda a . \lambda g . \lambda x . \, R_\sigma \, a \, g \, x . $$
We must show in $\mathsf{HA}^\omega$: if $a \mathrel{\mathbf{mr}} A(0)$ and $\forall x \, \forall v \, \bigl( v \mathrel{\mathbf{mr}} A(x) \rightarrow g x v \mathrel{\mathbf{mr}} A(S x) \bigr)$, then $r a g x \mathrel{\mathbf{mr}} A(x)$ for all $x$. We use induction on $x$. The term $r a g 0$ is convertible to $a$. And $r a g (S x)$ is convertible to $g x (r a g x)$. By the hypothesis $r a g x \mathrel{\mathbf{mr}} A(x)$, and so $g x (r a g x) \mathrel{\mathbf{mr}} A(S x)$.
:::

::: solution exr:dial-choice-numbers

1. Evidence for the premise is a list $Y, T$ such that $\forall x \, \bigl( T x \mathrel{\mathbf{mr}} A(x, Y x) \bigr)$. Evidence for the conclusion is a function $Y'$ together with evidence $T'$ for $\forall x \, A(x, Y' x)$, and this means $\forall x \, \bigl( T' x \mathrel{\mathbf{mr}} A(x, Y' x) \bigr)$. So $Y' = Y$ and $T' = T$ are right.
2. Let $a$ realize $\forall x \, \exists y \, A(x, y)$. Then $\varphi_a(x)$ is defined for each $x$, its first part $y$ is a number, and its second part realizes $A(\bar{x}, \bar{y})$. Let $e = \Lambda x . \, (\varphi_a(x))_0$. It can be computed from $a$. Program $e$ halts on each $x$. So a search finds the code $s(x)$ of its run, and $U(s(x)) = (\varphi_a(x))_0$. The number 0 realizes the true equation $\mathrm{Run}(e, x, s(x))$. So the number
$$ \bigl\langle e , \ \Lambda x . \, \langle s(x), \langle 0, (\varphi_a(x))_1 \rangle \rangle \bigr\rangle $$
realizes the conclusion, and it can be computed from $a$. For an instance with parameters put $\Lambda$ for the parameters in front.

3. If $\mathsf{HA}$ with finitely many sentences of the scheme proved $\bot$, then @thm:dial-realizability would give a realizer of $\bot$ from their realizers. In $\mathsf{PA}$ let $A(x, y)$ be the formula "$y = 0$ and $x$ halts on $x$, or $y = 1$ and $x$ does not halt on $x$". $\mathsf{PA}$ proves $\forall x \, \exists y \, A(x, y)$. With the thesis there would be a program that decides the halting problem. The proof of @thm:halt-halting refutes this, and it can be written down in $\mathsf{PA}$.
:::

::: solution exr:dial-markov-modified
Evidence for $\exists s \, \mathrm{Run}(e, e, s)$ is a number $s$ with $\mathrm{Run}(e, e, s)$. The evidence for the double negation is the empty list, and the claim is that it is not the case that all $s$ fail. So a modified realizer is a closed term $t$ of type $\mathbb{N} \to \mathbb{N}$ with
$$ \forall e \; \bigl( \neg \forall s \, \neg \mathrm{Run}(e, e, s) \rightarrow \mathrm{Run}(e, e, t e) \bigr) . $$
Suppose that $\mathsf{HA}^\omega$ proves this for a term $t$. Then it is true in the standard model. So program $e$ halts on $e$ if and only if $\mathrm{Run}(e, e, t e)$ holds. The value $t e$ can be computed by steps from the term, and $\mathrm{Run}$ can be decided. This would decide the halting problem, against @thm:halt-halting.

If $\mathsf{HA}^\omega$ with the two principles proved the sentence, then @thm:dial-modified would give such a term. And each theorem of $\mathsf{HA}$ is a theorem of $\mathsf{HA}^\omega$.
:::

::: solution exr:dial-closed-or
By @thm:dial-realizability some number $e$ realizes $A \vee B$, and the proof computes $e$ from the derivation. If $(e)_0 = 0$, then $(e)_1$ realizes $A$. If not, then $(e)_1$ realizes $B$. The program computes $e$ and looks at $(e)_0$. This does not say that $\mathsf{HA}$ proves the sentence that it chooses. For this see @exr:dial-disjunction-property.
:::

::: solution exr:dial-disjunction-property

1. Induction on $A$. A true equation is a theorem, since $\mathsf{HA}$ can compute both sides. No number has $e \Vdash \bot$. For $\wedge$, $\vee$ and $\exists$ use the hypothesis and an introduction rule. For $\rightarrow$ and $\forall$ it is part of the definition.
2. The functions are the same as before. Let $a_i \Vdash A_i(\bar{\vec{n}})$. By part 1 $\mathsf{HA} \vdash A_i(\bar{\vec{n}})$. So whenever a derivation has these open assumptions, its conclusion for the numbers $\vec{n}$ is a theorem of $\mathsf{HA}$. This is what we have to check in three places. In $\rightarrow$-introduction we need $\mathsf{HA} \vdash (A \rightarrow B)(\bar{\vec{n}})$, in $\forall$-introduction $\mathsf{HA} \vdash \forall x \, A(x)$ for the values $\vec{n}$, and for the axioms with $\rightarrow$ that they are theorems. The remark on terms holds, since $\mathsf{HA} \vdash t = \bar{n}$ if $n$ is the value of $t$. In the rule for $\bot$ there are again no numbers $\vec{a}$ of the required kind. In all other cases the argument is the old one with $\Vdash$ in the place of $\mathbf{r}$.
3. Let $\mathsf{HA} \vdash A \vee B$. By part 2 some $e$ has $e \Vdash A \vee B$. If $(e)_0 = 0$, then $(e)_1 \Vdash A$, and by part 1 $\mathsf{HA} \vdash A$. If not, then $\mathsf{HA} \vdash B$. The *existence property*: if $\mathsf{HA} \vdash \exists x \, A(x)$ for a sentence, then $\mathsf{HA} \vdash A(\bar{n})$ for some $n$. Take $n = (e)_0$.
4. Take a sentence $G$ such that $\mathsf{PA}$ proves neither $G$ nor $\neg G$ (@cor:inc-rosser). But $\mathsf{PA} \vdash G \vee \neg G$.
:::

::: solution exr:dial-fast-terms

1. Take $G = \lambda g . \lambda n . \, R_{\mathbb{N}} \, n \, (\lambda k . \lambda r . \, g r) \, (S n)$. By induction on $j$ the term $R_{\mathbb{N}} \, n \, (\lambda k . \lambda r . \, g r) \, \underline{j}$ has the value $g^j(n)$. So $G g n = g^{n + 1}(n)$. With $F_0 = \lambda n . \, S n$ the term for $F_2$ is $G (G F_0)$. We have $F_1(n) = 2n + 1$, and $F_2(3) = F_1^4(3)$ runs through $3, 7, 15, 31, 63$. So $F_2(3) = 63$.
2. $\lambda k . \, R_{\mathbb{N} \to \mathbb{N}} \, F_0 \, (\lambda j . \, G) \, k$. The recursion runs over functions, so it uses the recursor for the type $\mathbb{N} \to \mathbb{N}$. The function is not primitive recursive, since for each primitive recursive $p$ there is a $k$ such that $F_k(n) > p(n)$ for all large $n$ (Chapter 5).
3. Let $H = \lambda g . \lambda n . \, R_{\mathbb{N}} \, (g \, \underline{1}) \, (\lambda k . \lambda r . \, g r) \, n$ and $\operatorname{ack} = \lambda m . \, R_{\mathbb{N} \to \mathbb{N}} \, (\lambda n . \, S n) \, (\lambda k . \, H) \, m$. The term $\operatorname{ack} \, 0 \, n$ goes to $S n$. The term $\operatorname{ack} (S m)$ goes to $H (\operatorname{ack} \, m)$. So $\operatorname{ack} (S m) \, 0$ goes to $\operatorname{ack} \, m \, \underline{1}$, and $\operatorname{ack} (S m) (S n)$ goes to $\operatorname{ack} \, m \, \bigl( \operatorname{ack} (S m) \, n \bigr)$. These are the three equations, and they determine the function by induction on $m$ and then on $n$. A test in the package `extract` checks the values $\operatorname{ack}(2, 3) = 9$ and $\operatorname{ack}(3, 3) = 61$ and the first four values of $F_2$.
:::

::: solution exr:dial-friedman-limit

1. Assume $\neg B(e)$. If $\mathrm{Run}(e, e, s)$ held for some $s$, then $y = s$ would satisfy $\forall z \, P$, and $B(e)$ would follow. So $\neg \mathrm{Run}(e, e, s)$ for each $s$. But then $P$ holds for $y = 0$ and each $z$, since its premise is false. So $B(e)$ again, a contradiction.
2. By @lem:dial-friedman $\mathsf{HA}$ proves $(\neg \neg B)^C$, and this is $(B^C \rightarrow C) \rightarrow C$. We would need the implication $B^C \rightarrow C$. By part 3 of the lemma $B^C$ is equivalent to $\exists y \, \forall z \, (P \vee C)$, up to the names of the bound variables. So the implication needed is $\exists y \, \forall z \, (P \vee C) \rightarrow C$.
3. If $\mathsf{HA}$ proved this implication, then it would prove $C = B(e)$ and then $\forall e \, B(e)$. By @cor:dial-church-rule there would be a computable function $f$ such that $\forall z \, (\mathrm{Run}(\bar{e}, \bar{e}, z) \rightarrow \mathrm{Run}(\bar{e}, \bar{e}, \overline{f(e)}))$ is realized for each $e$. For each $z$ the formula under $\forall z$ has no quantifiers and is realized, so it is true. Then $e$ halts on $e$ if and only if $\mathrm{Run}(e, e, f(e))$, and we could decide the halting problem.

For one quantifier we went from $\exists y \, (P \vee C)$ to $\exists y \, P \vee C$. This is correct in intuitionistic logic. Now we would have to go from $\forall z \, (P \vee C)$ to $\forall z \, P \vee C$. A proof of the first formula may choose $P$ for some $z$ and $C$ for others, and it does not know in advance if $C$ will ever be chosen. In classical logic one asks "is there a $z$ with $\neg P$?", and this question has no computable answer.
:::

::: solution exr:dial-rising

1. The sequence rises, so $c \ge a_{m_r} - a_{n_1} \ge \sum_i (a_{m_i} - a_{n_i}) \ge r / k$. The gaps between the moves only add something. For $a_n = \min(n / k, c)$ the pairs $n, n + 1$ with $n < ck$ are $ck$ moves.
2. Suppose that all pairs $h^j(0), h^{j + 1}(0)$ with $0 \le j \le ck$ are moves. This is a list of $ck + 1$ moves, one after the other, against part 1. If $g(n) = 0$, the pair $n, n$ is no move, since the difference is 0.
3. $\Phi = \lambda c . \lambda k . \lambda g . \, R_{\mathbb{N}} \, 0 \, (\lambda i . \lambda n . \, n + g n) \, (c \cdot k)$, with the terms for $+$ and $\cdot$.
4. Let $h^*(n) = n + g^*(n)$. It does not fall, and $h(n) \le h^*(n)$. By induction on $j$ we get $h^j(0) \le (h^*)^j(0)$: if this holds for $j$, then $h(h^j(0)) \le h^*(h^j(0)) \le h^*((h^*)^j(0))$. So the good number from part 2 is at most $\Phi \, c \, k \, g^*$.
5. Let $a_n = 0$ for $n \le N$ and $a_n = 1$ for $n > N$, and let $g(n) = N + 1$. For $n \le N$ the window from $n$ to $n + N + 1$ contains the jump, and $a_{n + g(n)} - a_n = 1 \ge 1/2$. So the function $g$ must be an argument of the bound.
:::

::: solution exr:dial-division
*The proof.* For $x = 0$ take $q = 0$ and $r = 0$. Suppose that $x = q (b + 1) + r$ and $r \le b$. If $r = b$, then $x + 1 = (q + 1)(b + 1) + 0$. If $r \ne b$, then $x + 1 = q (b + 1) + (r + 1)$ and $r + 1 \le b$.

*The functions.* The induction becomes a recursion for the pair, and the decision $r = b$ becomes a case distinction:
$$ q(0) = r(0) = 0 , \qquad \bigl( q(x + 1), \, r(x + 1) \bigr) = \begin{cases} \bigl( q(x) + 1, \, 0 \bigr) & \text{if } r(x) = b , \\ \bigl( q(x), \, r(x) + 1 \bigr) & \text{if not.} \end{cases} $$
For $x = 23$ and $b = 4$ the pair is $(4, 3)$, since $23 = 4 \cdot 5 + 3$.

*The derivation.* This is the proof in the package `extract`.

```go file=examples/F13/extract/proofs.go region=division
// Division proves: for all x there are q and r with x = q(b + 1) + r and
// r <= b. In the step, r = b starts a new multiple of b + 1.
func Division(b *Term) *Deriv {
    x, q, r, t := newVar("x", Nat), newVar("q", Nat), newVar("r", Nat), newVar("t", Nat)
    body := func(x, q, r *Term) *Formula {
        return Conj(Equal(x, Add(Mul(q, S(b)), r)), LessEq(r, b))
    }
    inner := func(x, q *Term) *Formula { return Exists(r, body(x, q, r)) }
    claim := func(x *Term) *Formula { return Exists(q, inner(x, q)) }
    pair := func(x, q, r *Term, d *Deriv) *Deriv {
        return Witness(claim(x), q, Witness(inner(x, q), r, d))
    }
    zero := pair(O, O, O, ByFact(body(O, O, O)))
    full := Equal(r, b)
    c := Assume("c", body(x, q, r))
    next := pair(S(x), S(q), O,
        Use(ByFact(Then(body(x, q, r), Then(full, body(S(x), S(q), O)))), c, Assume("y", full)))
    same := pair(S(x), q, S(r),
        Use(ByFact(Then(body(x, q, r), Then(Not(full), body(S(x), q, S(r))))), c, Assume("n", Not(full))))
    step := Take(Assume("ih", claim(x)), q, "i", Take(Assume("i", inner(x, q)), r, "c",
        Either(ByCases(full), "y", next, "n", same)))
    return Gen(t, Induct(claim(x), x, zero, "ih", step, t))
}
```

The program returns two terms with the free variable $b$. A test evaluates them for all $x < 40$ and all $b < 9$ and compares them with the quotient and the remainder that Go computes. The leaves of the derivation are the three facts of the proof and the decision $r = b$. The program tests them, and we have proved them above.
:::

::: solution exr:dial-lean-implication
The file below was checked with Lean 4 and Mathlib. It has no `sorry` and uses only the standard axioms of Lean.

```lean
import Mathlib

theorem dialectica_implication {U X V Y : Type*} [Nonempty X] [Nonempty V]
    (A : U → X → Prop) (B : V → Y → Prop) :
    ((∃ u, ∀ x, A u x) → ∃ v, ∀ y, B v y) ↔
      ∃ (F : U → V) (G : U → Y → X), ∀ u y, A u (G u y) → B (F u) y := by
  classical
  constructor
  · intro h
    have step : ∀ u, ∃ v, ∀ y, ∃ x, A u x → B v y := by
      intro u
      by_cases hu : ∀ x, A u x
      · obtain ⟨v, hv⟩ := h ⟨u, hu⟩
        exact ⟨v, fun y => ⟨Classical.arbitrary X, fun _ => hv y⟩⟩
      · obtain ⟨x, hx⟩ := not_forall.mp hu
        exact ⟨Classical.arbitrary V, fun _ => ⟨x, fun hA => absurd hA hx⟩⟩
    choose F G hFG using step
    exact ⟨F, G, hFG⟩
  · rintro ⟨F, G, h⟩ ⟨u, hu⟩
    exact ⟨F u, fun y => h u y (hu (G u y))⟩
```

The direction from right to left uses no classical logic. If `u` is a witness of the premise, then `F u` is one of the conclusion, and `G u y` is the only place at which the premise is used. The other direction asks if `∀ x, A u x` holds. In the first case `h` gives `v` (independence of the premise), and in the second case we get an `x` with `¬ A u x` (Markov's principle). The tactic `choose` is the axiom of choice. These are the three principles of @eq:dial-principles.
:::
