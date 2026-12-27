---
title: Numbers as evidence
---

What is evidence for the sentence $E$ of @eq:dial-even? For each $x$ it must tell us a side, "even" or "odd", and a number $y$ that is the half. A program can do this. In 1945 Kleene took this literally: evidence is a number, and evidence for "for all" and for "if, then" is the number of a program.

## The definition

Let $\langle a, b \rangle$ be the code of a pair of numbers and $(c)_0$, $(c)_1$ the two parts of $c$, all given by primitive recursive functions. As in F5, $\varphi_e$ is the partial function that program number $e$ computes. "$\varphi_e(a)$ realizes $B$" includes the claim that $\varphi_e(a)$ is defined.

::: definition def:dial-realizability (Realizability) {lean="none: planned in math3-lean on Nat.Partrec.Code"}
Let $A$ be a sentence in the language of $\mathsf{HA}$ and $e$ a number. The relation "$e$ **realizes** $A$", in signs $e \mathrel{\mathbf{r}} A$, is defined by recursion on the number of connectives and quantifiers in $A$.

1. $e \mathrel{\mathbf{r}} (t = u)$ if the equation $t = u$ is true, and $e \mathrel{\mathbf{r}} \bot$ for no $e$.
2. $e \mathrel{\mathbf{r}} (A \wedge B)$ if $(e)_0 \mathrel{\mathbf{r}} A$ and $(e)_1 \mathrel{\mathbf{r}} B$.
3. $e \mathrel{\mathbf{r}} (A \vee B)$ if $(e)_0 = 0$ and $(e)_1 \mathrel{\mathbf{r}} A$, or $(e)_0 \ne 0$ and $(e)_1 \mathrel{\mathbf{r}} B$.
4. $e \mathrel{\mathbf{r}} (A \rightarrow B)$ if for each number $a$ with $a \mathrel{\mathbf{r}} A$ the number $\varphi_e(a)$ realizes $B$.
5. $e \mathrel{\mathbf{r}} \forall x \, A(x)$ if for each number $n$ the number $\varphi_e(n)$ realizes $A(\bar{n})$.
6. $e \mathrel{\mathbf{r}} \exists x \, A(x)$ if $(e)_1 \mathrel{\mathbf{r}} A(\bar{n})$ for $n = (e)_0$.

A formula $A(x_1, \dots, x_k)$ is *realized* if there is a total computable function $g \colon \mathbb{N}^k \to \mathbb{N}$ such that $g(\vec{n})$ realizes $A(\bar{n}_1, \dots, \bar{n}_k)$ for all $\vec{n}$. For a sentence this means that some number realizes it.
:::

A sentence $\neg A$ is $A \rightarrow \bot$. Clause 4 says that $e$ realizes $\neg A$ if no number realizes $A$, and then *each* number $e$ does. So a realizer of a negation carries no information. This fits what we saw in @ex:dial-even-negative.

::: example ex:dial-even-realizer (A program for "even or odd")
Clause 5 asks for a program that takes $x$ and gives a realizer of $\exists y \, (x = 2y) \vee \exists y \, (x = 2y + 1)$. By clauses 3 and 6 the output has the form $\langle s, \langle y, c \rangle \rangle$. Here $s$ is the side, $y$ is the witness, and $c$ realizes a true equation, so $c = 0$ will do. Let $\operatorname{rem}(x)$ be the remainder of $x$ after division by 2 and $\operatorname{half}(x)$ the quotient. Each program $e$ with
$$ \varphi_e(x) = \bigl\langle \operatorname{rem}(x), \langle \operatorname{half}(x), 0 \rangle \bigr\rangle $$
realizes $E$. For $x = 7$ it gives $\langle 1, \langle 3, 0 \rangle \rangle$: the number 7 is odd, and $7 = 2 \cdot 3 + 1$.
:::

@fig:dial-realizability compares the clauses with the two readings that come later.

::: figure fig:dial-realizability {fig=f13-dial-realizability width=1.0}
Evidence for each kind of formula, in the three readings of this chapter. The second column belongs to this section. In the third column (@sec:dial-modified) evidence has a type. In the last column (@sec:dial-interpretation) each claim has a witness and a challenge.
:::

## Each proof gives a program

We want to show that a derivation in $\mathsf{HA}$ contains a realizer. For this we need to write programs with variables. Let $t(\vec{n}, a)$ be a partial computable function. By the s-m-n theorem (@thm:halt-smn) there is a total computable function of $\vec{n}$, which we write $\Lambda a . \, t(\vec{n}, a)$, such that
$$ \varphi_{\Lambda a . \, t(\vec{n}, a)}(a) \simeq t(\vec{n}, a) . $$
It is the number of the program in which $\vec{n}$ is fixed. The sign $\simeq$ means that both sides are undefined or both are defined and equal.

::: theorem thm:dial-realizability (Theorems of Heyting arithmetic are realized) {lean="none: Mathlib has no intuitionistic arithmetic"}
Let $A_1, \dots, A_m \vdash_{\mathsf{HA}} B$, and let $\vec{x}$ be a list of variables that contains all free variables of $A_1, \dots, A_m$ and $B$. Then there is a partial computable function $t(\vec{n}, \vec{a})$ with this property: if $a_i \mathrel{\mathbf{r}} A_i(\bar{\vec{n}})$ for $i = 1, \dots, m$, then $t(\vec{n}, \vec{a})$ is defined and realizes $B(\bar{\vec{n}})$.

In particular, each theorem of $\mathsf{HA}$ is realized.
:::

::: proof
First a remark on terms. If a closed term $t$ has the value $n$, then $A(t)$ and $A(\bar{n})$ have the same realizers. This follows by induction on $A$, since clause 1 only looks at values.

Now we use induction on the derivation. We write $\vec{a}$ for realizers of the open assumptions and leave out $\vec{n}$ where it plays no role. A premise of a rule may have free variables that are not in $\vec{x}$. We give them the value 0. The hypothesis provides functions $t$, $t_1$, $t_2$ for the premises.

- *Assumption $A_i$.* Take $t(\vec{a}) = a_i$.
- *Rules for $\wedge$.* For the introduction take $\langle t_1, t_2 \rangle$. For the two eliminations take $(t)_0$ and $(t)_1$.
- *Rules for $\vee$.* For the introductions take $\langle 0, t \rangle$ and $\langle 1, t \rangle$. For the elimination let $t$ belong to the premise $A \vee B$, let $t_1(\vec{a}, b)$ belong to the derivation of $C$ from $A$, and $t_2(\vec{a}, b)$ to the one from $B$. Compute $t(\vec{a})$. If its first part is 0, compute $t_1(\vec{a}, (t)_1)$. If not, compute $t_2(\vec{a}, (t)_1)$. Only one of the two is computed, since the other one may be undefined.
- *Rules for $\rightarrow$.* If $t_1(\vec{a}, b)$ belongs to a derivation of $B$ from the open assumption $A$ and others, take $\Lambda b . \, t_1(\vec{a}, b)$ for $A \rightarrow B$. For the elimination take $\varphi_{t_1(\vec{a})}(t_2(\vec{a}))$. Clause 4 says that it is defined.
- *Rule for $\bot$.* If all $a_i$ realize their formulas, then by the hypothesis $t(\vec{a})$ realizes $\bot$. No number does this. So there are no such $\vec{a}$, and we can take the constant 0.
- *Rules for $\forall$.* If $t_1(\vec{n}, n, \vec{a})$ belongs to $A(x)$, where $x$ has the value $n$, take $\Lambda n . \, t_1(\vec{n}, n, \vec{a})$. This is correct for each $n$, since $x$ is not free in the open assumptions. For the elimination with the term $s$ take $\varphi_{t(\vec{a})}(s(\vec{n}))$, where $s(\vec{n})$ is the value of $s$, and use the remark on terms.
- *Rules for $\exists$.* If $t$ belongs to $A(s)$, take $\langle s(\vec{n}), t \rangle$. For the elimination let $t$ belong to $\exists x \, A(x)$ and $t_1(n, \vec{a}, b)$ to the derivation of $C$ from $A(x)$. Take $t_1((t)_0, \vec{a}, (t)_1)$.
- *Rules for equality.* For $s = s$ take 0. If $t_1$ belongs to $s = s'$ and $t_2$ to $A(s)$, take $t_2$: the equation is true, so the realizers of $A(s)$ and $A(s')$ are the same.
- *Axioms.* The defining equations are true, and 0 realizes them. The other two axioms have the form $P \rightarrow Q$ with an equation $P$, and whenever $P$ is true, each number realizes $Q$. So $\Lambda a . \, 0$ realizes them.
- *Induction.* Let $t_1(\vec{a})$ belong to $A(0)$ and $t_2(n, \vec{a}, b)$ to the derivation of $A(S(x))$ from $A(x)$. Define
$$ r(0, \vec{a}) = t_1(\vec{a}) , \qquad r(n + 1, \vec{a}) \simeq t_2(n, \vec{a}, r(n, \vec{a})) . $$ {#eq:dial-realizer-induction}
This function is partial computable. If the $\vec{a}$ are realizers, then $r(n, \vec{a})$ is defined and realizes $A(\bar{n})$ for each $n$, by induction on $n$. For the conclusion $A(s)$ take $r(s(\vec{n}), \vec{a})$.

For a theorem $B(\vec{x})$ without open assumptions the function $t(\vec{n})$ is total and shows that $B$ is realized.
:::

The proof is a table. Each rule of logic goes to a building block of a programming language: a pair, a branch, a function call and, for induction, a loop. This is the correspondence of Curry and Howard (F7, Chapter 3), now for arithmetic.

::: corollary cor:dial-church-rule (The rule of Church) {lean="none: Mathlib has no intuitionistic arithmetic"}
Let $\forall x \, \exists y \, A(x, y)$ be a sentence that $\mathsf{HA}$ proves. Then there are total computable functions $f$ and $g$ such that $g(n)$ realizes $A(\bar{n}, \overline{f(n)})$ for each $n$. If $A$ has no quantifiers, then $A(\bar{n}, \overline{f(n)})$ is true for each $n$.
:::

::: proof
Let $e$ realize the sentence. For each $n$ the number $c = \varphi_e(n)$ is defined, and $(c)_1$ realizes $A(\bar{n}, \bar{y})$ with $y = (c)_0$. So $f(n) = (\varphi_e(n))_0$ and $g(n) = (\varphi_e(n))_1$ are the functions we want. If $A$ has no quantifiers, then a realized sentence $A(\bar{n}, \bar{y})$ is true. If it were false, then $\mathsf{HA}$ would prove its negation by a computation (@lem:hilp-computes), and the negation would be realized. The two realizers together would give a realizer of $\bot$.
:::

The rule of Church usually says more: there is a program $e$ such that $\mathsf{HA}$ itself proves that $e$ finds a good $y$ for each $x$. The usual proof uses a form of realizability with truth, formalized in $\mathsf{HA}$.

For $\mathsf{PA}$ in the place of $\mathsf{HA}$ the corollary is false. $\mathsf{PA}$ proves that for each program $e$ there is a $y$ with "$y = 0$ and $e$ halts on $e$, or $y = 1$ and $e$ does not halt on $e$". A computable $f$ for this sentence would decide the halting problem.

## What Heyting arithmetic does not prove

Let $H(e)$ be the formula $\exists s \, \mathrm{Run}(e, e, s)$. It says that program $e$ halts on the input $e$ (Section 5.2).

::: corollary cor:dial-no-excluded-middle (Excluded middle fails) {lean="none: Mathlib has no intuitionistic arithmetic"}
$\mathsf{HA}$ does not prove the sentence $D = \forall e \, \bigl( H(e) \vee \neg H(e) \bigr)$. But $\mathsf{PA}$ proves it. Moreover, $\mathsf{HA}$ with the axiom $\neg D$ is consistent.
:::

::: proof
Suppose that a number $d$ realizes $D$. Then for each $e$ the number $c = \varphi_d(e)$ is defined. If $(c)_0 = 0$, then $(c)_1$ realizes $H(\bar{e})$. So its first part $s$ makes $\mathrm{Run}(e, e, s)$ true, and $e$ halts on $e$. If $(c)_0 \ne 0$, then $(c)_1$ realizes $\neg H(\bar{e})$, so no number realizes $H(\bar{e})$. If $e$ halted on $e$, then $\mathrm{Run}(e, e, s)$ would be true for some $s$. As a true sentence without quantifiers it is a theorem of $\mathsf{HA}$, so it has a realizer $a$, and $\langle s, a \rangle$ would realize $H(\bar{e})$. So $e$ does not halt on $e$. We see that $e \mapsto (\varphi_d(e))_0$ decides the halting problem, against @thm:halt-halting.

So no number realizes $D$, and by @thm:dial-realizability $\mathsf{HA}$ does not prove $D$. By clause 4 each number realizes $\neg D$. If $\neg D \vdash_{\mathsf{HA}} \bot$, then the theorem would give a realizer of $\bot$. Hence $\mathsf{HA}$ with $\neg D$ is consistent.
:::

::: pitfall pit:dial-realized-true (Realized is not the same as true)
The sentence $\neg D$ is realized, and it is false in the numbers. So "realized" does not mean "true". It means "true if all evidence must be computable". For sentences without $\rightarrow$, $\neg$ and $\forall$ the two agree. If you want both at once, change clause 4: a realizer of $A \rightarrow B$ must be as above, and in addition $A \rightarrow B$ must be true. @exr:dial-disjunction-property uses a stronger version, in which $\mathsf{HA}$ must prove $A \rightarrow B$.
:::

::: check chk:dial-realizability

1. Describe a realizer of $\forall x \, \exists y \, (y = x \cdot x)$.
2. Let $A$ be a false equation. Which numbers realize $A \rightarrow B$? Which clause gives the answer?
3. Where does the proof of @thm:dial-realizability use that a function may be partial?
:::
