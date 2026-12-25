---
title: The axioms with Boolean values
---

Let $\sigma$ and $\tau$ be the names of @ex:fpax-membership. What is the set of all $x \in \tau$ with $x \ne \sigma$? In the world $a$ we have $\sigma = 1$ and $\tau = \{\emptyset\}$, so it is $\{\emptyset\}$. In the world $b$ we have $\sigma = \emptyset$ and $\tau = \{\emptyset, 1\}$, so it is $\{1\}$. One name must stand for both sets. The rule is: keep each entry of $\tau$, and make its value smaller. The entry $(\emptyset, 1)$ gets the value $1 \wedge \lVert \emptyset \ne \sigma \rVert = a$, and $(\check{1}, b)$ gets $b \wedge \lVert \check{1} \ne \sigma \rVert = b \wedge b = b$. The name is $\{(\emptyset, a), (\check{1}, b)\}$, and it is right in both worlds.

This section shows that each axiom of ZFC has the value $1$, by such names. Before that we need to know that the value $1$ is worth something.

## Derivations keep values

::: theorem thm:fpax-boolean-soundness (Soundness with Boolean values)
Let $\Gamma$ be a set of formulas and let $\Gamma \vdash \varphi$ by the rules of Section 12.3. Put a $\mathbb{B}$-name in the place of each free variable. If $z \in \mathbb{B}$ satisfies $z \le \lVert \psi \rVert$ for each $\psi \in \Gamma$, then $z \le \lVert \varphi \rVert$. In particular, if each $\psi \in \Gamma$ has the value $1$, then $\varphi$ has the value $1$.
:::

::: proof
We use induction on the derivation, for all $z$ and all choices of names at once. There is one case for each rule. Let $z \le \lVert \psi \rVert$ for all $\psi \in \Gamma$.

*ax.* The formula $\varphi$ is in $\Gamma$.

*impI.* The element $z \wedge \lVert \varphi \rVert$ is below the values of all formulas in $\Gamma, \varphi$. So $z \wedge \lVert \varphi \rVert \le \lVert \psi \rVert$, and by @eq:fpax-implies $z \le \lVert \varphi \to \psi \rVert$.

*impE.* From $z \le (\lVert \varphi \rVert \Rightarrow \lVert \psi \rVert)$ and $z \le \lVert \varphi \rVert$ we get $z = z \wedge \lVert \varphi \rVert \le \lVert \psi \rVert$.

*raa.* The element $z \wedge \neg \lVert \varphi \rVert$ is below the values of all formulas in $\Gamma, \neg \varphi$. So it is below $\lVert \bot \rVert = 0$. Hence $z \le \lVert \varphi \rVert$.

*allI.* Let $\tau$ be any name, and put it in the place of the new variable $x$. The formulas of $\Gamma$ do not contain $x$, so their values stay the same. The hypothesis gives $z \le \lVert \varphi(\tau) \rVert$. So $z$ is below the meet over all $\tau$.

*allE.* The meet $\lVert \forall x\, \varphi(x) \rVert$ is below $\lVert \varphi(\tau) \rVert$, where $\tau$ is the name at the variable $y$.

*eqI.* This is part 1 of @prop:fpax-bvm-equality.

*eqE.* Let $\sigma$ and $\tau$ be the names at $x$ and $y$. Then $z \le \lVert \sigma = \tau \rVert \wedge \lVert \varphi(\sigma) \rVert \le \lVert \varphi(\tau) \rVert$ by part 6 of the proposition.
:::

The proof uses only the laws of equality and no property of names. So it holds for any collection of objects with two functions for $=$ and $\in$ that satisfy the laws 1 to 5. The Lean text in the solutions states it in this form (the answer to @chk:fpax-syntax), and Lean accepts it with the same eight cases.

What kind of theorem is this? For $\mathbf{V}^{\mathbb{B}}$ in ZFC the names form a class, and there is no single function $\varphi \mapsto \lVert \varphi \rVert$. So the theorem is a schema: for each derivation that you write down, ZFC proves the claim. In type theory the names form a *type* in the next universe, there is one function for all formulas, and there is one theorem. This is the reason why a proof assistant likes the method.

::: corollary cor:fpax-independence (Independence with Boolean values)
Let $\varphi$ be a sentence of set theory. Suppose that ZFC proves: there is a complete Boolean algebra $\mathbb{B}$ with $\lVert \varphi \rVert \ne 1$ in $\mathbf{V}^{\mathbb{B}}$. If ZFC is consistent, then ZFC does not prove $\varphi$.
:::

::: proof
Suppose that there is a derivation of $\varphi$ from ZFC. It uses finitely many axioms. Argue in ZFC. By the hypothesis there is a $\mathbb{B}$ with $\lVert \varphi \rVert \ne 1$. By @thm:fpax-bvm-zfc below, each of the finitely many axioms has the value $1$. By @thm:fpax-boolean-soundness, $\lVert \varphi \rVert = 1$. So ZFC proves a contradiction.
:::

Compare this with @thm:fnam-consistency. There a finite list of axioms gets a countable transitive model $M$, and we need reflection, the collapse and a generic filter. Here we need none of them. No model of ZFC occurs, not even of a finite part. The price is that no statement is "true" any more. It only has a value.

## Check names

For a set $x$ let $\check{x} = \{(\check{y}, 1) : y \in x\}$. These names bring the sets of $\mathbf{V}$ into $\mathbf{V}^{\mathbb{B}}$.

::: lemma lem:fpax-check (Values of check names)
Let $\varphi(x_1, \dots, x_n)$ be a $\Delta_0$ formula, and let $x_1, \dots, x_n$ be sets. If $\varphi(x_1, \dots, x_n)$ is true, then $\lVert \varphi(\check{x}_1, \dots, \check{x}_n) \rVert = 1$. If it is false, then the value is $0$.
:::

::: proof
For $x = y$ and $x \in y$ we use induction on the larger rank. The value of $\check{z} \in \check{y}$ is the join of the $\lVert \check{z} = \check{w} \rVert$ with $w \in y$. For $z \in x$ the hypothesis says that these are $0$ or $1$, and $1$ exactly for $w = z$. So the value is $1$ if $z \in y$, and $0$ otherwise. Hence $\lVert \check{x} \subseteq \check{y} \rVert$ is $1$ if $x \subseteq y$, and $0$ otherwise. This gives the claim for $x = y$, by extensionality in $\mathbf{V}$, and then for $x \in y$. The elements $0$ and $1$ are closed under $\Rightarrow$, and the quantifier $\forall u \in \check{x}$ is a meet over the names $\check{u}$ with $u \in x$, by @lem:fpax-bounded.
:::

## Each axiom has the value 1

The next theorem is a schema: one theorem for each axiom.

::: theorem thm:fpax-bvm-zfc (ZFC in the Boolean-valued model)
For each axiom $\varphi$ of ZFC, ZFC proves: $\lVert \varphi \rVert = 1$ in $\mathbf{V}^{\mathbb{B}}$, for each complete Boolean algebra $\mathbb{B}$ with $0 \ne 1$.
:::

To show that "there is an $x$ with $\psi(x)$" has the value $1$ it is enough to find one name $\rho$ with $\lVert \psi(\rho) \rVert = 1$. For "if $\varphi$, then $\psi$" we show $\lVert \varphi \rVert \le \lVert \psi \rVert$. For the proof we fix names for the parameters. By @thm:fpax-boolean-soundness we can use each logical consequence of what we have shown. The proof is long because there are nine axioms, and on a first reading you can take separation, power set and replacement.

::: proof
*Extensionality.* Let $\sigma, \tau$ be names, and let $c = \lVert \forall x\, (x \in \sigma \leftrightarrow x \in \tau) \rVert$. For $(\pi, a) \in \sigma$ we have $c \wedge a \le c \wedge \lVert \pi \in \sigma \rVert \le \lVert \pi \in \tau \rVert$. So $c \le \lVert \sigma \subseteq \tau \rVert$, and in the same way $c \le \lVert \tau \subseteq \sigma \rVert$. Hence $c \le \lVert \sigma = \tau \rVert$.

*Pairing.* Let $\rho = \{(\sigma, 1), (\tau, 1)\}$. Then $\lVert \xi \in \rho \rVert = \lVert \xi = \sigma \rVert \vee \lVert \xi = \tau \rVert$ for each name $\xi$.

*Separation.* Let $\sigma$ be a name and $\varphi(x)$ a formula, perhaps with names in it. Let
$$ \rho = \{(\pi, a \wedge \lVert \varphi(\pi) \rVert) : (\pi, a) \in \sigma\} . $$ {#eq:fpax-separation}
This is a set, by replacement in $\mathbf{V}$ for the definable function $\pi \mapsto \lVert \varphi(\pi) \rVert$. For each name $\xi$, part 6 of @prop:fpax-bvm-equality gives $\lVert \xi = \pi \rVert \wedge \lVert \varphi(\pi) \rVert = \lVert \xi = \pi \rVert \wedge \lVert \varphi(\xi) \rVert$. So
$$ \lVert \xi \in \rho \rVert = \bigvee_{(\pi, a) \in \sigma} a \wedge \lVert \varphi(\pi) \rVert \wedge \lVert \xi = \pi \rVert = \lVert \xi \in \sigma \rVert \wedge \lVert \varphi(\xi) \rVert . $$
This is the axiom.

*Union.* The name is $\{(\rho, a \wedge b) : (\pi, a) \in \sigma,\ (\rho, b) \in \pi\}$. The calculation is @exr:fpax-union.

*Power set.* Let $\sigma$ be a name, and let $D = \operatorname{dom}(\sigma)$. Each function $\chi: D \to \mathbb{B}$ is itself a name, the set of the pairs $(\pi, \chi(\pi))$. Let $\Pi$ be the set of the pairs $(\chi, 1)$ for all these $\chi$. For a name $\tau$ let $\chi_\tau(\pi) = \lVert \pi \in \tau \rVert$. We claim
$$ \lVert \tau \subseteq \sigma \rVert \le \lVert \tau = \chi_\tau \rVert . $$
For $\pi \in D$ the entry $(\pi, \lVert \pi \in \tau \rVert)$ of $\chi_\tau$ gives $\lVert \pi \in \tau \rVert \Rightarrow \lVert \pi \in \tau \rVert$, which is $1$. So $\lVert \chi_\tau \subseteq \tau \rVert = 1$. For the other direction let $c = \lVert \tau \subseteq \sigma \rVert$ and $(\xi, b) \in \tau$. Then $c \wedge b \le \lVert \xi \in \sigma \rVert \wedge \lVert \xi \in \tau \rVert$, and
$$ \lVert \xi \in \sigma \rVert \wedge \lVert \xi \in \tau \rVert \le \bigvee_{\pi \in D} \lVert \xi = \pi \rVert \wedge \lVert \xi \in \tau \rVert \le \bigvee_{\pi \in D} \lVert \xi = \pi \rVert \wedge \lVert \pi \in \tau \rVert = \lVert \xi \in \chi_\tau \rVert . $$
So $c \le \lVert \tau \subseteq \chi_\tau \rVert$, and the claim holds. Since $(\chi_\tau, 1) \in \Pi$, we get $\lVert \tau \subseteq \sigma \rVert \le \lVert \tau \in \Pi \rVert$. So $\Pi$ contains all subsets of $\sigma$ with the value $1$. Separation then gives the set of exactly the subsets.

*Infinity.* "The set $x$ is inductive" (@def:zfc-inductive) can be written with bounded quantifiers only. By @lem:fpax-check, $\check{\omega}$ is inductive with the value $1$.

*Replacement.* We show more. For a name $\sigma$ and a formula $\varphi(x, y)$ there is a name $\kappa$ with
$$ \lVert \forall x \in \sigma\, \bigl( \exists y\, \varphi(x, y) \to \exists y \in \kappa\ \varphi(x, y) \bigr) \rVert = 1 . $$
Let $\pi \in \operatorname{dom}(\sigma)$. The values $\lVert \varphi(\pi, \tau) \rVert$, for all names $\tau$, form a subset $S_\pi$ of $\mathbb{B}$. For each $v \in S_\pi$ there is a least ordinal $\alpha(\pi, v)$ such that some name of level $\alpha(\pi, v)$ gives this value. By replacement in $\mathbf{V}$ the ordinals $\alpha(\pi, v)$ form a set. Let $\alpha^*$ be an ordinal above all of them. The names of level at most $\alpha^*$ form a set, by recursion on the level. Let $\kappa$ be the set of all pairs $(\tau, 1)$ with such a $\tau$. Then all values in $S_\pi$ occur in $\kappa$. So
$$ \lVert \exists y\, \varphi(\pi, y) \rVert = \bigvee S_\pi = \bigvee_{\tau \in \operatorname{dom}(\kappa)} \lVert \varphi(\pi, \tau) \rVert = \lVert \exists y \in \kappa\ \varphi(\pi, y) \rVert $$
by @lem:fpax-bounded, and the claim follows. If $\varphi$ is a function on $\sigma$, then the set of the values is a subset of $\kappa$, and separation gives it. So the axiom is a logical consequence.

*Foundation.* Suppose that $c$ is a nonzero value of the statement "$\sigma$ has an element, and no element of $\sigma$ is disjoint from $\sigma$". Among the names $\pi$ with $c \wedge \lVert \pi \in \sigma \rVert \ne 0$ there is one of least level. An element of $\pi$ in $\sigma$ would give a name of smaller level with the same property. The details are @exr:fpax-foundation.

*Choice.* Let $\sigma$ be a name. By the axiom of choice in $\mathbf{V}$ there are an ordinal $\lambda$ and a function $h$ from $\lambda$ onto $\operatorname{dom}(\sigma)$; if $\sigma$ is empty there is nothing to do. For names $\pi, \rho$ let $\operatorname{op}(\pi, \rho)$ be the name of the ordered pair, built by pairing three times. Let
$$ f = \{(\operatorname{op}(\check{\alpha}, h(\alpha)), 1) : \alpha < \lambda\} . $$
Then $f$ is a function on $\check{\lambda}$ with the value $1$. Indeed, two entries of $f$ with $\alpha \ne \beta$ have different first parts with the value $1$, since $\lVert \check{\alpha} = \check{\beta} \rVert = 0$ by @lem:fpax-check. For $(\pi, a) \in \sigma$ there is an $\alpha$ with $h(\alpha) = \pi$, so $\pi$ is a value of $f$ with the value $1$. By the same lemma, $\check{\lambda}$ is an ordinal with the value $1$. So the sentence "each set is contained in the image of an ordinal under a function" has the value $1$. It implies the axiom of choice, by the axioms above: let $x$ be a set of nonempty sets, and let $f$ map an ordinal to a set that contains $\bigcup x$. Then choose in each $y \in x$ the element $f(\alpha)$ with the least $\alpha$.
:::

The proof shows what each axiom of $\mathbf{V}$ is used for. Replacement and choice in $\mathbf{V}^{\mathbb{B}}$ come from replacement and choice in $\mathbf{V}$. The names of the power set need that the functions from $D$ to $\mathbb{B}$ form a set, so $\mathbb{B}$ must be a set.

::: example ex:fpax-separation (The name of a comprehension)
At the start of this section we found $\rho = \{(\emptyset, a), (\check{1}, b)\}$ for the set of all $x \in \tau$ with $x \ne \sigma$. This is @eq:fpax-separation. As a test, compute $\lVert \sigma \in \rho \rVert$. It must be $0$:
$$ \lVert \sigma \in \rho \rVert = (a \wedge \lVert \sigma = \emptyset \rVert) \vee (b \wedge \lVert \sigma = \check{1} \rVert) = (a \wedge b) \vee (b \wedge a) = 0 . $$
But $\sigma \in \tau$ has the value $b$. The formula $x \ne \sigma$ has removed it.
:::

## Is there always a witness?

A join can be larger than each of its members. So $\lVert \exists x\, \varphi(x) \rVert = 1$ does not say at once that one name $\tau$ has $\lVert \varphi(\tau) \rVert = 1$. For all names together it is true.

::: lemma lem:fpax-maximum (Maximum principle)
For each formula $\varphi(x)$, perhaps with names in it, there is a $\mathbb{B}$-name $\tau$ with $\lVert \varphi(\tau) \rVert = \lVert \exists x\, \varphi(x) \rVert$.
:::

The idea is to cut the join into disjoint pieces, to take one good name for each piece, and to glue the names together. Two choices are made in $\mathbf{V}$, so the lemma uses the axiom of choice there. The proof is @exr:fpax-maximum. We have not used the lemma above, and we do not need it for CH. Section 5.7 has the same principle for the relation $\Vdash$, and there it is used often.

::: check chk:fpax-bvm-zfc
1. Which rule of the calculus uses that $\lVert \neg \neg \varphi \rVert = \lVert \varphi \rVert$? What would be lost for an algebra without this law?
2. Let $\sigma = \{(\emptyset, a)\}$. List the four names $\chi: \operatorname{dom}(\sigma) \to \mathbb{B}$ over the algebra $\{0, a, b, 1\}$. For which of them is $\lVert \chi \subseteq \sigma \rVert = 1$?
3. In the proof for replacement, why do we take the least ordinal and not a name?
4. A student says: "@cor:fpax-independence proves that ZFC is consistent, since $\lVert \bot \rVert = 0 \ne 1$." What is wrong?
:::
