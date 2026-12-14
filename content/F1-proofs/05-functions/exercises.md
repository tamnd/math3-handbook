---
title: Exercises
---

::: exercise exr:fun-which-functions {level=1}
Decide whether each rule is a function from the first set to the second. If it is not, say which condition of @def:function fails.

1. $x \mapsto x^2 - 1$ from $\mathbb{Z}$ to $\mathbb{N}$.
2. $x \mapsto \lvert x \rvert$ from $\mathbb{Z}$ to $\mathbb{N}$.
3. $x \mapsto \tfrac{1}{x^2 - 4}$ from $\mathbb{R}$ to $\mathbb{R}$.
4. A person maps to his or her sibling, from the set of all people to itself.
5. A set $S$ maps to its smallest element, from the set of nonempty subsets of $\{1, 2, 3\}$ to $\{1, 2, 3\}$.
6. The set $\{(1, a), (2, b), (3, a)\}$ as a graph from $\{1, 2, 3, 4\}$ to $\{a, b\}$.
:::

::: exercise exr:fun-image-preimage-compute {level=1}
1. Let $f \colon \{1, 2, 3, 4, 5\} \to \{p, q, r, s\}$ with $f(1) = q$, $f(2) = s$, $f(3) = q$, $f(4) = p$ and $f(5) = s$. Find $f(\{1, 3\})$, $f(\{1, 2, 3\})$, the range of $f$, $f^{-1}(\{q\})$, $f^{-1}(\{r\})$ and $f^{-1}(\{p, s\})$.
2. Let $g \colon \mathbb{R} \to \mathbb{R}$, $g(x) = x^2 - 2x$. Find $g([0, 3])$, $g^{-1}(\{3\})$, $g^{-1}([-1, 0])$ and $g^{-1}((-\infty, -2))$.
3. Let $h \colon \mathbb{Z} \to \mathbb{Z}$, $h(n) = n^2$. Find $h(\{-2, -1, 0, 1, 2\})$ and $h^{-1}(\{0, 1, 2, 3, 4\})$.
:::

::: exercise exr:fun-compose-compute {level=1}
1. Let $f(x) = x^2 + 1$ and $g(x) = 3x - 2$ on $\mathbb{R}$. Find formulas for $g \circ f$, $f \circ g$, $f \circ f$ and $g \circ g$, and the value of each at $x = 2$.
2. Let $u \colon \{1, 2, 3\} \to \{1, 2, 3\}$ with $u(1) = 2$, $u(2) = 3$, $u(3) = 1$. Find $u \circ u$ and $u \circ u \circ u$.
3. Write $F(x) = \tfrac{1}{(x - 1)^2 + 4}$ as a composite of three simpler functions on $\mathbb{R}$.
:::

::: exercise exr:fun-decide-injective {level=1}
Decide whether each function is injective, and whether it is surjective. Give a proof or a counterexample in each case.

1. $f \colon \mathbb{R} \to \mathbb{R}$, $f(x) = 5 - 4x$.
2. $g \colon \mathbb{Z} \to \mathbb{Z}$, $g(n) = n + 7$.
3. $h \colon \mathbb{N} \to \mathbb{N}$, $h(n) = 3n$.
4. $k \colon \mathbb{R} \to \mathbb{R}$, $k(x) = x^2 + 4x$.
5. $m \colon \mathbb{R} \to [0, 1)$, $m(x) = x - \lfloor x \rfloor$, where $\lfloor x \rfloor$ is the largest integer at most $x$.
6. $s \colon \mathbb{Z} \times \mathbb{Z} \to \mathbb{Z}$, $s(a, b) = a + b$.
:::

::: exercise exr:fun-count-maps {level=1}
Let $A = \{1, 2, 3\}$ and $B = \{a, b\}$.

1. List all the functions from $A$ to $B$ as lists of values $(f(1), f(2), f(3))$. How many are there?
2. Which of them are surjective? Are any of them injective?
3. How many functions are there from $B$ to $A$? How many of them are injective?
4. How many bijections are there from $\{1, 2, 3, 4\}$ to itself?
:::

::: exercise exr:fun-image-intersection {level=2}
Let $f \colon A \to B$, and let $S$ and $S'$ be subsets of $A$.

1. Prove that $f(S \cup S') = f(S) \cup f(S')$.
2. Prove that $f(S \cap S') \subseteq f(S) \cap f(S')$.
3. Prove that $f(S \cap S') = f(S) \cap f(S')$ for all subsets $S$ and $S'$ of $A$ if and only if $f$ is injective.
:::

::: exercise exr:fun-preimage-operations {level=2}
Let $f \colon A \to B$, and let $(T_i)_{i \in I}$ be a family of subsets of $B$. Prove that
$$ f^{-1}\Bigl(\bigcup_{i \in I} T_i\Bigr) = \bigcup_{i \in I} f^{-1}(T_i), \qquad f^{-1}\Bigl(\bigcap_{i \in I} T_i\Bigr) = \bigcap_{i \in I} f^{-1}(T_i) $$
and that $f^{-1}(T \setminus U) = f^{-1}(T) \setminus f^{-1}(U)$ for subsets $T$ and $U$ of $B$. Then show by an example that $f(S \setminus S') = f(S) \setminus f(S')$ can fail.
:::

::: exercise exr:fun-prove-bijective {level=2}
Let $A = \mathbb{R} \setminus \{1\}$ and $f \colon A \to A$, $f(x) = \tfrac{x + 1}{x - 1}$.

1. Check that $f(x) \neq 1$ for each $x \in A$, so that $f$ is a function from $A$ to $A$.
2. Compute $f(f(x))$.
3. Conclude that $f$ is a bijection, and find $f^{-1}$.
:::

::: exercise exr:fun-image-preimage-equal {level=2}
Let $f \colon A \to B$.

1. Prove that $f(f^{-1}(T)) = T$ for each $T \subseteq B$ if and only if $f$ is surjective.
2. Prove that $f^{-1}(f(S)) = S$ for each $S \subseteq A$ if and only if $f$ is injective.
:::

::: exercise exr:fun-lean-surjective-comp {level=2 lean=true}
In Lean with Mathlib, `Function.Surjective f` means `∀ b, ∃ a, f a = b`. Complete the proof of @prop:comp-surjective:

```lean
example {α β γ : Type} (f : α → β) (g : β → γ)
    (hf : Function.Surjective f) (hg : Function.Surjective g) :
    Function.Surjective (g ∘ f) := by
  intro c
  obtain ⟨b, hb⟩ := hg c
  sorry
```

The tactic `obtain ⟨b, hb⟩ := hg c` takes the element $b$ with $g(b) = c$ that `hg` gives for `c`, and names the equation `hb`. Replace `sorry` by two more lines: one more `obtain`, and then `exact` with a pair of an element and a proof. Compare your proof with the proof in the text.
:::

::: exercise exr:fun-right-inverse-choice {level=3}
Let $f \colon A \to B$ be surjective.

1. Use the axiom of choice for the family $(f^{-1}(\{b\}))_{b \in B}$ to build a right inverse $h$ of $f$.
2. Prove that each right inverse of $f$ is injective.
3. Find all the right inverses of $f \colon \{1, 2, 3, 4\} \to \{a, b\}$ with $f(1) = f(2) = a$ and $f(3) = f(4) = b$.
4. Explain why $f \colon \mathbb{R} \to [0, \infty)$, $f(x) = x^2$, has a right inverse that you can write down without the axiom of choice.
:::

::: exercise exr:fun-comp-injective-converse {level=3}
Let $f \colon A \to B$ and $g \colon B \to C$.

1. Prove that if $g \circ f$ is injective, then $f$ is injective.
2. Prove that if $g \circ f$ is surjective, then $g$ is surjective.
3. Find $f$ and $g$ with $g \circ f$ bijective, but $f$ not surjective and $g$ not injective.
4. Prove that if $g \circ f$ is injective and $f$ is surjective, then $g$ is injective.
:::

::: exercise exr:fun-cancel {level=3}
Let $f \colon A \to B$.

1. Prove that $f$ is injective if and only if, for every set $X$ and all functions $u, v \colon X \to A$, the equation $f \circ u = f \circ v$ implies $u = v$.
2. Prove that $f$ is surjective if and only if, for every set $Y$ and all functions $u, v \colon B \to Y$, the equation $u \circ f = v \circ f$ implies $u = v$.
:::

::: exercise exr:fun-finite-inj-surj {level=3}
Let $A$ be a finite set and $f \colon A \to A$.

1. Prove that $f$ is injective if and only if $f$ is surjective. Use the sizes of $A$ and $f(A)$.
2. Show that both directions fail for $A = \mathbb{N}$: find an injective function from $\mathbb{N}$ to $\mathbb{N}$ that is not surjective, and a surjective one that is not injective.
3. Let $f \colon A \to A$ be injective, with $A$ finite. Prove that some composite $f \circ f \circ \cdots \circ f$ of $k \geq 1$ copies of $f$ is $\operatorname{id}_A$. (Look at the list $\operatorname{id}_A, f, f \circ f, \dots$ of bijections of $A$, of which there are only finitely many.)
:::

::: exercise exr:fun-lean-left-inverse {level=3 lean=true}
In Lean with Mathlib, `Function.LeftInverse g f` means `∀ x, g (f x) = x`. Prove part 1 of @prop:left-inverse-injective:

```lean
example {α β : Type} (f : α → β) (g : β → α)
    (h : Function.LeftInverse g f) : Function.Injective f := by
  sorry
```

Start with `intro a b hab`, as in @sec:functions-in-lean. Then rewrite the goal `a = b` with the two equations `h a` and `h b`, read from right to left. Find the lemma of Mathlib that gives the result in one line.
:::

::: exercise exr:fun-imo-1987 {level=4 source=djukic2006}
Prove that there is no function $f \colon \mathbb{N} \to \mathbb{N}$ with $f(f(n)) = n + 1987$ for each $n \in \mathbb{N}$. This was Problem 4 of the International Mathematical Olympiad of 1987 [@djukic2006].

1. Prove that $f(n + 1987) = f(n) + 1987$ for each $n$. (Compute $f(f(f(n)))$ in two ways.)
2. Conclude that the remainder of $f(n)$ on division by 1987 depends only on the remainder of $n$, so that $f$ gives a function $r$ from $\{0, 1, \dots, 1986\}$ to itself.
3. Prove that $r \circ r$ is the identity, and that $r$ has a fixed point, a $k$ with $r(k) = k$.
4. Derive a contradiction from the fixed point.
5. For which numbers $m \geq 1$ is there a function $f \colon \mathbb{N} \to \mathbb{N}$ with $f(f(n)) = n + m$ for each $n$?
:::

## Talk about it

- Explain to a friend why "the function $x^2$" is not yet a function in the sense of this chapter. Which two sets must you name, and how do the answers to "is it injective?" and "is it surjective?" change with them?
- The phone numbers of a city and its people: is "person to phone number" a function? Is "phone number to person" a function? Discuss what goes wrong in each direction, and what a bijection between the two sets would mean.
- Why does composition read from right to left? Discuss with a partner whether a notation such as $f ; g$ for "first $f$, then $g$" would be better, and find places in daily life where the order of two steps matters.
