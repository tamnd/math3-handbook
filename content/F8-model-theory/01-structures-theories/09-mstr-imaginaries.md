---
title: Sets as elements
---

A line through the origin of a plane is a set of points. In projective geometry the same line is a point of a new space. Model theory often makes this change: a class of an equivalence relation becomes an element. This section adds these elements to a structure and asks if they were needed.

## Lines as points

::: example ex:mstr-lines (Lines through the origin)
Let $K$ be a field, in the language with $+$ and $\cdot$. For pairs $x = (x_1, x_2)$ and $y = (y_1, y_2)$ in $K^2$ let
$$ \varepsilon(x, y) = \exists t \, (t \neq 0 \wedge y_1 = t \cdot x_1 \wedge y_2 = t \cdot x_2) . $$
This is an equivalence relation. The class of $(0, 0)$ has one element. The class of any other pair $x$ is the line through the origin and $x$, without the origin. For $K = \mathbb{F}_3$ there are 8 pairs different from $(0, 0)$, each line has 2 of them, and so there are 4 lines. In @fig:mstr-imaginary each class becomes one new point.
:::

::: figure fig:mstr-imaginary {fig=f8-mstr-imaginary width=0.95}
Below: the 8 nonzero pairs over $\mathbb{F}_3$. The pairs of one line have the same shape, and the filled ones are the pairs $(1, m)$ and $(0, 1)$. Above: the new sort of points, one for each line. The map $\pi_E$ sends a pair to its line. The class of $(0, 0)$ is left out.
:::

## A structure with all classes

Let $T$ be a set of $\mathcal{L}$-sentences. Take all $\mathcal{L}$-formulas $\varepsilon(x, y)$ without parameters, with $n$-tuples $x$ and $y$ for some $n \geq 1$, that define an equivalence relation on the $n$-tuples in each model of $T$. Let $\mathcal{E}$ be the set of these formulas. We write $E$ for the relation of $\varepsilon$ and $a/E$ for the class of $a$. For one structure $\mathfrak{M}$, take $T = \operatorname{Th}(\mathfrak{M})$. If $\mathfrak{M}$ is a model of $T$, both choices give the same relations $E$ on the tuples of $M$. If $\varepsilon$ defines an equivalence relation in $\mathfrak{M}$ but not in each model of $T$, replace it by the formula "$\varepsilon$ defines an equivalence relation and $\varepsilon(x, y)$, or it does not and $x = y$".

The structures of F2 have one universe. So we put all classes into the same universe and mark each kind with a predicate, which we call a *sort*. Many books use structures with several universes instead.

::: definition def:mstr-eq (Imaginary elements)
The language $\mathcal{L}^{\mathrm{eq}}$ is $\mathcal{L}$ with a new unary predicate $P$ and, for each $E \in \mathcal{E}$ on $n$-tuples, a new unary predicate $P_E$ and a new $n$-ary function symbol $\pi_E$. For a model $\mathfrak{M}$ of $T$ let $\mathfrak{M}^{\mathrm{eq}}$ be this $\mathcal{L}^{\mathrm{eq}}$-structure.

1. The universe is the disjoint union of $M$ and of the sets $M^n / E$ for all $E \in \mathcal{E}$.
2. $P$ is $M$ and $P_E$ is $M^n / E$. For $a \in M^n$, $\pi_E(a) = a / E$.
3. The symbols of $\mathcal{L}$ have on $M$ the same meaning as in $\mathfrak{M}$.
4. If not all arguments lie in $M$, a relation symbol of $\mathcal{L}$ is false, and a function symbol of $\mathcal{L}$ or $\pi_E$ returns its first argument.

The elements of $M$ are *real*. An **imaginary element** of $\mathfrak{M}$ is an element $a / E$ of $\mathfrak{M}^{\mathrm{eq}}$.
:::

::: lean def:mstr-eq
:::

Let $T^{\mathrm{eq}}$ be the set of the $\mathcal{L}^{\mathrm{eq}}$-sentences that say the following.

- $P$ is nonempty and closed under the functions of $\mathcal{L}$, and it contains the constants. The axioms of $T$ are true with all quantifiers restricted to $P$.
- The sets $P$ and $P_E$ are disjoint in pairs.
- $\pi_E$ maps $P^n$ onto $P_E$. For $x, y$ in $P$, $\pi_E(x) = \pi_E(y)$ holds if and only if $\varepsilon(x, y)$ does, with quantifiers restricted to $P$.
- Rule 4 holds.

If $\mathfrak{M}$ is a model of $T$, then $\mathfrak{M}^{\mathrm{eq}}$ is a model of $T^{\mathrm{eq}}$. Conversely, let $\mathfrak{K}$ be a model of $T^{\mathrm{eq}}$. The elements of $P$ form a model $\mathfrak{N}$ of $T$, the *real part* of $\mathfrak{K}$, and the elements in $P_E$ correspond to the classes in $N^n / E$. So $\mathfrak{K}$ is $\mathfrak{N}^{\mathrm{eq}}$, up to renaming, and perhaps some more elements that lie in no sort. By compactness no axiom can forbid them, because $\mathcal{E}$ is infinite. The next proof shows that no formula can use them.

::: proposition prop:mstr-eq-formulas (Formulas on classes are formulas on representatives)
Let $\varphi(z_1, \dots, z_k)$ be an $\mathcal{L}^{\mathrm{eq}}$-formula, and choose for each $i$ a sort $P_{E_i}$, with $E_i$ on $n_i$-tuples. Then there is an $\mathcal{L}$-formula $\varphi^*(x_1, \dots, x_k)$, where $x_i$ is an $n_i$-tuple, such that for each model $\mathfrak{K}$ of $T^{\mathrm{eq}}$ with real part $\mathfrak{N}$ and all $x_i \in N^{n_i}$,
$$ \mathfrak{K} \models \varphi(\pi_{E_1}(x_1), \dots, \pi_{E_k}(x_k)) \iff \mathfrak{N} \models \varphi^*(x_1, \dots, x_k) . $$
The same holds if some of the $z_i$ are in the sort $P$. Then $x_i$ is one variable, and it takes the place of $\pi_{E_i}(x_i)$.
:::

::: proof
By adding quantifiers we can assume that each atomic formula in $\varphi$ has one of the forms $z = z'$, $c = z$, $P(z)$, $P_E(z)$, $R(z, z', \dots)$ or $f(z, z', \dots) = z''$, where $f$ is in $\mathcal{L}$ or is some $\pi_E$. For example, $R(f(z))$ becomes $\exists z' \, (f(z) = z' \wedge R(z'))$. Let $F$ be a finite set of sorts that contains $P$, the chosen sorts, and all $P_E$ for which $P_E$ or $\pi_E$ occurs in $\varphi$. Call an element of $\mathfrak{K}$ *outside* if it is in no sort in $F$. There are infinitely many outside elements, because $\mathcal{E}$ is infinite and each sort has an element.

A *position* of some variables says for each of them which sort in $F$ it is in, or that it is outside, and it says which outside variables are equal. We claim: for each subformula $\psi$ of $\varphi$ and each position of its variables there is an $\mathcal{L}$-formula $\psi^*$ that decides $\psi$. Its variables are representatives of the variables of $\psi$ that are not outside. For elements in this position, $\psi$ is true in $\mathfrak{K}$ if and only if $\psi^*$ is true in $\mathfrak{N}$ for the representatives. The proposition is the case $\psi = \varphi$ with no outside variables. We use induction on $\psi$. For atomic $\psi$ the position leaves these cases.

- $z = z'$ in the same sort $P_E$ becomes $\varepsilon(x, x')$, and in $P$ it stays. In different sorts, or if one of the two variables is outside, it is false. For two outside variables the position decides.
- $P(z)$ and $P_E(z)$ are decided by the position. The formula $c = z$ stays if $z$ is in $P$, and it is false otherwise.
- $R(z, z', \dots)$ stays if all variables are in $P$, and it is false otherwise.
- $f(z, z', \dots) = z''$ is the formula $z = z''$ if some argument is not in $P$. Let all arguments be in $P$. For $f$ in $\mathcal{L}$ the formula stays if $z''$ is in $P$, and it is false otherwise. For $f = \pi_E$ it becomes $\varepsilon((z, z', \dots), x'')$ if $z''$ is in $P_E$, and it is false otherwise.

"True" and "false" are written as $\forall x \, (x = x)$ and its negation. For the connectives we combine the formulas. Now let $\psi = \exists z \, \chi$. The element $z$ has one of finitely many positions relative to the other variables. It is in one of the sorts in $F$, or equal to one of the outside variables, or outside and different from all of them. So $\psi^*$ is the disjunction of the formulas $\chi^*$ for these positions, with a quantifier $\exists x$ over a tuple of representatives if $z$ is in a sort in $F$. For the last position no quantifier is needed, since such an element always exists and $\chi^*$ does not depend on it.
:::

::: lean prop:mstr-eq-formulas
:::

The proposition has three consequences.

- *No new structure on $M$.* A set of real tuples that is definable in $\mathfrak{M}^{\mathrm{eq}}$ is definable in $\mathfrak{M}$, with representatives of the classes as parameters.
- *If $T$ is complete, then $T^{\mathrm{eq}}$ is complete.* A sentence $\sigma$ is true in $\mathfrak{K}$ if and only if $\sigma^*$ is true in $\mathfrak{N}$, and $T$ decides $\sigma^*$.
- *If $\mathfrak{M} \preccurlyeq \mathfrak{N}$, then $a / E \mapsto a / E$ is an elementary embedding of $\mathfrak{M}^{\mathrm{eq}}$ into $\mathfrak{N}^{\mathrm{eq}}$,* since $\varphi^*$ is the same for both.

An interpretation makes the same step from tuples to the classes of one relation $E$ (@def:dfn-interpretation, @prop:dfn-interpretation-transfer). $T^{\mathrm{eq}}$ makes it for all $E$ at the same time.

Definable sets become elements too. Let $\varphi(x, w)$ be an $\mathcal{L}$-formula. The tuples $w$ and $w'$ are equivalent if $\varphi(x, w)$ and $\varphi(x, w')$ define the same set. This relation is in $\mathcal{E}$, and the class of $b$ stands for the set $\varphi(\mathfrak{M}, b)$.

## Codes

A line that is not vertical is determined by its slope $m$, and $m$ is determined by the line. So a tuple of old elements can do the work.

::: definition def:mstr-elimination-imaginaries (Codes and elimination of imaginaries)
Let $e$ be an imaginary element of $\mathfrak{M}$. A *code* of $e$ is a finite tuple $d$ in $M$ such that, in the structure $\mathfrak{M}^{\mathrm{eq}}$, $e \in \operatorname{dcl}(d)$ and each entry of $d$ is in $\operatorname{dcl}(e)$. The empty tuple is a code if $e \in \operatorname{dcl}(\emptyset)$.

The structure $\mathfrak{M}$ has **elimination of imaginaries** if each imaginary element of $\mathfrak{M}$ has a code. A theory has elimination of imaginaries if each of its models has it.
:::

::: lean def:mstr-elimination-imaginaries
:::

::: lemma lem:mstr-codes (A test for codes)
Let $X \subseteq M^n$ be the class of $a$ for $E \in \mathcal{E}$, and let $d \in M^m$. Then $d$ is a code of $a / E$ if and only if there is an $\mathcal{L}$-formula $\psi(x, w)$ without parameters such that $d$ is the only $w \in M^m$ with $\psi(\mathfrak{M}, w) = X$.
:::

::: proof
Let $e = a / E$. Suppose that $\psi$ is given. In $\mathfrak{M}^{\mathrm{eq}}$, $d$ is the only real tuple $w$ such that for all real $x$ the formulas $\psi(x, w)$ and $\pi_E(x) = e$ are equivalent. So $d$ is determined by a formula with the parameter $e$, and each entry of $d$ is in $\operatorname{dcl}(e)$. Also $e$ is the only $z$ such that $z = \pi_E(x)$ for some real $x$ with $\psi(x, d)$. So $e \in \operatorname{dcl}(d)$.

Conversely, let $d$ be a code. There are $\mathcal{L}^{\mathrm{eq}}$-formulas $\theta(z, w)$ and $\eta(w, z)$ such that $e$ is the only solution of $\theta(z, d)$ and $d$ is the only solution of $\eta(w, e)$ in $M^m$. By @prop:mstr-eq-formulas there are $\mathcal{L}$-formulas $\theta^*(x, w)$ and $\eta^*(w, x)$ that say on real tuples the same as $\theta(\pi_E(x), w)$ and $\eta(w, \pi_E(x))$. Let $\psi(x, w)$ be $\theta^*(x, w) \wedge \eta^*(w, x)$. The formula $\theta^*(x, d)$ defines $X$, and $\eta^*(d, x)$ is true for all $x \in X$. So $\psi(\mathfrak{M}, d) = X$. If $\psi(\mathfrak{M}, w) = X$, then $\eta^*(w, a)$ is true, so $w = d$.
:::

::: lean lem:mstr-codes
:::

::: example ex:mstr-codes-field (Codes in a field)
Let $K$ be a field with $+$ and $\cdot$. The elements $0$ and $1$ are definable without parameters.

*Lines.* A line through the origin contains exactly one pair of the form $(1, m)$ or $(0, 1)$. This pair is a code of the line in @ex:mstr-lines. The formula $\psi(x, w)$ says that $w$ has one of the two forms and $\varepsilon(w, x)$. The class of $(0, 0)$ has the empty tuple as a code.

*Pairs without order.* Let $E$ relate $(a, b)$ to $(a, b)$ and to $(b, a)$. The class stands for the set $\{a, b\}$. Its code is $d = (a + b, a \cdot b)$, with the formula $\psi(x, w)$ that says $x_1 + x_2 = w_1$ and $x_1 \cdot x_2 = w_2$. Indeed, $\psi(x, d)$ implies that the polynomials $(t - x_1)(t - x_2)$ and $(t - a)(t - b)$ are equal. So they have the same roots with the same multiplicities, and $x$ is $(a, b)$ or $(b, a)$. If $\psi(x, w)$ defines the class, then $(a, b)$ is a solution and $w = d$. This argument also covers $a = b$ and fields of characteristic 2.
:::

So a field has codes for its pairs. An infinite set without structure has no codes for the pairs of two different elements.

::: proposition prop:mstr-pairs (No code for a pair)
Let $M$ be an infinite set, in the language without symbols, and let $a \neq b$ in $M$. Let $E$ be the relation on $M^2$ with $(x_1, x_2) E (y_1, y_2)$ if and only if $\{x_1, x_2\} = \{y_1, y_2\}$. Then the class of $(a, b)$ has no code. So the theory of infinite sets does not have elimination of imaginaries.
:::

::: proof
The class is $X = \{(a, b), (b, a)\}$. Suppose that $d$ is a code, and let $\psi$ be the formula of @lem:mstr-codes. A bijection $\sigma \colon M \to M$ is an automorphism, so it maps $\psi(\mathfrak{M}, d)$ onto $\psi(\mathfrak{M}, \sigma(d))$. Hence $\sigma(X) = \psi(\mathfrak{M}, \sigma(d))$. If $\sigma(X) = X$, then $\sigma(d) = d$, since $d$ is the only tuple that gives $X$.

First let $\sigma$ exchange $a$ and $b$ and fix all other points. Then $\sigma(X) = X$, so $\sigma(d) = d$, and neither $a$ nor $b$ is an entry of $d$. Now choose $c \in M$ that is different from $a$, from $b$ and from all entries of $d$. Let $\tau$ exchange $a$ and $c$. Then $\tau(d) = d$, so $\tau(X) = X$. But $\tau(X) = \{(c, b), (b, c)\}$, a contradiction. The argument includes the empty tuple $d$.
:::

::: lean prop:mstr-pairs
:::

Chapter 5 proves that algebraically closed fields have elimination of imaginaries. Chapters 10 and 12 work in $T^{\mathrm{eq}}$ for this reason: there each definable set has a code.

::: check chk:mstr-imaginaries
1. Which element of $\mathcal{E}$ gives a second copy of $M$ in $\mathfrak{M}^{\mathrm{eq}}$?
2. How many lines through the origin does the plane over $\mathbb{F}_5$ have? Write down their codes.
3. Let $V$ be an infinite vector space over $\mathbb{F}_3$ and $v \neq 0$. Which tuples could be a code of $\{v, -v\}$? Use the automorphism $x \mapsto -x$.
:::
