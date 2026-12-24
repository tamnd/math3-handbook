---
title: The stages of L
---

The hierarchy $V_\alpha$ repeats the power set. We repeat the definable power set instead. The first stages are
$$ L_0 = \emptyset, \quad L_1 = \{0\}, \quad L_2 = \{0, 1\}, \quad L_3 = \{0, 1, \{1\}, 2\} , $$
and they are finite and transitive. So by @prop:cstr-def-finite nothing is lost: $L_4$ has $2^4 = 16$ elements, and $L_5$ has $2^{16} = 65536$. The two hierarchies are equal so far.

::: definition def:cstr-l (The constructible universe)
We define by recursion on the ordinals
$$ L_0 = \emptyset, \qquad L_{\alpha + 1} = \operatorname{Def}(L_\alpha), \qquad L_\lambda = \bigcup_{\alpha < \lambda} L_\alpha \ \text{ for a limit ordinal } \lambda . $$
The **constructible universe** is the class $\mathbf{L} = \bigcup_{\alpha \in \mathbf{Ord}} L_\alpha$. A set in $\mathbf{L}$ is called *constructible in the sense of Gödel*.
:::

Geometry has another notion of a constructible set, for unions of locally closed sets, and it has no relation to this one. In this volume the word always means "in $\mathbf{L}$".

The *order of construction* of $x \in \mathbf{L}$ is the least $\alpha$ with $x \in L_{\alpha + 1}$. The least $\beta$ with $x \in L_\beta$ is always a successor, since the limit stages are unions.

@fig:cstr-two-cones compares the two hierarchies.

::: figure fig:cstr-two-cones {fig=f9-cstr-two-cones width=0.8}
The cone of $\mathbf{V}$ and the cone of $\mathbf{L}$ on the same axis of ordinals. Up to $\omega$ the stages agree. Above $\omega$ the stage $L_\alpha$ is a part of $V_\alpha$. Both contain the same ordinals. It is possible that the two cones are equal.
:::

::: proposition prop:cstr-levels (Properties of the stages)
ZF proves, for all ordinals $\alpha$ and $\beta$:

1. $L_\alpha$ is transitive, and $L_\beta \subseteq L_\alpha$ for $\beta \le \alpha$;
2. $L_\alpha \cap \mathbf{Ord} = \alpha$, and $L_\alpha$ and $\alpha$ are elements of $L_{\alpha + 1}$;
3. $L_\alpha \subseteq V_\alpha$, and $L_n = V_n$ for each $n \le \omega$;
4. $|L_\alpha| = |\alpha|$ for each infinite $\alpha$.
:::

::: proof
*Part 1.* We use induction on $\alpha$. The case $\alpha = 0$ is clear. If $L_\alpha$ is transitive, then $L_\alpha \subseteq \operatorname{Def}(L_\alpha) = L_{\alpha + 1}$, and $L_{\alpha + 1}$ is transitive, by part 4 of @prop:cstr-def-basic. A stage $L_\beta$ with $\beta \le \alpha$ is a subset of $L_\alpha$, so also of $L_{\alpha + 1}$. For a limit $\lambda$ the set $L_\lambda$ is a union of transitive sets, so it is transitive, and it contains each earlier stage.

*Part 2.* We show $L_\alpha \cap \mathbf{Ord} = \alpha$ by induction. This is clear for $0$, and it goes through unions. Suppose that it holds for $\alpha$. An ordinal $\gamma \in L_{\alpha + 1}$ is a subset of $L_\alpha$. Its elements are ordinals, so $\gamma \subseteq \alpha$, and $\gamma \le \alpha$. This gives $L_{\alpha + 1} \cap \mathbf{Ord} \subseteq \alpha + 1$. For the other inclusion we have $\alpha \subseteq L_\alpha \subseteq L_{\alpha + 1}$, and we must show $\alpha \in L_{\alpha + 1}$. The formula "$x$ is an ordinal" is $\Delta_0$ (@prop:absm-basic-notions), and $L_\alpha$ is transitive. So
$$ \alpha = \{x \in L_\alpha : (L_\alpha, \in) \models x \text{ is an ordinal}\} \in \operatorname{Def}(L_\alpha) . $$
Also $L_\alpha \in \operatorname{Def}(L_\alpha)$, by part 1 of @prop:cstr-def-basic.

*Part 3.* The first claim is an induction, with $\operatorname{Def}(L_\alpha) \subseteq \mathcal{P}(L_\alpha) \subseteq \mathcal{P}(V_\alpha)$. For $n < \omega$ the set $V_n$ is finite, and $L_{n+1} = \operatorname{Def}(V_n) = \mathcal{P}(V_n) = V_{n+1}$ by @prop:cstr-def-finite. The union gives $L_\omega = V_\omega$.

*Part 4.* By part 2, $\alpha \subseteq L_\alpha$, so $|\alpha| \le |L_\alpha|$. For the other direction we may not say that a union of $|\alpha|$ sets of size at most $|\alpha|$ has size at most $|\alpha|$, since this uses the axiom of choice. We build one map after the other from a fixed recipe.

Let $\kappa = |\alpha|$. Fix a bijection $g$ from $\kappa$ onto $\alpha$. By @thm:crd-hessenberg fix a bijection from $\kappa \times \kappa$ onto $\kappa$. From it we get, by recursion on the length, a map from $\kappa$ onto the set of all finite sequences in $\kappa$. We fix also a map from $\omega$ onto the codes of formulas, by @thm:zfc-ackermann. These choices are finite in number. From them we get a map $e$ from $\kappa$ onto the set of the pairs $(\varphi, s)$ of a code and an assignment $s$ with values in $\kappa$.

*The recipe.* Let $f$ be a map from $\kappa$ onto a set $A$. Define $f^+$ on $\kappa$ as follows. Let $e(\xi) = (\varphi, s)$. If $f \circ s$ is defined on all free variables of $\varphi$ except perhaps $x_0$, then let $f^+(\xi) = D(A, \varphi, f \circ s)$. If not, let $f^+(\xi) = A$. Each assignment with values in $A$ is $f \circ s$ for some $s$, since it has only finitely many values. So $f^+$ maps $\kappa$ onto $\operatorname{Def}(A)$.

*The recursion.* We define maps $f_\beta$ from $\kappa$ onto $L_\beta$ for $1 \le \beta \le \alpha$. Let $f_1(\xi) = 0$ for each $\xi$, and let $f_{\beta + 1} = (f_\beta)^+$. For a limit $\lambda$ and a pair $(\xi, \eta)$ with the number $\zeta < \kappa$, let $f_\lambda(\zeta) = f_{g(\xi)}(\eta)$ if $1 \le g(\xi) < \lambda$, and $f_\lambda(\zeta) = 0$ if not. As $g$ is onto $\alpha$, the values $g(\xi)$ include each $\beta < \lambda$, so $f_\lambda$ is onto $L_\lambda$. No step makes a choice, so this is a recursion as in @thm:tfr-recursion. Now $f_\alpha$ maps $\kappa$ onto $L_\alpha$. If we send $x \in L_\alpha$ to the least $\xi$ with $f_\alpha(\xi) = x$, we get an injection into $\kappa$. So $|L_\alpha| \le \kappa$.
:::

@fig:cstr-sizes compares the sizes of $V_\alpha$ and $L_\alpha$.

::: figure fig:cstr-sizes {fig=f9-cstr-sizes width=0.95}
The sizes of the stages near $\omega$. The upper row is $V_\alpha$, and the lower row is $L_\alpha$. They are equal up to $\omega$. After that each $L_\alpha$ with countable $\alpha$ is countable, and $V_{\omega + 1}$ already has $2^{\aleph_0}$ elements. The number $\beth_{\omega_1}$ (@def:crd-beth) comes from $\aleph_0$ by $\omega_1$ steps of the power set. The first stage $L_\alpha$ that is not countable is $L_{\omega_1}$.
:::

Part 4 shows more than a number. If $x \in \mathbf{L}$, then $x \subseteq L_\alpha$ for some infinite $\alpha$, and a bijection from an ordinal onto $L_\alpha$ gives a well-order of $x$. So in ZF each constructible set can be well-ordered. We use this in Section 2.5.

::: example ex:cstr-stages (When does a set appear?)
The ordinal $\omega + 3$ is in $L_{\omega + 4}$ and not in $L_{\omega + 3}$, by part 2.

The set $E$ of the even numbers is a subset of $L_\omega$, and it is infinite, so it is not in $L_\omega$. It is in $L_{\omega + 1}$. For this we need a formula over $V_\omega$, and "there is a natural number $m$ with $x = m + m$" is one, if $V_\omega$ can speak of addition. It can: $x = m + m$ holds exactly if there is a function $f$ with domain $m + 1$, $f(0) = m$, $f(i + 1) = f(i) + 1$ for $i < m$, and $f(m) = x$. This $f$ is a finite set of pairs of numbers, so it is in $V_\omega$.

The set $\{\omega, 5\}$ is a finite subset of $L_{\omega + 1}$, so it is in $L_{\omega + 2}$. It is not a subset of $L_\omega$, so it is not in $L_{\omega + 1}$.
:::

## Which sets of numbers come first?

Let $\mathfrak{N} = (\omega, 0, S, +, \cdot, <)$ be the standard model of arithmetic (@def:pa-standard-model). A subset of $\omega$ is called *arithmetical* if it is definable in $\mathfrak{N}$. The even numbers and the primes are arithmetical. So is each set of numbers that a program decides, by the representability theorem (@prop:inc-representability).

::: proposition prop:cstr-arithmetical (The first new reals)
1. A set $X \subseteq \omega$ is in $L_{\omega + 1}$ if and only if it is arithmetical.
2. Let $\mathrm{Tr} \subseteq \omega$ be the set of the Gödel numbers of the true sentences of arithmetic. Then $\mathrm{Tr} \in L_{\omega + 2}$ and $\mathrm{Tr} \notin L_{\omega + 1}$.
:::

The proof of part 2 is the hardest one of this section. At a first reading you can skip it. The rest of the chapter uses only the statement.

::: proof
*Part 1, from arithmetic to sets.* The set $\omega$ is definable over $V_\omega$, since the ordinals in $V_\omega$ are the natural numbers. The sum is definable by the finite functions of @ex:cstr-stages. For the product take $f(0) = 0$ and $f(i + 1) = f(i) + m$. So in a formula about $\mathfrak{N}$ we can replace each statement $k = m + n$, $k = m \cdot n$, $k = S(m)$ and $m < n$ by a formula about $(V_\omega, \in)$, and bound each quantifier by $\omega$. The new formula defines the same set of numbers over $V_\omega$.

*Part 1, from sets to arithmetic.* We use Ackermann's bijection $d$ from $\omega$ onto $V_\omega$ (@thm:zfc-ackermann). Here $d(m) \in d(n)$ holds exactly if bit $m$ of $n$ is 1. A program decides this, so the relation is definable in $\mathfrak{N}$ by a formula $\varepsilon(m, n)$. In a formula $\varphi$ about $V_\omega$ we replace $u \in v$ by $\varepsilon(u, v)$. The new formula $\varphi^*$ has in $\mathfrak{N}$ for $n$ the truth value of $\varphi$ in $V_\omega$ for $d(n)$. A parameter $p = d(k)$ becomes the number $k$, which is definable. Now let $\varphi$ define a set $X \subseteq \omega$ over $V_\omega$. The number $n$ as a set has a code $c(n)$, with $c(0) = 0$ and $c(n + 1) = c(n) + 2^{c(n)}$. A program computes $c$, so its graph is definable in $\mathfrak{N}$. Then $n \in X$ holds exactly if $\varphi^*$ is true for $c(n)$, and this is a formula about $\mathfrak{N}$.

The same works for a set $Y \subseteq V_\omega$: it is in $L_{\omega + 1}$ if and only if the set of the codes of its elements is arithmetical. For this we need the function that sends $x \in V_\omega$ to its code. It is definable over $V_\omega$, since the code of $x$ is found by a finite function on $\{x\} \cup \operatorname{TC}(x)$.

*Part 2.* By the theorem of Tarski (@thm:inc-tarski), $\mathrm{Tr}$ is not arithmetical, so it is not in $L_{\omega + 1}$ by part 1.

We show that it is one stage higher. Let $S_n$ be the set of the pairs $(g, a)$ with $\mathfrak{N} \models \psi[a]$. Here $g$ is the Gödel number of a formula $\psi$ with at most $n$ connectives and quantifiers, and $a$ is an assignment of numbers to its free variables. Each $S_n$ is a subset of $V_\omega$.

*Each $S_n$ is in $L_{\omega + 1}$.* We use induction on $n$. For $n = 0$ the formulas are equations and inequalities between terms, and a program finds their truth values. So $S_0$ is definable over $V_\omega$. If a formula defines $S_n$ over $V_\omega$, then we get one for $S_{n+1}$. For example, $(g, a) \in S_{n+1}$ for a formula $g$ of the form $\exists v_i\, \psi$ holds if some number $b$ gives $(g', a') \in S_n$. Here $g'$ is the Gödel number of $\psi$, and $a'$ is $a$ with the value $b$ at $v_i$, restricted to the free variables of $\psi$. The other cases are similar. The formula for $S_{n+1}$ is longer than the one for $S_n$, so this gives no single formula over $V_\omega$ for all $n$.

*One formula over $L_{\omega + 1}$.* The rules of truth say how the pairs for a formula depend on the pairs for its parts. Say that a set $S \subseteq V_\omega$ *obeys the rules up to* $n$ if these rules hold for each formula with at most $n$ connectives and quantifiers, and $S$ contains only pairs for such formulas. By induction on the number of signs, $S_n$ is the only set that obeys the rules up to $n$. All quantifiers in this condition run over $V_\omega$. The relations between Gödel numbers that it mentions, and the set $S_0$, are decided by programs, so they are elements of $L_{\omega + 1}$. We take them and $V_\omega$ as parameters. Then
$$ t \in \mathrm{Tr} \iff \text{there are } n \in \omega \text{ and } S \text{ such that } S \text{ obeys the rules up to } n \text{ and } (t, \emptyset) \in S . $$
Over $L_{\omega + 1}$ the variable $S$ finds each $S_n$, as we proved. So this formula defines $\mathrm{Tr}$ over $L_{\omega + 1}$, and $\mathrm{Tr} \in L_{\omega + 2}$.
:::

@fig:cstr-arithmetic shows where these sets of numbers appear.

::: figure fig:cstr-arithmetic {fig=f9-cstr-arithmetic width=0.95}
The sets of natural numbers in the first stages. The finite sets are in $L_\omega$, the arithmetical sets in $L_{\omega + 1}$, and the set $\mathrm{Tr}$ of the true sentences appears in $L_{\omega + 2}$. Then new sets go on to appear.
:::

At $\omega + 1$ the quantifiers of a formula range over finite objects. At $\omega + 2$ they range also over sets of finite objects, and one of these sets can hold all the information about truth up to a given length. This is what each new stage adds: it can look at the stage before as a finished object.

::: check chk:cstr-levels
1. At which stage does $\{\omega + 1\}$ appear, and at which stage does $(\omega, \omega) = \{\{\omega\}\}$?
2. Why is $L_{\omega + 1}$ countable, and why does it have an element that is an infinite set of primes?
3. Is $L_{\omega + 1} = \operatorname{Def}(V_\omega)$ closed under arbitrary unions of its elements?
4. Where does the proof of part 4 of @prop:cstr-levels fix finitely many objects, and why is this no use of the axiom of choice?
:::
