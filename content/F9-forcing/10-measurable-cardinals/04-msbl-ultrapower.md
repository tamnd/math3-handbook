---
title: The ultrapower of the universe
---

In F2 the ultrapower of a structure $\mathfrak{B}$ consists of classes of functions from an index set to $B$. Now we take for $\mathfrak{B}$ the universe $\mathbf{V}$ with the relation $\in$. This is not a set, so we have to be careful in three places. The classes of functions are too large, truth in $\mathbf{V}$ is not one formula, and the result is a class and not a set.

Let $S$ be a set and $U$ an ultrafilter on $S$. In this section a *function* $f, g, \dots$ is always a function with domain $S$ and with any sets as values.

## The classes

For functions $f$ and $g$ let
$$ f =_U g \iff \{s \in S : f(s) = g(s)\} \in U, \qquad f \in_U g \iff \{s \in S : f(s) \in g(s)\} \in U . $$ {#eq:msbl-ult-relations}
As in F2, the relation $=_U$ is an equivalence relation, and $\in_U$ respects it. But the functions $g$ with $g =_U f$ form a proper class if $U$ contains a set that is not $S$: outside this set $g$ can have any values. A proper class cannot be an element of anything. We use a trick from Dana Scott and keep only the functions of the least possible rank (@def:cum-rank).

::: definition def:msbl-ultrapower (Ultrapower of the universe)
For a function $f$ let $[f]$ be the set of all $g$ with $g =_U f$ such that no $g'$ with $g' =_U f$ has a smaller rank than $g$. The **ultrapower of the universe** by $U$ is the class
$$ \operatorname{Ult}(\mathbf{V}, U) = \{[f] : f \text{ is a function with domain } S\} $$
with the relation $E$ given by $[f] \mathrel{E} [g]$ if and only if $f \in_U g$.
:::

The set $[f]$ is not empty, and it is a set, since it is contained in some $V_\alpha$. We have $[f] = [g]$ if and only if $f =_U g$. So $\operatorname{Ult}(\mathbf{V}, U)$ is a class that is defined by a formula with the parameter $U$, and so is $E$. @fig:msbl-ultrapower shows two functions with the same class.

::: figure fig:msbl-ultrapower {fig=f9-msbl-ultrapower width=0.8}
Two functions $f$ and $g$ on $S$ that agree on a large set. The part of $S$ on which they differ has measure $0$. So they are the same element $[f] = [g]$ of the ultrapower.
:::

## Łoś's theorem, formula by formula

In F2 the theorem of Łoś (@thm:lsk-los) is one statement about all formulas. Here it cannot be: "$\varphi$ is true in $\mathbf{V}$" is not a formula with the variable $\varphi$, by Tarski's theorem (@thm:inc-tarski). So we get a schema: one theorem for each formula. For a formula $\varphi$ let $\varphi^{\operatorname{Ult}}$ be the formula that we get when $\in$ is replaced by $E$ and all quantifiers range over $\operatorname{Ult}(\mathbf{V}, U)$.

::: theorem thm:msbl-los (Łoś's theorem for the universe)
Let $\varphi(x_1, \dots, x_n)$ be a formula of set theory. ZFC proves: for each ultrafilter $U$ on a set $S$ and all functions $f_1, \dots, f_n$ with domain $S$,
$$ \varphi^{\operatorname{Ult}}([f_1], \dots, [f_n]) \iff \{s \in S : \varphi(f_1(s), \dots, f_n(s))\} \in U . $$ {#eq:msbl-los}
:::

::: proof
We use induction on $\varphi$. The induction takes place outside of ZFC: from the proofs for the parts of $\varphi$ we build a proof for $\varphi$. We write $\| \varphi \|$ for the set on the right side of @eq:msbl-los.

For $x_1 = x_2$ and $x_1 \in x_2$ the claim is the definition. For $\neg \varphi$ and $\varphi \wedge \psi$ it follows from two facts on ultrafilters: $S \setminus A \in U$ if and only if $A \notin U$, and $A \cap B \in U$ if and only if $A \in U$ and $B \in U$.

Let $\varphi$ be $\exists y\, \psi(y, x_1, \dots, x_n)$. If $\varphi^{\operatorname{Ult}}$ is true for $[f_1], \dots, [f_n]$, then there is a function $g$ such that $\psi^{\operatorname{Ult}}$ is true for $[g], [f_1], \dots, [f_n]$. By the claim for $\psi$ the set $\| \psi(g, f_1, \dots, f_n) \|$ is in $U$. It is a subset of $\| \varphi(f_1, \dots, f_n) \|$, so this set is in $U$ as well.

Conversely let $A = \| \varphi(f_1, \dots, f_n) \| \in U$. For each $s \in A$ there is a $y$ with $\psi(y, f_1(s), \dots, f_n(s))$. The possible $y$ can form a proper class. So we take the set of those of least rank, and by the axiom of choice we choose an element $g(s)$ of this set for each $s \in A$. For $s \notin A$ let $g(s) = \emptyset$. Then $A \subseteq \| \psi(g, f_1, \dots, f_n) \|$. So this set is in $U$, and by the claim for $\psi$ the formula $\varphi^{\operatorname{Ult}}$ is true for $[f_1], \dots, [f_n]$.
:::

For a set $x$ let $c_x$ be the constant function on $S$ with the value $x$. If we put constant functions into @eq:msbl-los, then the set on the right side is $S$ or $\emptyset$. So we get for each $\varphi$
$$ \varphi^{\operatorname{Ult}}([c_{x_1}], \dots, [c_{x_n}]) \iff \varphi(x_1, \dots, x_n) . $$ {#eq:msbl-constants}
In particular each axiom of ZFC is true in $\operatorname{Ult}(\mathbf{V}, U)$. This is so for each ultrafilter, also for one on $\omega$.

## When the ultrapower is well founded

We want to compare $\operatorname{Ult}(\mathbf{V}, U)$ with $\mathbf{V}$, and for this we want a transitive class. A class with a relation has a transitive collapse if the relation is well founded, set-like and extensional.

::: theorem thm:msbl-ultrapower-wf (Well-founded ultrapowers)
Let $U$ be an ultrafilter on a set $S$. The relation $E$ of $\operatorname{Ult}(\mathbf{V}, U)$ is well founded if and only if $U$ is countably complete. In this case there are exactly one transitive class $M$ and exactly one isomorphism $\pi$ from $(\operatorname{Ult}(\mathbf{V}, U), E)$ to $(M, \in)$.
:::

::: proof
The proof has three parts. If $U$ is countably complete, then an infinite decreasing sequence for $E$ would give a decreasing sequence of sets at one point $s$. If $U$ is not countably complete, then we write down a decreasing sequence. In the good case recursion on $E$ gives the collapse.

*Countably complete ultrafilters.* Let $U$ be countably complete, and suppose that some nonempty set of elements of the ultrapower has no minimal element for $E$. Then we can choose functions $f_0, f_1, \dots$ with $[f_{n + 1}] \mathrel{E} [f_n]$ for each $n$. The sets $B_n = \{s : f_{n + 1}(s) \in f_n(s)\}$ are in $U$, and so is $\bigcap_n B_n$. Take an $s$ in this intersection. Then $f_0(s) \ni f_1(s) \ni f_2(s) \ni \dots$, against the axiom of foundation.

*Other ultrafilters.* Let $A_n \in U$ for $n \in \omega$ with $\bigcap_n A_n \notin U$. We can replace $A_n$ by $A_0 \cap \dots \cap A_n$ and then remove $\bigcap_n A_n$ from each set, since the complement of this intersection is in $U$. So we may assume that $A_0 \supseteq A_1 \supseteq \dots$ and $\bigcap_n A_n = \emptyset$. For $s \in S$ let $r(s)$ be the number of the $n$ with $s \in A_n$, which is finite, and let $f_n(s) = \max(r(s) - n, 0)$. For $s \in A_n$ we have $r(s) \ge n + 1$, so $f_{n + 1}(s) \in f_n(s)$. Hence $[f_{n + 1}] \mathrel{E} [f_n]$ for each $n$, and $E$ is not well founded.

*The collapse.* Let $U$ be countably complete. The relation $E$ is *extensional*, since the axiom of extensionality is true in the ultrapower by @thm:msbl-los. It is *set-like*: if $[g] \mathrel{E} [f]$, then we can change $g$ on a set of measure $0$ and get $g(s) \in f(s) \cup \{\emptyset\}$ for all $s$. The functions of this kind form a set, so the $[g]$ with $[g] \mathrel{E} [f]$ form a set.

By @thm:absm-recursion there is exactly one class function $\pi$ on $\operatorname{Ult}(\mathbf{V}, U)$ with
$$ \pi(x) = \{\pi(y) : y \mathrel{E} x\} . $$ {#eq:msbl-collapse}
Let $M$ be the class of its values. Then $M$ is transitive, and $y \mathrel{E} x$ implies $\pi(y) \in \pi(x)$. The rest is as in the theorem of Mostowski for sets (@thm:tfr-mostowski). First, $\pi$ is injective. If not, take an $x$ that is minimal for $E$ with $\pi(x) = \pi(x')$ for some $x' \ne x$. There is one, since $E$ is well founded and set-like. For $y \mathrel{E} x$ there is a $y' \mathrel{E} x'$ with $\pi(y) = \pi(y')$, and $y = y'$ by the choice of $x$. For $y' \mathrel{E} x'$ there is a $y \mathrel{E} x$ with $\pi(y) = \pi(y')$, and again $y = y'$. So $x$ and $x'$ have the same elements for $E$, and $x = x'$. Second, if $\pi(y) \in \pi(x)$, then $\pi(y) = \pi(z)$ for some $z \mathrel{E} x$. So $y = z$ and $y \mathrel{E} x$. An isomorphism to a transitive class must satisfy @eq:msbl-collapse, so $\pi$ and $M$ are unique.
:::

The word "class" in this proof always means a class with a definition. Here the definition of $M$ and $\pi$ uses only the parameter $U$. The theorem about "all transitive classes" is again a schema.

We see that the functions in @eq:msbl-descending were no accident. The table in Section 10.1 is the proof of the second part for $S = \omega$ and $A_n = \{k : k > n\}$.

## The embedding

From now on let $U$ be countably complete. We forget the class $\operatorname{Ult}(\mathbf{V}, U)$ and work with its collapse $M$. We write $[f]$ for the element $\pi([f])$ of $M$. So each element of $M$ is $[f]$ for some function $f$ on $S$, and
$$ [f] \in [g] \iff \{s : f(s) \in g(s)\} \in U, \qquad [f] = [g] \iff \{s : f(s) = g(s)\} \in U . $$ {#eq:msbl-brackets}
For a set $x$ let $j(x) = [c_x]$. This defines a class function $j : \mathbf{V} \to M$.

Since $\pi$ is an isomorphism, @thm:msbl-los is true for $M$: for each formula $\varphi$, the relativization $\varphi^M([f_1], \dots, [f_n])$ is true if and only if $\{s : \varphi(f_1(s), \dots, f_n(s))\} \in U$. With constant functions we get
$$ \varphi(x_1, \dots, x_n) \iff \varphi^M(j(x_1), \dots, j(x_n)) . $$ {#eq:msbl-elementary}

What is $M$? It is a transitive class, and each axiom of ZFC is true in it. It contains all ordinals. If $\alpha$ is an ordinal, then $j(\alpha)$ is an ordinal of $M$, and $j$ is increasing on the ordinals. So $j(\alpha) \ge \alpha$, since an increasing map on the ordinals never goes below its argument. Hence $\alpha \in M$, because $M$ is transitive. So $M$ is an [[inner-model]] in which the axiom of choice is true.

If $U$ is principal, then nothing new comes out: $M = \mathbf{V}$ and $j$ is the identity (@exr:msbl-principal-ult). In the next section we look at a nonprincipal $U$ on a measurable cardinal. Then $M$ is not $\mathbf{V}$, and $j$ moves an ordinal.

::: check chk:msbl-ultrapower
1. Let $U$ be an ultrafilter on $S$. Which element of the ultrapower satisfies the definition of the empty set? Describe all functions in its class for $=_U$.
2. Let $f(s) = \{a(s), b(s)\}$ for two functions $a$ and $b$. Show that $[f] = \{[a], [b]\}$ in $M$.
3. Where does the proof of @thm:msbl-los use that $U$ is an ultrafilter and not only a filter?
4. Let $U$ be a nonprincipal ultrafilter on $\omega$. The sentence "there is no infinite decreasing sequence of ordinals" is true in $\operatorname{Ult}(\mathbf{V}, U)$. Why is this no contradiction to @eq:msbl-descending?
:::
