---
title: Sets with Boolean values
---

Take the algebra $\mathbb{B} = \{0, a, b, 1\}$ with two atoms, so $b = \neg a$. Now draw trees again, and write an element of $\mathbb{B}$ at each edge. Let
$$ \sigma = \{(\emptyset, a)\}, \qquad \check{1} = \{(\emptyset, 1)\}, \qquad \tau = \{(\emptyset, 1), (\check{1}, b)\} , $$
as in @fig:fpax-boolean-tree. We read an edge as a promise: "$\emptyset$ is an element of $\sigma$, with the value $a$". Is $\sigma$ an element of $\tau$?

::: figure fig:fpax-boolean-tree {fig=f9-fpax-boolean-tree width=0.7}
The names $\sigma$ and $\tau$ over the algebra $\{0, a, b, 1\}$. The value of each element stands at its edge. Below $\check{1}$ there is one more edge.
:::

Think of two possible worlds, $a$ and $b$. In the world $a$ the set $\sigma$ is $\{\emptyset\} = 1$, and $\tau$ is $\{\emptyset\}$ too. So $\sigma \notin \tau$. In the world $b$ we have $\sigma = \emptyset$ and $\tau = \{\emptyset, 1\}$, and $\sigma \in \tau$. So the statement $\sigma \in \tau$ should have the value $b$. This section finds the value without the worlds, by a calculation in $\mathbb{B}$. For most algebras there are no worlds, since there are no atoms, and the calculation still works.

## The definition

Let $\mathbb{B}$ be a complete Boolean algebra (@def:fpos-complete-algebra) with $0 \ne 1$. We write $x \Rightarrow y$ for $\neg x \vee y$. One rule is used all the time:
$$ z \le (x \Rightarrow y) \quad \text{if and only if} \quad z \wedge x \le y . $$ {#eq:fpax-implies}
Indeed, $z \le \neg x \vee y$ gives $z \wedge x \le y \wedge x$. If $z \wedge x \le y$, then $z = (z \wedge x) \vee (z \wedge \neg x) \le y \vee \neg x$. We also use the law $x \wedge \bigvee S = \bigvee \{x \wedge s : s \in S\}$ of Section 4.6.

::: definition def:fpax-boolean-valued-model (Boolean-valued model)
A *$\mathbb{B}$-name* is a set of pairs $(\pi, a)$, where $\pi$ is a $\mathbb{B}$-name and $a \in \mathbb{B}$. The class of all $\mathbb{B}$-names is $\mathbf{V}^{\mathbb{B}}$. For $\mathbb{B}$-names we define the **values** in $\mathbb{B}$ by
$$ \lVert \pi \in \tau \rVert = \bigvee_{(\rho, b) \in \tau} b \wedge \lVert \pi = \rho \rVert, \qquad \lVert \sigma \subseteq \tau \rVert = \bigwedge_{(\pi, a) \in \sigma} \bigl( a \Rightarrow \lVert \pi \in \tau \rVert \bigr) , $$ {#eq:fpax-values}
and $\lVert \sigma = \tau \rVert = \lVert \sigma \subseteq \tau \rVert \wedge \lVert \tau \subseteq \sigma \rVert$. For the logical signs let
$$ \lVert \bot \rVert = 0, \qquad \lVert \varphi \to \psi \rVert = \lVert \varphi \rVert \Rightarrow \lVert \psi \rVert, \qquad \lVert \forall x\, \varphi(x) \rVert = \bigwedge_{\tau \in \mathbf{V}^{\mathbb{B}}} \lVert \varphi(\tau) \rVert . $$
The class $\mathbf{V}^{\mathbb{B}}$ with these values is the **Boolean-valued model** over $\mathbb{B}$.
:::

The other signs are abbreviations as in Section 12.3. This gives $\lVert \neg \varphi \rVert = \neg \lVert \varphi \rVert$, $\lVert \varphi \wedge \psi \rVert = \lVert \varphi \rVert \wedge \lVert \psi \rVert$, a join for "or", and $\lVert \exists x\, \varphi(x) \rVert = \bigvee_\tau \lVert \varphi(\tau) \rVert$.

*Is this well defined?* Put the first formula into the second. The value of $\sigma = \tau$ needs the values of $\pi = \rho$ only for $\pi, \rho \in \operatorname{dom}(\sigma) \cup \operatorname{dom}(\tau)$. The larger of the two levels becomes smaller, as in @eq:fnam-levels. So by @thm:absm-recursion there is exactly one class function with these values. The meet over all names is a meet over a class, but the values form a subset of $\mathbb{B}$, and this is a set. The rules for formulas are a recursion outside of ZFC. For each formula $\varphi$ we get one definable function, and there is no single one for all $\varphi$.

::: example ex:fpax-membership (The value of σ ∈ τ)
For the names above we need two equations. The empty name has no entries, so $\lVert \emptyset \subseteq \sigma \rVert = 1$, and
$$ \lVert \sigma = \emptyset \rVert = \lVert \sigma \subseteq \emptyset \rVert = (a \Rightarrow \lVert \emptyset \in \emptyset \rVert) = (a \Rightarrow 0) = b . $$
For $\check{1}$ we get $\lVert \sigma \subseteq \check{1} \rVert = (a \Rightarrow 1) = 1$ and $\lVert \check{1} \subseteq \sigma \rVert = (1 \Rightarrow \lVert \emptyset \in \sigma \rVert) = a$. So $\lVert \sigma = \check{1} \rVert = a$. Now
$$ \lVert \sigma \in \tau \rVert = \bigl(1 \wedge \lVert \sigma = \emptyset \rVert\bigr) \vee \bigl(b \wedge \lVert \sigma = \check{1} \rVert\bigr) = b \vee (b \wedge a) = b . $$
This is the answer that the two worlds gave.
:::

In type theory a name is a tree with one more function, which gives the value at each branch. The recursion for the equality is the same, with $\inf$ and $\sup$ for the meet and the join.

```lean
universe u

inductive BSet (B : Type u) : Type (u + 1)
  | mk (ι : Type u) (name : ι → BSet B) (val : ι → B)

namespace BSet

variable {B : Type u} [CompleteBooleanAlgebra B]

def eq : BSet B → BSet B → B
  | mk _ s p, mk _ t q =>
    (⨅ i, p i ⇨ ⨆ j, q j ⊓ (s i).eq (t j)) ⊓ ⨅ j, q j ⇨ ⨆ i, p i ⊓ (s i).eq (t j)

def mem (x : BSet B) : BSet B → B
  | mk _ t q => ⨆ j, q j ⊓ x.eq (t j)

theorem eq_refl : ∀ x : BSet B, x.eq x = ⊤
  | mk _ s p => by
    have h i : p i ≤ p i ⊓ (s i).eq (s i) := by rw [eq_refl (s i), inf_top_eq]
    refine top_le_iff.1 (le_inf (le_iInf fun i => ?_) (le_iInf fun i => ?_)) <;>
      exact le_himp_iff.2 (inf_le_right.trans ((h i).trans (le_iSup_of_le i le_rfl)))

end BSet
```

If $B$ has only the elements $0$ and $1$, then this is the definition of Section 12.2 again.

## The laws of equality

In the calculus of Section 12.3 the laws of equality are rules. Here equality is a function that we have defined, and we must prove its laws.

::: proposition prop:fpax-bvm-equality (Laws of equality)
Let $\sigma, \tau, \rho$ be $\mathbb{B}$-names.

1. $\lVert \sigma = \sigma \rVert = 1$, and $a \le \lVert \pi \in \sigma \rVert$ for each $(\pi, a) \in \sigma$.
2. $\lVert \sigma = \tau \rVert = \lVert \tau = \sigma \rVert$.
3. $\lVert \sigma = \tau \rVert \wedge \lVert \tau = \rho \rVert \le \lVert \sigma = \rho \rVert$.
4. $\lVert \sigma = \tau \rVert \wedge \lVert \sigma \in \rho \rVert \le \lVert \tau \in \rho \rVert$.
5. $\lVert \sigma = \tau \rVert \wedge \lVert \rho \in \sigma \rVert \le \lVert \rho \in \tau \rVert$.
6. $\lVert \sigma = \tau \rVert \wedge \lVert \varphi(\sigma) \rVert \le \lVert \varphi(\tau) \rVert$ for each formula $\varphi(x)$, which can have other names in it.
:::

::: proof
*Part 1.* We use induction on the level of $\sigma$. Let $(\pi, a) \in \sigma$. Then $\lVert \pi = \pi \rVert = 1$ by the hypothesis, so $\lVert \pi \in \sigma \rVert \ge a \wedge \lVert \pi = \pi \rVert = a$. This is the second claim. It gives $(a \Rightarrow \lVert \pi \in \sigma \rVert) = 1$ for each entry. So $\lVert \sigma \subseteq \sigma \rVert = 1$.

*Part 2.* The definition is symmetric.

*Part 3.* We use induction on the largest of the three levels. Let $c = \lVert \sigma = \tau \rVert \wedge \lVert \tau = \rho \rVert$. We show $c \le \lVert \sigma \subseteq \rho \rVert$. By @eq:fpax-implies we must show $c \wedge a \le \lVert \pi \in \rho \rVert$ for each $(\pi, a) \in \sigma$. From $c \le \lVert \sigma \subseteq \tau \rVert$ we get
$$ c \wedge a \le \lVert \pi \in \tau \rVert = \bigvee_{(\upsilon, b) \in \tau} b \wedge \lVert \pi = \upsilon \rVert . $$
So it is enough to show $c \wedge b \wedge \lVert \pi = \upsilon \rVert \le \lVert \pi \in \rho \rVert$ for each $(\upsilon, b) \in \tau$. From $c \le \lVert \tau \subseteq \rho \rVert$ we get $c \wedge b \le \lVert \upsilon \in \rho \rVert$. Hence
$$ c \wedge b \wedge \lVert \pi = \upsilon \rVert \le \bigvee_{(\xi, d) \in \rho} d \wedge \lVert \pi = \upsilon \rVert \wedge \lVert \upsilon = \xi \rVert \le \bigvee_{(\xi, d) \in \rho} d \wedge \lVert \pi = \xi \rVert = \lVert \pi \in \rho \rVert . $$
The second step is the induction hypothesis for $\pi, \upsilon, \xi$. So $c \le \lVert \sigma \subseteq \rho \rVert$. If we exchange $\sigma$ and $\rho$, then $c$ stays the same by part 2, and we get $c \le \lVert \rho \subseteq \sigma \rVert$.

*Part 4.* By the law for joins and by parts 2 and 3,
$$ \lVert \sigma = \tau \rVert \wedge \lVert \sigma \in \rho \rVert = \bigvee_{(\pi, a) \in \rho} a \wedge \lVert \tau = \sigma \rVert \wedge \lVert \sigma = \pi \rVert \le \bigvee_{(\pi, a) \in \rho} a \wedge \lVert \tau = \pi \rVert = \lVert \tau \in \rho \rVert . $$

*Part 5.* The left side is the join of the elements $\lVert \sigma = \tau \rVert \wedge a \wedge \lVert \rho = \pi \rVert$ with $(\pi, a) \in \sigma$. Here $\lVert \sigma = \tau \rVert \wedge a \le \lVert \pi \in \tau \rVert$ by the definition of $\lVert \sigma \subseteq \tau \rVert$. By part 4, $\lVert \rho = \pi \rVert \wedge \lVert \pi \in \tau \rVert \le \lVert \rho \in \tau \rVert$.

*Part 6.* We use induction on the formula. Let $e = \lVert \sigma = \tau \rVert$. The formula $\bot$ has the value $0$ on both sides. For $x \in \rho$, $\rho \in x$, $x = \rho$ and $\rho = x$ the claim is one of the parts 2 to 5. In $x \in x$ and $x = x$ we replace one place after the other.

For $\varphi \to \psi$ let $c = e \wedge \lVert \varphi(\sigma) \to \psi(\sigma) \rVert$. The hypothesis for $\varphi$, with $\sigma$ and $\tau$ exchanged, gives $c \wedge \lVert \varphi(\tau) \rVert \le \lVert \varphi(\sigma) \rVert$. So $c \wedge \lVert \varphi(\tau) \rVert \le \lVert \psi(\sigma) \rVert$, and this and $c \le e$ give $c \wedge \lVert \varphi(\tau) \rVert \le \lVert \psi(\tau) \rVert$. By @eq:fpax-implies, $c \le \lVert \varphi(\tau) \to \psi(\tau) \rVert$.

For $\forall y\, \varphi(y, x)$ the hypothesis holds for each name $\pi$ in the place of $y$. So $e \wedge \bigwedge_\pi \lVert \varphi(\pi, \sigma) \rVert$ is below each $\lVert \varphi(\pi, \tau) \rVert$, and so below their meet.
:::

The next rule saves work. A quantifier that is bounded by a name needs only the entries of the name.

::: lemma lem:fpax-bounded (Bounded quantifiers)
For each formula $\varphi(x)$ and each $\mathbb{B}$-name $\sigma$,
$$ \lVert \exists x \in \sigma\ \varphi(x) \rVert = \bigvee_{(\pi, a) \in \sigma} a \wedge \lVert \varphi(\pi) \rVert, \qquad \lVert \forall x \in \sigma\ \varphi(x) \rVert = \bigwedge_{(\pi, a) \in \sigma} \bigl( a \Rightarrow \lVert \varphi(\pi) \rVert \bigr) . $$
:::

::: proof
The first value is $\bigvee_\rho \lVert \rho \in \sigma \rVert \wedge \lVert \varphi(\rho) \rVert$, over all names $\rho$. The names $\rho = \pi$ from the entries give "$\ge$", since $a \le \lVert \pi \in \sigma \rVert$. For "$\le$" let $\rho$ be any name. Then
$$ \lVert \rho \in \sigma \rVert \wedge \lVert \varphi(\rho) \rVert = \bigvee_{(\pi, a) \in \sigma} a \wedge \lVert \rho = \pi \rVert \wedge \lVert \varphi(\rho) \rVert \le \bigvee_{(\pi, a) \in \sigma} a \wedge \lVert \varphi(\pi) \rVert $$
by part 6 of @prop:fpax-bvm-equality. The second formula follows from the first one for $\neg \varphi$; see @exr:fpax-bounded.
:::

So $\lVert \sigma \subseteq \tau \rVert$ is the value of the formula $\forall x \in \sigma\ (x \in \tau)$, and our notation is consistent.

## The names of Chapter 5

A $\mathbb{P}$-name of @def:fnam-name is a set of pairs $(\pi, p)$ with a condition $p$. A $\mathbb{B}$-name has an element of $\mathbb{B}$ in the place of $p$. Now let $\mathbb{B} = \operatorname{RO}(\mathbb{P})$, with the map $e: \mathbb{P} \to \mathbb{B}$ of @thm:fpos-completion. For a $\mathbb{P}$-name $\sigma$ let
$$ \sigma^e = \{(\pi^e, e(p)) : (\pi, p) \in \sigma\} . $$
In the other direction, a $\mathbb{B}$-name $\sigma$ gives the $\mathbb{P}$-name $\sigma_- = \{(\pi_-, p) : (\pi, a) \in \sigma,\ e(p) \le a\}$. One element $a$ becomes the set of all conditions that promise at least $a$.

::: proposition prop:fpax-forcing-values (Forcing and values)
Let $\mathbb{P}$ be a forcing poset, $\mathbb{B} = \operatorname{RO}(\mathbb{P})$, and let $\varphi(\sigma)$ be a formula with a $\mathbb{P}$-name $\sigma$ in it. Then

1. $p \Vdash^* \varphi(\sigma)$ if and only if $e(p) \le \lVert \varphi(\sigma^e) \rVert$;
2. $\lVert \varphi(\sigma^e) \rVert$ is the join of all $e(p)$ with $p \Vdash^* \varphi(\sigma)$.
:::

The same holds for several names in $\varphi$. The idea is short. The clauses of @def:fnam-star say "dense below $p$" where the values have a join, and "for each $q \le p$" where they have the sign $\Rightarrow$. Part 2 follows from part 1, because each element of $\mathbb{B}$ is the join of the $e(p)$ below it. The full proof is @exr:fpax-supremum. For statements in $M[G]$ we know the result already as part 1 of @prop:fnam-boolean-rules.

::: figure fig:fpax-dictionary {fig=f9-fpax-dictionary width=0.9}
The words of Chapter 5 and the words of this section. The last row has no partner: in the Boolean-valued model nobody chooses a filter.
:::

@fig:fpax-dictionary collects the translation. The last row is the main difference. The model $\mathbf{V}^{\mathbb{B}}$ is a class in $\mathbf{V}$. It needs no countable model $M$, and it does not decide between $a$ and $\neg a$.

## A program

Over a finite algebra all values of finite names can be computed. We store an element of the algebra as a set of atoms, in the bits of a number.

::: algorithm alg:fpax-values (Boolean values over a finite algebra)
Input: finite $\mathbb{B}$-names $\sigma$ and $\tau$ over a finite Boolean algebra. Output: the values of $\sigma = \tau$ and $\sigma \in \tau$.

1. For $\sigma \in \tau$: start with $v = 0$. For each entry $(\rho, b) \in \tau$ replace $v$ by $v \vee (b \wedge \lVert \sigma = \rho \rVert)$.
2. For $\sigma \subseteq \tau$: start with $v = 1$. For each entry $(\pi, a) \in \sigma$ replace $v$ by $v \wedge (a \Rightarrow \lVert \pi \in \tau \rVert)$.
3. For $\sigma = \tau$: take the meet of the values of $\sigma \subseteq \tau$ and $\tau \subseteq \sigma$.
:::

In Go, `All` and `Some` are the two sides of @lem:fpax-bounded. The program is in `examples/F9/boolean`.

```go file=examples/F9/boolean/boolean.go region=values
// Eq gives the value of the statement s = t.
func (B Algebra) Eq(s, t Name) uint64 { return B.Sub(s, t) & B.Sub(t, s) }

// Sub gives the value of the statement that each element of s is an element of t.
func (B Algebra) Sub(s, t Name) uint64 {
    return B.All(s, func(x Name) uint64 { return B.In(x, t) })
}

// In gives the value of the statement s in t.
func (B Algebra) In(s, t Name) uint64 {
    return B.Some(t, func(x Name) uint64 { return B.Eq(s, x) })
}

// All gives the value of "for each x in t, body(x)".
func (B Algebra) All(t Name, body func(x Name) uint64) uint64 {
    value := B.One()
    for _, e := range t {
        value &= B.Implies(e.Val, body(e.Name))
    }
    return value
}

// Some gives the value of "there is an x in t with body(x)".
func (B Algebra) Some(t Name, body func(x Name) uint64) uint64 {
    value := uint64(0)
    for _, e := range t {
        value |= e.Val & body(e.Name)
    }
    return value
}
```

The tests check the laws of @prop:fpax-bvm-equality for lists of names. A second test takes the poset with five conditions of Section 5.9, whose completion has three atoms. For each atom, a statement has the atom in its value if and only if the program of Section 5.9 finds it true for the generic filter of this atom.

::: check chk:fpax-boolean
1. Compute $\lVert \emptyset \in \sigma \rVert$ and $\lVert \tau = \check{1} \rVert$ for the names of @ex:fpax-membership.
2. Find a $\mathbb{B}$-name $\rho \ne \emptyset$ with $\lVert \rho = \emptyset \rVert = 1$.
3. Let $\mathbb{B} = \{0, 1\}$. Describe the sets for which the names stand.
4. In part 3 of the proposition, why is the induction on the largest level and not on the level of $\sigma$?
:::
