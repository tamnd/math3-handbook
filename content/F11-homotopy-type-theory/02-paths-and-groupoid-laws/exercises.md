---
title: Exercises
---

::: exercise exr:pths-left-unit {level=1}
Let $p : x = y$. Prove $\mathrm{refl}_x \bullet p = p$ by based path induction on $p$, and write out the base case. Then give paths $\mathrm{refl}_x \bullet (p \bullet \mathrm{refl}_y) = p$ and $(\mathrm{refl}_x \bullet p) \bullet \mathrm{refl}_y = \mathrm{refl}_x \bullet p$. Say which steps hold by definition.
:::

::: exercise exr:pths-inverse-concat {level=1}
Let $p : x = y$ and $q : y = z$. Give a path $(p \bullet q)^{-1} = q^{-1} \bullet p^{-1}$ by based path induction on $q$. Which correction path does the base case need?
:::

::: exercise exr:pths-ap-const {level=1}
Let $b : B$, and let $c_b : A \to B$ be the constant map with $c_b(x) := b$. Give a path $\mathrm{ap}_{c_b}(p) = \mathrm{refl}_b$ for each path $p$ in $A$. Is $\mathrm{ap}_{c_b}(p) \equiv \mathrm{refl}_b$ for a variable $p$?
:::

::: exercise exr:pths-transport-const {level=1}
Let $P : A \to \mathcal{U}$ be the constant family with $P(x) := B$, and let $p : x = y$.

1. Give a path $c_p(b) : \mathrm{transport}^P(p, b) = b$ for each $b : B$.
2. For $f : A \to B$, give a path $\mathrm{apd}_f(p) = c_p(f(x)) \bullet \mathrm{ap}_f(p)$.
:::

::: exercise exr:pths-product {level=1}
Let $a, a' : A$ and $b, b' : B$. Prove $\bigl((a, b) = (a', b')\bigr) \simeq (a = a') \times (b = b')$. Give the two maps, the two families of paths, and the data of @def:idty-equivalence.
:::

::: exercise exr:pths-transport-fixed-end {level=2}
Let $f : A \to B$, $b : B$, $p : x = y$ in $A$ and $u : f(x) = b$. Give a path $\mathrm{transport}^{z \mapsto f(z) = b}(p, u) = \mathrm{ap}_f(p)^{-1} \bullet u$ in two ways: by induction on $p$, and from part 1 of @thm:pths-transport-paths with @exr:pths-ap-const.
:::

::: exercise exr:pths-transport-function-value {level=2}
Let $P, Q : A \to \mathcal{U}$, $p : x = y$, $f : P(x) \to Q(x)$ and $u : P(x)$. Write $F := \mathrm{transport}^{z \mapsto P(z) \to Q(z)}(p, f)$. Give a path $F(p_*(u)) = p_*(f(u))$ in two ways: by induction on $p$, and from @prop:pths-transport-functions with part 2 of @prop:pths-transport-laws.
:::

::: exercise exr:pths-over-concat {level=2}
Let $P : A \to \mathcal{U}$, $p : x = y$, $q : y = z$, $u : P(x)$, $v : P(y)$ and $w : P(z)$. From $\alpha : u =^P_p v$ and $\beta : v =^P_q w$ build an element of $u =^P_{p \bullet q} w$. Compute your element for $p \equiv q \equiv \mathrm{refl}_x$.
:::

::: exercise exr:pths-loop-product {level=2}
Let $(A, a)$ and $(B, b)$ be pointed types. Prove that the type of loops at $(a, b)$ in $A \times B$ is equivalent to $(a = a) \times (b = b)$. Show that your map sends $\mathrm{refl}_{(a, b)}$ to $(\mathrm{refl}_a, \mathrm{refl}_b)$ by definition, and that it sends a concatenation of loops to the pair of the concatenations, up to a path.
:::

::: exercise exr:pths-list-codes {level=2}
Let $A : \mathcal{U}$. The type $\mathrm{List}(A)$ has the constructors $\mathrm{nil}$ and $\mathrm{cons} : A \to \mathrm{List}(A) \to \mathrm{List}(A)$, and recursion on lists. Define $\mathrm{code} : \mathrm{List}(A) \to \mathrm{List}(A) \to \mathcal{U}$ by
$$\mathrm{code}(\mathrm{nil}, \mathrm{nil}) := \mathbf{1}, \qquad \mathrm{code}(\mathrm{cons}(a, l), \mathrm{cons}(a', l')) := (a = a') \times \mathrm{code}(l, l'),$$
and $\mathbf{0}$ in the two mixed cases. Follow the six steps of @sec:pths-codes to prove $(l = l') \simeq \mathrm{code}(l, l')$. Conclude that $\mathrm{nil} \ne \mathrm{cons}(a, l)$.
:::

::: exercise exr:pths-omega2-map {level=2}
Let $(f, f_0) : (A, a) \to (B, b)$ be a pointed map.

1. For $f_0 \equiv \mathrm{refl}_{f(a)}$, give a path $\Omega(f)(q) = \mathrm{ap}_f(q)$ for each loop $q$.
2. For every $f_0$, give a path $\Omega(f)(q \bullet q') = \Omega(f)(q) \bullet \Omega(f)(q')$.
3. Write out the function of the pointed map $\Omega^2(f) := \Omega(\Omega(f))$. Show that it keeps concatenation: $\Omega^2(f)(\alpha \bullet \alpha') = \Omega^2(f)(\alpha) \bullet \Omega^2(f)(\alpha')$.
:::

::: exercise exr:pths-interchange {level=2}
Let $p, q, q' : a = b$ and $r, s, s' : b = c$, with 2-paths $\alpha : p = q$, $\alpha' : q = q'$, $\beta : r = s$ and $\beta' : s = s'$. Give a path
$$(\alpha \bullet \alpha') \star (\beta \bullet \beta') = (\alpha \star \beta) \bullet (\alpha' \star \beta').$$
This is the interchange law of @prop:pths-eckmann-hilton-sets for 2-paths, with $\star$ in the place of $\ast$. Use path induction on all four 2-paths, and find the general form of the statement that the last step needs.
:::

::: exercise exr:pths-centralizers {level=2}
Let a finite group $G$ act on itself by conjugation, $g \cdot x := g x g^{-1}$. Show that the loop group at $x$ is the centralizer of $x$ (@def:act-centralizer), and list the loop groups for $S_3$. Prove that the sum of $1 / |C_G(x)|$, with one $x$ from each conjugacy class, is $1$. Check the sum for $S_4$, whose classes have the sizes $1$, $6$, $3$, $8$ and $6$.
:::

::: exercise exr:pths-interchange-count {level=2 compute=true}
On the set $\{0, 1, \ldots, n - 1\}$, count the pairs $(\ast, \circ)$ of operations with the interchange law of @prop:pths-eckmann-hilton-sets, where $\ast$ has a two-sided unit and $\circ$ has a two-sided unit. Do not assume that the units are equal. Find the count for $n = 2$ by hand, and run the program in examples/F11/groupoids for $n \le 3$. Explain each count with @prop:pths-eckmann-hilton-sets.
:::

::: exercise exr:pths-pentagon-one {level=3}
After the induction on $s$, the proof of @prop:pths-pentagon has the goal $e = \mathrm{refl} \bullet \mathrm{ap}_{\mathrm{id}}(e)$, with $e := \mathrm{assoc}_{p,q,r}$. Prove this goal with $\mathrm{lu}$ and part 4 of @prop:pths-ap-laws, with no induction on $r$. Then explain why the first induction needs the statement for all $z$ and $s : y = z$, not for one fixed $s$.
:::

::: exercise exr:pths-lean-eckmann-hilton {level=2 lean=true}
In Lean, let two operations $m_1$ and $m_2$ on a type have the units $e_1$ and $e_2$, in the sense of `EckmannHilton.IsUnital`, and satisfy the interchange law. Prove that $m_2$ is commutative. Say which hypotheses the units need. Why is $e_1 = e_2$ not among them, and which theorem of Mathlib proves it?

```lean
example {X : Type} (m₁ m₂ : X → X → X) (e₁ e₂ : X)
    (h₁ : EckmannHilton.IsUnital m₁ e₁) (h₂ : EckmannHilton.IsUnital m₂ e₂)
    (distrib : ∀ a b c d, m₁ (m₂ a b) (m₂ c d) = m₂ (m₁ a c) (m₁ b d)) :
    ∀ a b, m₂ a b = m₂ b a := by
  sorry
```
:::

## Talk about it

- Tell a friend why $p \bullet \mathrm{refl} \equiv p$ holds by definition here but $\mathrm{refl} \bullet p \equiv p$ does not. Which choice in the definition decides this, and what would change with the other choice?
- A homotopy $f \sim g$ and a path $f = g$ both say that two functions agree. Discuss what each one gives you, and why this chapter keeps them apart.
- The Eckmann-Hilton argument needs two dimensions. Explain with two coins on a table why two loops in a line cannot pass each other, but two discs in a square can.
- *Teach it.* Explain the encode-decode method at a blackboard with the example $2 \ne 3$. Write the six steps, and show where each one computes.
- Project: Extend the program in examples/F11/groupoids to the action of $S_4$ on the six subsets of $\{1, 2, 3, 4\}$ with two elements. Draw the action groupoid as in @fig:pths-action, with the order of each loop group, and check the sum of @prop:pths-action-groupoid part 4.
