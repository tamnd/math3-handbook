---
title: Finite types, natural numbers and integers
---

This section gives the types of data that the volume uses: the empty type, the unit type, the type $\mathbf{2}$, sums, the finite types $\mathrm{Fin}(n)$, the natural numbers and the integers. Each type has constructors, an eliminator and judgmental computation rules (@def:mltt-computation-rule). Each is an [[inductive-type|inductive type]] in the sense of F7 (@def:indt-recursor). In each eliminator below, $C$ is a family of types over the type in question.

## Empty, unit, two and sums

The *empty type* $\mathbf{0}$ has no constructor. Its eliminator gives $\mathrm{ind}_{\mathbf{0}}(C) : \Pi(x : \mathbf{0})\, C(x)$ for each family $C$. It has no computation rule, since there is no constructor to compute on. Read as logic, it says that from an element of $\mathbf{0}$ everything follows.

The *unit type* $\mathbf{1}$ has one constructor $\star : \mathbf{1}$. From $c : C(\star)$ its eliminator gives $\mathrm{ind}_{\mathbf{1}}(C, c) : \Pi(x : \mathbf{1})\, C(x)$, with $\mathrm{ind}_{\mathbf{1}}(C, c, \star) \equiv c$.

The type $\mathbf{2}$ has two constructors $0_{\mathbf{2}}, 1_{\mathbf{2}} : \mathbf{2}$. From $c_0 : C(0_{\mathbf{2}})$ and $c_1 : C(1_{\mathbf{2}})$ its eliminator gives $\mathrm{ind}_{\mathbf{2}}(C, c_0, c_1) : \Pi(x : \mathbf{2})\, C(x)$, with

$$ \mathrm{ind}_{\mathbf{2}}(C, c_0, c_1, 0_{\mathbf{2}}) \equiv c_0, \qquad \mathrm{ind}_{\mathbf{2}}(C, c_0, c_1, 1_{\mathbf{2}}) \equiv c_1. $$

The exchange of @sec:mltt-opening is $\mathrm{exch} := \mathrm{ind}_{\mathbf{2}}(\lambda x.\, \mathbf{2}, 1_{\mathbf{2}}, 0_{\mathbf{2}})$, and its two lines are the two rules. Now we prove $\Pi(x : \mathbf{2})\, \mathrm{exch}(\mathrm{exch}(x)) = x$. Take the family $C(x) := (\mathrm{exch}(\mathrm{exch}(x)) = x)$. Since $\mathrm{exch}(\mathrm{exch}(0_{\mathbf{2}})) \equiv 0_{\mathbf{2}}$, the conversion rule gives $\mathrm{refl}_{0_{\mathbf{2}}} : C(0_{\mathbf{2}})$, and in the same way $\mathrm{refl}_{1_{\mathbf{2}}} : C(1_{\mathbf{2}})$. So $\mathrm{ind}_{\mathbf{2}}(C, \mathrm{refl}_{0_{\mathbf{2}}}, \mathrm{refl}_{1_{\mathbf{2}}})$ is the proof. It is a path for each $x$, and a judgement only at the two constructors.

The *sum* $A + B$ of two types has the constructors $\mathrm{inl} : A \to A + B$ and $\mathrm{inr} : B \to A + B$. From $f : \Pi(a : A)\, C(\mathrm{inl}(a))$ and $g : \Pi(b : B)\, C(\mathrm{inr}(b))$ its eliminator gives $\mathrm{ind}_{+}(C, f, g) : \Pi(x : A + B)\, C(x)$, with

$$ \mathrm{ind}_{+}(C, f, g, \mathrm{inl}(a)) \equiv f(a), \qquad \mathrm{ind}_{+}(C, f, g, \mathrm{inr}(b)) \equiv g(b). $$

## The finite types

We build the finite types from $\mathbf{0}$, $\mathbf{1}$ and sums, one new element at a time.

::: definition def:mltt-finite-types (Finite types) {lean="none: a definition of the type theory of the volume, which is not Lean"}
The finite type $\mathrm{Fin}(n)$ for $n = 0, 1, 2, \dots$ is defined by recursion on $n$:

$$ \mathrm{Fin}(0) := \mathbf{0}, \qquad \mathrm{Fin}(n + 1) := \mathrm{Fin}(n) + \mathbf{1}. $$

The elements of $\mathrm{Fin}(n)$ have the names $0, 1, \dots, n - 1$. In $\mathrm{Fin}(n + 1)$ the new element $\mathrm{inr}(\star)$ has the name $n$, and $\mathrm{inl}(k)$ has the name of $k : \mathrm{Fin}(n)$.
:::

For example, $\mathrm{Fin}(1) = \mathbf{0} + \mathbf{1}$ has the one element $0 = \mathrm{inr}(\star)$. The three elements of $\mathrm{Fin}(3) = ((\mathbf{0} + \mathbf{1}) + \mathbf{1}) + \mathbf{1}$ are

$$ 0 = \mathrm{inl}(\mathrm{inl}(\mathrm{inr}(\star))), \qquad 1 = \mathrm{inl}(\mathrm{inr}(\star)), \qquad 2 = \mathrm{inr}(\star). $$

In $\mathrm{Fin}(n)$, an element with $j$ letters $\mathrm{inl}$ in front of $\mathrm{inr}(\star)$ has the name $n - 1 - j$. Here the recursion is on a numeral that we write down, outside the theory: for each $n$ the definition gives a closed type. @sec:mltt-universes makes $\mathrm{Fin}$ one function $\mathbb{N} \to \mathcal{U}_0$ inside the theory, by the eliminator of $\mathbb{N}$ into a universe. A function out of $\mathrm{Fin}(n)$ is given by its $n$ values, by the eliminators of $+$ and $\mathbf{1}$, and $\mathrm{Fin}(0)$ has the empty function from $\mathrm{ind}_{\mathbf{0}}$.

## The natural numbers

The type $\mathbb{N}$ has the constructors $0 : \mathbb{N}$ and $\mathrm{succ} : \mathbb{N} \to \mathbb{N}$. Its eliminator is induction. From $c : C(0)$ and $s : \Pi(n : \mathbb{N})\, (C(n) \to C(\mathrm{succ}(n)))$ it gives $\mathrm{ind}_{\mathbb{N}}(C, c, s) : \Pi(n : \mathbb{N})\, C(n)$, with the computation rules

$$ \mathrm{ind}_{\mathbb{N}}(C, c, s, 0) \equiv c, \qquad \mathrm{ind}_{\mathbb{N}}(C, c, s, \mathrm{succ}(n)) \equiv s(n, \mathrm{ind}_{\mathbb{N}}(C, c, s, n)). $$ {#eq:mltt-nat-rules}

We write $1 := \mathrm{succ}(0)$, $2 := \mathrm{succ}(1)$, and so on. When $C$ does not depend on $n$, the eliminator is recursion. *Addition* is recursion on the second argument:

$$ m + 0 := m, \qquad m + \mathrm{succ}(n) := \mathrm{succ}(m + n). $$

That is, $m + n := \mathrm{ind}_{\mathbb{N}}(\lambda k.\, \mathbb{N},\ m,\ \lambda k\, r.\, \mathrm{succ}(r),\ n)$, and the two lines are the two rules @eq:mltt-nat-rules.

::: example ex:mltt-two-plus-two (Two and two)
The checker proves $2 + 2 \equiv 4$ by computation. Each step unfolds a numeral or applies one of the two lines of addition:

$$ \begin{aligned} 2 + 2 &\equiv 2 + \mathrm{succ}(1) \equiv \mathrm{succ}(2 + 1) \equiv \mathrm{succ}(2 + \mathrm{succ}(0)) \\ &\equiv \mathrm{succ}(\mathrm{succ}(2 + 0)) \equiv \mathrm{succ}(\mathrm{succ}(2)) \equiv 4. \end{aligned} $$

The steps are, in order: the numeral $2$, the second line of addition, the numeral $1$, the second line again, the first line, and the numerals $3$ and $4$. So $\mathrm{refl}_4 : 2 + 2 = 4$ by the conversion rule.
:::

The same computation works for a variable on the left, but not on the right. For a variable $n : \mathbb{N}$ we have $n + 0 \equiv n$ by the first line. The term $0 + n$ does not compute: the eliminator waits for $n$ to be a constructor. Both $0 + n$ and $n$ are normal forms, and they differ, so the checker refuses $0 + n \equiv n$. F7 saw the same thing in Lean's kernel (@prop:cic-nat-add). We prove a path instead.

::: example ex:mltt-zero-plus (A path, not a judgement)
We build $\Pi(n : \mathbb{N})\, (0 + n = n)$ by induction with $C(n) := (0 + n = n)$. For $0$, we have $0 + 0 \equiv 0$, so $\mathrm{refl}_0 : C(0)$. For the step, let $p : 0 + n = n$. Then $0 + \mathrm{succ}(n) \equiv \mathrm{succ}(0 + n)$ by the second line. The function $\mathrm{succ}$ acts on paths (@prop:idty-ap), and it takes $p$ to a path $\mathrm{succ}(0 + n) = \mathrm{succ}(n)$, which is an element of $C(\mathrm{succ}(n))$.
:::

A function defined by recursion is unique, up to a path at each point. The proof is the model for all such statements in the volume.

::: proposition prop:mltt-nat-unique (Uniqueness of the eliminator of the natural numbers) {lean="none: a statement about paths of the type theory of the volume; Lean's Eq has the same proof"}
Let $C$ be a family over $\mathbb{N}$, with $c : C(0)$ and $s : \Pi(n : \mathbb{N})\, (C(n) \to C(\mathrm{succ}(n)))$. Let $f, g : \Pi(n : \mathbb{N})\, C(n)$ come with paths

$$ f(0) = c, \quad g(0) = c, \quad f(\mathrm{succ}(n)) = s(n, f(n)), \quad g(\mathrm{succ}(n)) = s(n, g(n)) $$

for each $n : \mathbb{N}$. Then there is an element of $\Pi(n : \mathbb{N})\, (f(n) = g(n))$.
:::

::: proof
We use induction on $n$ with the family $D(n) := (f(n) = g(n))$. Write $\alpha$, $\beta$ for the two paths at $0$ and $\varphi(n)$, $\gamma(n)$ for the two paths at $\mathrm{succ}(n)$.

At $0$, compose $\alpha : f(0) = c$ with the inverse of $\beta : g(0) = c$. This gives $f(0) = g(0)$, by symmetry and transitivity of paths (@prop:idty-symm, @prop:idty-trans).

For the step, let $h : f(n) = g(n)$. The function $s(n, -) : C(n) \to C(\mathrm{succ}(n))$ acts on paths (@prop:idty-ap), so $h$ gives a path $s(n, f(n)) = s(n, g(n))$. Compose three paths: $\varphi(n)$ from $f(\mathrm{succ}(n))$ to $s(n, f(n))$, then this path to $s(n, g(n))$, then the inverse of $\gamma(n)$ to $g(\mathrm{succ}(n))$. The result is an element of $D(\mathrm{succ}(n))$. The eliminator of $\mathbb{N}$ now gives $\Pi(n : \mathbb{N})\, D(n)$.
:::

The eliminator itself satisfies the hypotheses with the paths $\mathrm{refl}$, by @eq:mltt-nat-rules. So each $f$ with the hypotheses agrees with $\mathrm{ind}_{\mathbb{N}}(C, c, s)$ at each point. F7 states the same fact with Lean's equality and concludes $f = g$ as functions (@prop:indt-induction). That last step needs function extensionality, which this volume proves in Chapter 4 from univalence.

## The integers

::: definition def:mltt-integers (Integers) {lean="none: the integers of Lean have two constructors, not the three of the volume"}
The type $\mathbb{Z}$ of integers has three constructors,

$$ \mathrm{zero} : \mathbb{Z}, \qquad \mathrm{pos} : \mathbb{N} \to \mathbb{Z}, \qquad \mathrm{neg} : \mathbb{N} \to \mathbb{Z}. $$

We read $\mathrm{pos}(n)$ as the integer $n + 1$ and $\mathrm{neg}(n)$ as $-(n + 1)$. From $c : C(\mathrm{zero})$, $p : \Pi(n : \mathbb{N})\, C(\mathrm{pos}(n))$ and $q : \Pi(n : \mathbb{N})\, C(\mathrm{neg}(n))$ the eliminator gives $\mathrm{ind}_{\mathbb{Z}}(C, c, p, q) : \Pi(z : \mathbb{Z})\, C(z)$. It computes to $c$ on $\mathrm{zero}$, to $p(n)$ on $\mathrm{pos}(n)$ and to $q(n)$ on $\mathrm{neg}(n)$.
:::

Each integer has exactly one constructor form, so there is no quotient and no proof that two forms agree. @fig:mltt-integers shows the three constructors on a line. The *successor* and the *predecessor* are defined by cases, with a second case split on $n$ inside $\mathrm{pos}$ and $\mathrm{neg}$:

$$ \begin{aligned} \mathrm{succ}(\mathrm{zero}) &:= \mathrm{pos}(0), & \mathrm{pred}(\mathrm{zero}) &:= \mathrm{neg}(0), \\ \mathrm{succ}(\mathrm{pos}(n)) &:= \mathrm{pos}(\mathrm{succ}(n)), & \mathrm{pred}(\mathrm{neg}(n)) &:= \mathrm{neg}(\mathrm{succ}(n)), \\ \mathrm{succ}(\mathrm{neg}(0)) &:= \mathrm{zero}, & \mathrm{pred}(\mathrm{pos}(0)) &:= \mathrm{zero}, \\ \mathrm{succ}(\mathrm{neg}(\mathrm{succ}(n))) &:= \mathrm{neg}(n), & \mathrm{pred}(\mathrm{pos}(\mathrm{succ}(n))) &:= \mathrm{pos}(n). \end{aligned} $$ {#eq:mltt-int-succ}

::: figure fig:mltt-integers {fig=f11-mltt-integers width=1.0}
The integers from $-4$ to $4$ with their constructors. The middle point is $\mathrm{zero}$, the points $\mathrm{pos}(n)$ stand at $n + 1$ on the right, and the points $\mathrm{neg}(n)$ stand at $-(n + 1)$ on the left. The arcs above the line are the successor. The arc from $\mathrm{neg}(0)$ to $\mathrm{zero}$ and the arc from $\mathrm{zero}$ to $\mathrm{pos}(0)$ change the constructor. All other arcs keep it, and on the left they lower the argument $n$.
:::

The same word $\mathrm{succ}$ names the constructor of $\mathbb{N}$ and the function on $\mathbb{Z}$, and the type of the argument tells which one is meant.

::: proposition prop:mltt-int-successor (Successor and predecessor are inverse) {lean="none: a statement about paths of the type theory of the volume, with the integers of def:mltt-integers"}
For each $z : \mathbb{Z}$ there are paths $\mathrm{succ}(\mathrm{pred}(z)) = z$ and $\mathrm{pred}(\mathrm{succ}(z)) = z$.
:::

::: proof
We prove the first statement by the eliminator of $\mathbb{Z}$ with the family $C(z) := (\mathrm{succ}(\mathrm{pred}(z)) = z)$. Inside the case $\mathrm{pos}(n)$ we split $n$ into $0$ and $\mathrm{succ}(m)$ by the eliminator of $\mathbb{N}$, with no use of the hypothesis. In each of the four cases both sides compute to the same constructor term by @eq:mltt-int-succ, and $\mathrm{refl}$ is the path:

1. $\mathrm{succ}(\mathrm{pred}(\mathrm{zero})) \equiv \mathrm{succ}(\mathrm{neg}(0)) \equiv \mathrm{zero}$;
2. $\mathrm{succ}(\mathrm{pred}(\mathrm{pos}(0))) \equiv \mathrm{succ}(\mathrm{zero}) \equiv \mathrm{pos}(0)$;
3. $\mathrm{succ}(\mathrm{pred}(\mathrm{pos}(\mathrm{succ}(m)))) \equiv \mathrm{succ}(\mathrm{pos}(m)) \equiv \mathrm{pos}(\mathrm{succ}(m))$;
4. $\mathrm{succ}(\mathrm{pred}(\mathrm{neg}(n))) \equiv \mathrm{succ}(\mathrm{neg}(\mathrm{succ}(n))) \equiv \mathrm{neg}(n)$.

The second statement has the same proof, with the split of $n$ in the case $\mathrm{neg}(n)$:

1. $\mathrm{pred}(\mathrm{succ}(\mathrm{zero})) \equiv \mathrm{pred}(\mathrm{pos}(0)) \equiv \mathrm{zero}$;
2. $\mathrm{pred}(\mathrm{succ}(\mathrm{pos}(n))) \equiv \mathrm{pred}(\mathrm{pos}(\mathrm{succ}(n))) \equiv \mathrm{pos}(n)$;
3. $\mathrm{pred}(\mathrm{succ}(\mathrm{neg}(0))) \equiv \mathrm{pred}(\mathrm{zero}) \equiv \mathrm{neg}(0)$;
4. $\mathrm{pred}(\mathrm{succ}(\mathrm{neg}(\mathrm{succ}(m)))) \equiv \mathrm{pred}(\mathrm{neg}(m)) \equiv \mathrm{neg}(\mathrm{succ}(m))$.
:::

Each case is $\mathrm{refl}$, but the proof is not a judgement for a variable $z$. The term $\mathrm{succ}(\mathrm{pred}(z))$ waits for $z$ to be a constructor, as $0 + n$ did. Chapter 3 uses this proposition to make $\mathrm{succ}$ an equivalence of $\mathbb{Z}$. In Chapter 8, the universal cover of the circle sends the loop to this equivalence.

## Sorted pairs

Σ-types let a type carry the proof of a property of its elements. Define the order on $\mathbb{N}$ by $(m \le n) := \Sigma(k : \mathbb{N})\, (m + k = n)$. A proof of $m \le n$ is a difference $k$ with a path. The type of *sorted pairs* is

$$ S := \sum_{m : \mathbb{N}} \sum_{n : \mathbb{N}} (m \le n). $$

We write $(m, n, k, p)$ for the element $(m, (n, (k, p)))$. A sorted pair is given by its first entry and a difference, so we expect $S$ to match $\mathbb{N} \times \mathbb{N}$. Define

$$ F((m, k)) := (m, m + k, k, \mathrm{refl}_{m + k}), \qquad G((m, n, k, p)) := (m, k), $$

each by the eliminators of the Σ-types. On each pair, $G(F((m, k))) \equiv (m, k)$ by computation. So for a variable $w : \mathbb{N} \times \mathbb{N}$, the eliminator of Σ with the case $\lambda m\, k.\, \mathrm{refl}_{(m, k)}$ gives $G(F(w)) = w$. The other composite sends $(m, n, k, p)$ to $(m, m + k, k, \mathrm{refl}_{m + k})$. To get a path back to $(m, n, k, p)$ we must replace $n$ by $m + k$ and $p$ by $\mathrm{refl}_{m + k}$, both at once. The eliminator of Σ only splits a tuple into its parts, so it cannot do this. @sec:mltt-identity finishes the example with based path induction on $p$.

::: check chk:mltt-data

1. Compute $1 + 3$ step by step, and name the rule of each step.
2. Give the element $1$ of $\mathrm{Fin}(4)$ as a term built from $\mathrm{inl}$, $\mathrm{inr}$ and $\star$.
3. Compute $\mathrm{pred}(\mathrm{pred}(\mathrm{pos}(0)))$ and read the result as an integer.
4. Define $\mathrm{double} : \mathbb{N} \to \mathbb{N}$ by recursion, and decide whether $\mathrm{double}(n) \equiv n + n$ for a variable $n$.
:::
