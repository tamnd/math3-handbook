---
title: A well-order of everything
---

A library puts each new book on a shelf when it comes. If two books come on the same day, they are ordered by the length of the title, and then by the letters. After a while the library has one list of all its books, and nobody had to choose anything. The stages of $\mathbf{L}$ can be put in one list in the same way. The day is the stage. The title is a formula with its parameters.

This section works in ZF. We do not use the axiom of choice, and we prove it at the end from $\mathbf{V} = \mathbf{L}$.

## Names for new sets

By @def:cstr-def each element of $L_{\alpha + 1}$ has the form
$$ D(L_\alpha, \varphi, a) = \{b \in L_\alpha : (L_\alpha, \in) \models \varphi[a[0 \mapsto b]]\} , $$
where $\varphi$ is the code of a formula and $a$ is an assignment of its other free variables. We may use only assignments of a normal form. Let $\alpha \ge 1$, so that $L_\alpha$ is not empty. If the variables of $\varphi$ are among $x_0, \dots, x_n$, we give the value $\emptyset$ to each of the variables $x_1, \dots, x_n$ that has no value yet. This changes nothing in the set $D$. So $a$ becomes a finite sequence $(a_1, \dots, a_n)$ of elements of $L_\alpha$, with $a_i$ as the value of $x_i$. For $\alpha = 0$ the empty sequence is enough.

One set has many names of this kind. We need an order of the names, so that we can take the least one.

*The codes.* All codes are in $V_\omega$. Ackermann's bijection gives each $x \in V_\omega$ a natural number $\#x = \sum_{y \in x} 2^{\#y}$ (@thm:zfc-ackermann). We order the codes by these numbers.

*The parameters.* Let $<$ be a well-order of a set $A$. We order the finite sequences of elements of $A$. A shorter sequence comes before a longer one. For two different sequences of the same length, look at the first place where they differ, and the sequence with the smaller entry comes first. This is a well-order. A nonempty set of sequences has a least length. Among the sequences of this length take those with the least first entry, among these the ones with the least second entry, and so on. After finitely many steps one sequence is left.

::: definition def:gchl-order (The canonical well-order of L)
By recursion we define an order $<_\alpha$ of the set $L_\alpha$. Let $<_0$ be empty.

*Successor step.* Let $<_\alpha$ be given. For each $x \in L_{\alpha + 1} \setminus L_\alpha$ let $\varphi_x$ be the first code $\varphi$ such that $x = D(L_\alpha, \varphi, a)$ for some finite sequence $a$. Let $a_x$ be the first such sequence for $\varphi = \varphi_x$, in the order of sequences that $<_\alpha$ gives. For $x, y \in L_{\alpha + 1}$ let $x <_{\alpha + 1} y$ if one of these cases holds:

1. $x, y \in L_\alpha$ and $x <_\alpha y$;
2. $x \in L_\alpha$ and $y \notin L_\alpha$;
3. $x, y \notin L_\alpha$, and $\varphi_x$ comes before $\varphi_y$;
4. $x, y \notin L_\alpha$ and $\varphi_x = \varphi_y$, and $a_x$ comes before $a_y$.

*Limit step.* For a limit $\lambda$ let $<_\lambda$ be the union of the orders $<_\alpha$ with $\alpha < \lambda$.

The **canonical well-order of L** is the relation $x <_{\mathbf{L}} y$ on $\mathbf{L}$ that says: there is $\alpha$ with $x <_\alpha y$.
:::

In short: *first the stage, then the formula, then the parameters*. @fig:gchl-order shows the three comparisons.

::: figure fig:gchl-order {fig=f9-gchl-order width=0.95}
How two different sets $x$ and $y$ are compared. If they are new at different stages, the earlier stage wins. If they are new at the same stage, the first formula that defines $x$ is compared with the first formula that defines $y$. If the formula is the same, the first parameters decide. They are elements of the stage below, where the order is known.
:::

The order depends on how we write formulas as sets. Another coding gives another order. All that follows is true for each fixed coding, and we keep the one of @sec:absm-recursion.

::: proposition prop:gchl-order-basic (It is a well-order)
ZF proves:

1. for each $\alpha$ the relation $<_\alpha$ is a well-order of $L_\alpha$;
2. for $\beta \le \alpha$ the order $<_\alpha$ agrees with $<_\beta$ on $L_\beta$, and $L_\beta$ is an initial segment of $L_\alpha$;
3. $<_{\mathbf{L}}$ is a well-order of the class $\mathbf{L}$, each stage is an initial segment, and for each $x \in \mathbf{L}$ the class $\{z : z <_{\mathbf{L}} x\}$ is a set.
:::

::: proof
We prove parts 1 and 2 together by induction on $\alpha$. For $\alpha = 0$ there is nothing to do.

*Successor step.* Let the statements hold for $\alpha$. The pair $(\varphi_x, a_x)$ determines $x$, since $x = D(L_\alpha, \varphi_x, a_x)$. So $x \mapsto (\varphi_x, a_x)$ is an injection from $L_{\alpha + 1} \setminus L_\alpha$ into the set of pairs of a code and a finite sequence. Cases 3 and 4 give the lexicographic order of the pairs, and this is a well-order. So the new elements are well-ordered. By cases 1 and 2 the old elements come before them, in the order $<_\alpha$. So $<_{\alpha + 1}$ is one well-order followed by another one. This is a well-order, and $L_\alpha$ is an initial segment of it. For $\beta < \alpha$ the set $L_\beta$ is an initial segment of $L_\alpha$, and so of $L_{\alpha + 1}$.

*Limit step.* Let $\lambda$ be a limit. By part 2 below $\lambda$ the orders $<_\alpha$ extend one another. So the union is a linear order of $L_\lambda$, and each $L_\alpha$ with $\alpha < \lambda$ is an initial segment. Let $S \subseteq L_\lambda$ be nonempty. Then $S \cap L_\alpha$ is nonempty for some $\alpha < \lambda$. Its least element for $<_\alpha$ is the least element of $S$, as all elements of $S$ outside $L_\alpha$ come after those in $L_\alpha$.

*Part 3.* The argument of the limit step works for the union over all ordinals. If $x \in L_\alpha$, then all $z <_{\mathbf{L}} x$ are in $L_\alpha$, so they form a set by separation.
:::

::: example ex:gchl-two-reals (Two reals, two formulas)
Let $E$ be the set of the even numbers. Call a set $s \subseteq n + 1$ a *ladder* for $n$ if $0 \in s$, $n \in s$, and for each $k < n$ exactly one of $k$ and $k + 1$ is in $s$. Over $L_\omega$ the set $E$ is defined by this formula: "$x_0$ is a natural number, and there is a ladder for $x_0$". It needs no parameter, and $E \in L_{\omega + 1}$. The set $E$ is not in $L_\omega$, since it is infinite. So the order of construction of $E$ is $\omega$.

The second real is $\mathrm{Tr}$. Its formula speaks about $L_{\omega + 1}$ (@prop:cstr-arithmetical). It says that $x_0$ is the code of a sentence of arithmetic, and that some set $S$ of pairs of a code and an assignment contains $(x_0, \emptyset)$. This set $S$ must obey the clauses of truth for the subformulas of $x_0$. The order of construction of $\mathrm{Tr}$ is $\omega + 1$. So $E <_{\mathbf{L}} \mathrm{Tr}$, and we did not have to look at the formulas.

Now compare $E$ with the set $O$ of the odd numbers. Both are new in $L_{\omega + 1}$. The formula for $E$ above is *some* formula for $E$, and the definition asks for the *first* one. The formula above is only an upper bound for $\varphi_E$. To find out which of $E$ and $O$ comes first we would have to test all codes below the two bounds. The order is completely fixed, and in most cases nobody knows the answer.
:::

On small finite stages we can find the first formulas. @exr:gchl-order-v3 does this for $V_3$, and Section 3.9 orders 65536 sets with a program, for a shorter list of formulas.

## The order inside a stage

In the proofs below we work inside a set $L_\delta$ and speak about $<_{\mathbf{L}}$ there. This is allowed if $L_\delta$ satisfies enough axioms to do the recursion of @def:gchl-order.

::: proposition prop:gchl-order-absolute (The order is absolute)
There are a formula $\vartheta(x, y)$ of set theory without parameters and a finite list of axioms of ZF without the power set axiom such that the following holds. If $M$ is a transitive class in which these axioms are true, then for each ordinal $\alpha \in M$ the set $<_\alpha$ is in $M$, and for all $x, y \in M$
$$ \vartheta^M(x, y) \quad \text{if and only if} \quad x <_\alpha y \ \text{ for some } \alpha \in M . $$ {#eq:gchl-theta}
:::

::: proof
Let $\vartheta(x, y)$ be the formula "there is an ordinal $\alpha$ with $x <_\alpha y$", where $<_\alpha$ is written out by its recursion.

We check that the step of the recursion is absolute. From $\alpha$ and $<_\alpha$ it makes $<_{\alpha + 1}$. It uses the set $L_\alpha$ (@prop:cstr-l-absolute), the set of codes, satisfaction in a set, and the numbers $\#x$ for $x \in V_\omega$ (all absolute by @prop:absm-recursive-notions). It uses the set of the finite sequences of elements of $L_\alpha$, which is the union of the sets $L_\alpha^n$. These are given by a recursion on $n$, so this set is absolute too. "First code" and "first sequence" are defined by quantifiers over these sets. At a limit the step takes a union. None of this needs the power set axiom: $<_{\alpha + 1}$ is a subset of $L_{\alpha + 1} \times L_{\alpha + 1}$ and is given by separation.

So by @thm:absm-recursion the function $\alpha \mapsto {<_\alpha}$ is absolute for each transitive class in which ZF without the power set axiom is true, and its values for $\alpha \in M$ are in $M$. As in @rem:absm-finite-list, the proof uses only finitely many axioms.
:::

*The order and the sentence $\sigma$.* The sentence $\sigma$ of @eq:cstr-sigma is the conjunction of a finite list $\Lambda_\sigma$ of axioms and of $\mathbf{V} = \mathbf{L}$. In Section 2.6 we put into this list the axioms that @prop:gchl-order-absolute needs. This was possible, since the recursion for the order uses no power set axiom. So the proposition holds for each transitive set $M$ in which $\sigma$ is true.

Let $\sigma$ be true in $L_\delta$. Then $\delta$ is a limit ordinal, and by @eq:gchl-theta the formula $\vartheta$ defines the order $<_\delta$ in $(L_\delta, \in)$, without parameters. This is what we mean when we say that *the order is definable over $L_\delta$*. The formula is the same for all these $\delta$. We do not need to know how many quantifiers it has. By @prop:cstr-l-kappa there are such $\delta$ above each ordinal, and each regular uncountable cardinal is one of them.

## The axiom of choice in L

::: theorem thm:gchl-choice (Gödel: choice holds in L)
ZF proves:

1. the formula $\vartheta(x, y)$ defines a well-order $<_{\mathbf{L}}$ of the class $\mathbf{L}$, and all proper initial segments of it are sets;
2. if $\mathbf{V} = \mathbf{L}$, then one relation without parameters well-orders the universe, and the axiom of choice is true.
:::

::: proof
Part 1 is @prop:gchl-order-basic. Let $\mathbf{V} = \mathbf{L}$. Then $<_{\mathbf{L}}$ is a well-order of all sets. Let $F$ be a set of nonempty sets. For $u \in F$ let $f(u)$ be the least element of $u$ for $<_{\mathbf{L}}$. The function $f$ is a set by replacement, and $f(u) \in u$ for each $u \in F$. This is a choice function, so the [[axiom-of-choice|axiom of choice]] is true.
:::

@cor:cstr-v-equals-l gave choice already, with one well-order for each set and no connection between them. The theorem says more. The same formula chooses from *all* sets at once. If a proof under $\mathbf{V} = \mathbf{L}$ says "choose a set with this property", we can always answer: the first one. We use this in @sec:gchl-diamond, where the first choice at a small stage must agree with the first choice in the large world.

::: example ex:gchl-choices (Choices that nobody has to make)
Assume $\mathbf{V} = \mathbf{L}$. The first element $f(u)$ of each nonempty set $u$ of reals gives one function on all nonempty subsets of $\mathcal{P}(\omega)$, with a definition. In ZFC we know that such a function exists, and we cannot write one down.

The real numbers have a well-order with a definition: the restriction of $<_{\mathbf{L}}$. We can take the first basis of $\mathbb{R}$ as a vector space over $\mathbb{Q}$, the first nonprincipal ultrafilter on $\omega$, and for each countable ordinal $\alpha \geq \omega$ the first bijection from $\omega$ onto $\alpha$. Each of these objects is now one definite set.
:::

If $\mathbf{V} \ne \mathbf{L}$, then $<_{\mathbf{L}}$ orders only a part of the universe. In general no formula without parameters gives a well-order of all sets. The universe has a well-order that is given by a formula with an ordinal parameter only if each set is ordinal definable (@sec:cstr-hod).

::: pitfall
"There is a definable well-order of the real numbers" is not a theorem of ZFC, if ZFC is consistent. It holds under $\mathbf{V} = \mathbf{L}$. ZFC proves that a well-order exists. Forcing, from Chapter 4 on, gives models of ZFC in which no formula without parameters defines one.
:::

::: check chk:gchl-order
1. Which set is the first element of $\mathbf{L}$ in the order $<_{\mathbf{L}}$? Which ones are the second and the third?
2. Where does @def:gchl-order use that $<_\alpha$ is known already?
3. Let $x$ be new in $L_{\alpha + 1}$. Is the set $\{z : z <_{\mathbf{L}} x\}$ always an element of $L_{\alpha + 1}$? Is it a subset?
4. Is the shorter formula always the first one in the order of the codes? What do we need for the proofs?
:::
