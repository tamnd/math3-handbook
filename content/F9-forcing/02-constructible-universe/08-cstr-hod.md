---
title: Definable from ordinals
---

Is there a second way to get a model of choice inside a model of ZF? Choice asks for a well-order of each set. The ordinals have a well-order from the start. So let us collect the sets that can be named with ordinals. If each element of $A$ has a name, and the names have a well-order, then $A$ has a well-order too.

The number $\omega_1$ has a name: "the least ordinal that is not countable". So does the set $\mathcal{P}(\omega)$, the set $V_{\omega + 5}$ with the parameter $\omega + 5$, and each ordinal $\gamma$ with the name "$x = \gamma$" and the parameter $\gamma$. A name is a formula with finitely many ordinals as parameters, and it is true for exactly one set in $\mathbf{V}$.

## One formula for all names

There is a difficulty. We cannot say "there is a formula $\varphi$ that is true for $x$ only" in the language of set theory, since truth in $\mathbf{V}$ is not definable, again by the theorem of Tarski. But truth in a set $V_\beta$ is a relation between sets. So we look only at names that work in some $V_\beta$.

::: definition def:cstr-od (Ordinal definable, HOD)
A set $x$ is an **ordinal definable set** if there are an ordinal $\beta$, a code $\varphi$ of a formula, and ordinals $\gamma_1, \dots, \gamma_k < \beta$ such that $x$ is the only element of $V_\beta$ with
$$ (V_\beta, \in) \models \varphi[x, \gamma_1, \dots, \gamma_k] . $$ {#eq:cstr-od}
We write $\mathrm{OD}$ for the class of these sets. A set $x$ is a **hereditarily ordinal definable set** if $x$ and all elements of $\operatorname{TC}(x)$ are ordinal definable. We write $\mathbf{HOD}$ for the class of these sets.
:::

Both classes are given by formulas without parameters. The next lemma shows that nothing was lost.

::: lemma lem:cstr-od-meaning (Names in V)
Let $\varphi(x, z_1, \dots, z_k)$ be a formula. ZF proves: if $\gamma_1, \dots, \gamma_k$ are ordinals and $x$ is the only set with $\varphi(x, \gamma_1, \dots, \gamma_k)$, then $x \in \mathrm{OD}$.
:::

::: proof
By the reflection principle (@thm:cum-reflection) there is a limit ordinal $\beta$ with $x, \gamma_1, \dots, \gamma_k \in V_\beta$ such that $V_\beta$ reflects $\varphi$. Let $y \in V_\beta$. Then $(V_\beta, \in) \models \varphi[y, \bar{\gamma}]$ is equivalent to $\varphi(y, \bar{\gamma})$, and this holds only for $y = x$.
:::

In the other direction, @eq:cstr-od is itself a formula of set theory. It names $x$ in $\mathbf{V}$ from the ordinals $\beta$ and $\gamma_1, \dots, \gamma_k$ and from the code $\varphi$. The code is a set in $V_\omega$, so it is $d(n)$ for a number $n$, and $n$ is an ordinal too.

## A list of all ordinal definable sets

We order the finite sequences of ordinals. First we compare the largest entries, then the lengths, and then the entries from left to right. For example,
$$ (3, 1) < (0, 5) < (5, 0) < (0, 0, 5) < (\omega) . $$
The empty sequence comes first. This is a well-order. Indeed, in a nonempty class of sequences we first take those with the least maximum, and then those with the least length. Then we take the least first entry, the least second entry, and so on. For each ordinal $\mu$ the sequences with maximum at most $\mu$ form a set. So the sequences before a given one form a set, and we can count all sequences by the ordinals. Let $s_\xi$ be the sequence with the number $\xi$.

Let $s_\xi = (\beta, n, \gamma_1, \dots, \gamma_k)$ with $n < \omega$ and a code $d(n) = \varphi$, and suppose that exactly one $x \in V_\beta$ satisfies @eq:cstr-od. Then let $E(\xi) = x$. In all other cases let $E(\xi) = \emptyset$. So $E$ is a class function on the ordinals, given by a formula without parameters, and
$$ \mathrm{OD} = \{E(\xi) : \xi \in \mathbf{Ord}\} . $$ {#eq:cstr-list}
Here $\emptyset$ is ordinal definable, so the second case adds nothing.

::: theorem thm:cstr-hod (HOD is a model of ZFC)
ZF proves that $\mathbf{HOD}$ is an inner model, and that the axiom of choice is true in $\mathbf{HOD}$.
:::

This is a schema, with one theorem for each axiom of ZFC.

@fig:cstr-hod shows where this model lies.

::: figure fig:cstr-hod {fig=f9-cstr-hod width=0.95}
The three classes $\mathbf{L} \subseteq \mathbf{HOD} \subseteq \mathbf{V}$. ZFC does not decide if one of the two inclusions is an equality. The table on the right shows what is possible.
:::

::: proof
*A test.* A set $x$ is in $\mathbf{HOD}$ if and only if $x \in \mathrm{OD}$ and $x \subseteq \mathbf{HOD}$, since $\operatorname{TC}(x) = x \cup \bigcup_{y \in x} \operatorname{TC}(y)$. So $\mathbf{HOD}$ is transitive. An ordinal $\gamma$ is in $\mathrm{OD}$, and its elements are ordinals. So $\mathbf{Ord} \subseteq \mathbf{HOD}$ by induction.

*A useful element.* For each ordinal $\beta$ the set $H_\beta = V_\beta \cap \mathbf{HOD}$ is in $\mathbf{HOD}$. It is a subset of $\mathbf{HOD}$, and it is named by the formula "$x = V_\beta \cap \mathbf{HOD}$" with the parameter $\beta$.

We use the tests of @prop:absm-axiom-tests. Extensionality and foundation are true, and $\omega \in \mathbf{HOD}$.

*Pairing, union, power set and replacement.* In each case we need one element of $\mathbf{HOD}$ that contains certain elements of $\mathbf{HOD}$. For pairing these are $a$ and $b$. For union they are the elements of $\bigcup A$, and for the power set they are the elements of $\mathcal{P}(A) \cap \mathbf{HOD}$. For replacement they are the values $y \in \mathbf{HOD}$ that a formula gives for the elements $x$ of $A$. In each case they form a set in $\mathbf{V}$, so their ranks are bounded, and they all are in $H_\beta$ for some $\beta$.

*Separation.* Let $A, p_1, \dots, p_m \in \mathbf{HOD}$, and let $S = \{x \in A : \varphi^{\mathbf{HOD}}(x, p_1, \dots, p_m)\}$. Then $S \subseteq A \subseteq \mathbf{HOD}$. The sets $A$ and $p_1, \dots, p_m$ are in $\mathrm{OD}$, so $A = E(\xi_0)$ and $p_i = E(\xi_i)$ for some ordinals. Then $S$ is the only set $y$ with
$$ \forall x\ \bigl(x \in y \leftrightarrow x \in E(\xi_0) \wedge \varphi^{\mathbf{HOD}}(x, E(\xi_1), \dots, E(\xi_m))\bigr) . $$
This is a formula with the parameters $\xi_0, \dots, \xi_m$, since $\mathbf{HOD}$ and $E$ are given by formulas without parameters. So $S \in \mathrm{OD}$ by @lem:cstr-od-meaning, and $S \in \mathbf{HOD}$ by the test.

*Choice.* Let $A \in \mathbf{HOD}$. For $x \in A$ let $\nu(x)$ be the least ordinal $\xi$ with $E(\xi) = x$. It exists, since $x \in \mathrm{OD}$. The function $\nu = \{(x, \nu(x)) : x \in A\}$ is one-to-one. Its elements are pairs of elements of $\mathbf{HOD}$, so they are in $\mathbf{HOD}$. With $A = E(\xi_0)$ we can name $\nu$ from the ordinal $\xi_0$. So $\nu \in \mathrm{OD}$, and $\nu \in \mathbf{HOD}$. In $\mathbf{HOD}$ it is an injection from $A$ into the ordinals, and it gives a well-order of $A$. So each set in $\mathbf{HOD}$ has a well-order in $\mathbf{HOD}$, and by @thm:cho-equivalence the axiom of choice is true there.
:::

This gives a second proof that the axiom of choice is consistent relative to ZF: we use @thm:absm-relative-consistency with the class $\mathbf{HOD}$. The proof does not need absoluteness, stages or reflection for a new hierarchy. It is short, and it works with one idea. Its price is that we know less about $\mathbf{HOD}$ than about $\mathbf{L}$. It tells us nothing about the size of $\mathcal{P}(\omega)$ in $\mathbf{HOD}$.

::: example ex:cstr-hod-reals (The set of the reals)
The set $\mathbb{R} = \mathcal{P}(\omega)$ is ordinal definable without any parameter. Is it in $\mathbf{HOD}$? By the test this holds if and only if each real is ordinal definable. The reals in $\mathbf{HOD}$ have a well-order, and it is definable: compare $\nu(x)$ and $\nu(y)$. So $\mathbb{R} \in \mathbf{HOD}$ implies that $\mathbb{R}$ has a definable well-order.

If we drop the ordinals and ask for sets that have a name without parameters, then we cannot write this as one formula. Suppose that one formula did this in each model of ZF. There are only countably many names. So in a model with uncountably many ordinals some ordinal has no name. The least one would then have a name.
:::

## What is known on the inclusions

$\mathbf{HOD}$ is an inner model, so $\mathbf{L} \subseteq \mathbf{HOD}$ by @thm:cstr-minimal. If $\mathbf{V} = \mathbf{L}$, then all three classes are equal. The other cases need forcing, and here we only state them.

- $\mathbf{L} = \mathbf{HOD} \ne \mathbf{V}$ is possible. There are extensions $\mathbf{L}[G]$ by a homogeneous forcing in which $\mathbf{HOD}$ is still $\mathbf{L}$ [@fuchshamkinsreitz2015]. In such an extension no formula with ordinals can pick a new set of ordinals.
- $\mathbf{L} \ne \mathbf{HOD} = \mathbf{V}$ is possible. We can write each set into the values of the function $\kappa \mapsto 2^\kappa$, so that it gets a name from ordinals. A proof is in [@fuchshamkinsreitz2015], and the idea goes back to [@mcaloon1971].

So "$\mathbf{V} = \mathbf{HOD}$" is not decided by ZFC. ZF with this sentence proves the axiom of choice, and the function $E$ even gives a definable well-order of $\mathbf{V}$. The sentence $\mathbf{V} = \mathbf{L}$ is true in $\mathbf{L}$. Is $\mathbf{V} = \mathbf{HOD}$ true in $\mathbf{HOD}$? @exr:cstr-hod-hod asks where the proof for $\mathbf{L}$ breaks.

Section 6.8 of this volume uses the idea of $\mathbf{HOD}$ in a new place. There the sets are named with ordinals and with some, but not all, of the new reals, and choice fails in the model that they form.

::: check chk:cstr-hod
1. Why is each real with a finite description, such as the set of the primes, in $\mathbf{HOD}$?
2. Let $x, y \in \mathrm{OD}$. Show that $\{x, y\}$ and $x \cup y$ are in $\mathrm{OD}$. Is each element of $x$ in $\mathrm{OD}$?
3. Order the sequences $(2)$, $(0, 2)$, $(1, 1)$, $(2, 0)$ and $(0, 0, 1)$.
4. Why does the proof of @lem:cstr-od-meaning give a theorem for each formula, and not one theorem?
:::
