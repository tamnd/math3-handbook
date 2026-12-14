---
title: Solutions
---

## Check yourself

::: answer chk:fun-rules
1. Yes: the values $1, 0, 1$ lie in $\{0, 1\}$. No: the value at 2 is $3$, which is not in the codomain $\{0, 1, 2\}$.
2. Only $\{(1, a), (2, a)\}$. The second set has two pairs that start with 1 and none that starts with 2. The third has no pair that starts with 2.
3. $(-\infty, 3]$. Each value $3 - x^2$ is at most 3. Conversely, for $y \leq 3$ the number $x = \sqrt{3 - y}$ gives $h(x) = y$.
:::

::: answer chk:fun-images
1. $f(\{1, 2\}) = \{a, b\}$, $f^{-1}(\{a\}) = \{1, 3, 4\}$, $f^{-1}(\{c\}) = \varnothing$ and $f^{-1}(\{b, c\}) = \{2\}$.
2. $g([0, 1]) = [1, 3]$. And $0 \leq 2x + 1 \leq 1$ holds exactly when $-\tfrac12 \leq x \leq 0$, so $g^{-1}([0, 1]) = [-\tfrac12, 0]$.
3. By definition $f^{-1}(B) \subseteq A$. Conversely, for $a \in A$ the value $f(a)$ lies in $B$, so $a \in f^{-1}(B)$.
:::

::: answer chk:fun-composition
1. $(g \circ f)(2) = g(r) = x$ and $(g \circ f)(3) = g(r) = x$. The element 1 maps to $y$, since $g(f(1)) = g(p) = y$.
2. $(g \circ f)(x) = 2x + 6$, $(f \circ g)(x) = 2x + 3$ and $(f \circ f)(x) = x + 6$.
3. For example $f(x) = x + 1$ and $g(x) = x + 2$: both composites are $x + 3$. Another answer is $f(x) = 2x$ and $g(x) = 3x$.
:::

::: answer chk:fun-inj-surj
1. Both. If $x^3 = x'^3$, then $x$ and $x'$ are both the real cube root of the same number, so $x = x'$. For $y \in \mathbb{R}$, the cube root $x = \sqrt[3]{y}$ gives $x^3 = y$.
2. Injective, since $n + 1 = n' + 1$ gives $n = n'$. Not surjective, since $n + 1 \geq 1$, so $0$ is not a value.
3. No injective one, since two of the three elements must share a value. A surjective one is $1 \mapsto a$, $2 \mapsto b$, $3 \mapsto b$.
:::

::: answer chk:fun-inverses
1. Solving $y = 5 - 2x$ gives $f^{-1}(y) = \tfrac{5 - y}{2}$. Check: $f^{-1}(f(x)) = \tfrac{5 - (5 - 2x)}{2} = x$ and $f(f^{-1}(y)) = 5 - (5 - y) = y$.
2. A left inverse $g$ must have $g(c) = 1$ and $g(a) = 2$, and $g(b)$ can be 1 or 2. This gives two left inverses. A right inverse would make $f$ surjective by @prop:left-inverse-injective, but $b$ is not a value of $f$.
3. $(f^{-1} \circ f)(7) = 7$. Also $f^{-1}(f^{-1}(f(f(7)))) = f^{-1}(f(7)) = 7$.
:::

::: answer chk:fun-sequences
1. $0, 0, 2, 6, 12$. Not injective, since $c_0 = c_1 = 0$.
2. $3^2 = 9$ functions, of which $3 \cdot 2 = 6$ are injective. None is surjective, since two values cannot cover three elements.
3. $\{2, 3\}$.
:::

::: answer chk:fun-lean
1. The type is `ℕ → ℕ`, and the command prints `5`.
2. `Function.Injective (fun n : ℕ => n + 1)`.
3. The goal `f a = f b`.
:::

## Exercises

::: solution exr:fun-which-functions
1. No. At $x = 0$ the value is $-1 \notin \mathbb{N}$.
2. Yes. Each integer has one absolute value, and it lies in $\mathbb{N}$.
3. No. The rule gives no value at $x = 2$ and at $x = -2$.
4. No. A person with no sibling gets no value, and a person with two siblings gets two.
5. Yes. Each nonempty subset of $\{1, 2, 3\}$ has exactly one smallest element.
6. No. The element 4 is the first entry of no pair. The set is the graph of a function from $\{1, 2, 3\}$ to $\{a, b\}$.
:::

::: solution exr:fun-image-preimage-compute
1. $f(\{1, 3\}) = \{q\}$, $f(\{1, 2, 3\}) = \{q, s\}$, and the range is $\{p, q, s\}$. $f^{-1}(\{q\}) = \{1, 3\}$, $f^{-1}(\{r\}) = \varnothing$ and $f^{-1}(\{p, s\}) = \{2, 4, 5\}$.
2. Write $g(x) = (x - 1)^2 - 1$. On $[0, 3]$ the least value is $g(1) = -1$ and the largest is $g(3) = 3$, so $g([0, 3]) = [-1, 3]$. The equation $x^2 - 2x - 3 = (x - 3)(x + 1) = 0$ gives $g^{-1}(\{3\}) = \{-1, 3\}$. The condition $-1 \leq (x - 1)^2 - 1 \leq 0$ means $(x - 1)^2 \leq 1$, so $g^{-1}([-1, 0]) = [0, 2]$. Finally $g(x) \geq -1$ for all $x$, so $g^{-1}((-\infty, -2)) = \varnothing$.
3. $h(\{-2, -1, 0, 1, 2\}) = \{0, 1, 4\}$. The squares in $\{0, 1, 2, 3, 4\}$ are $0$, $1$ and $4$, so $h^{-1}(\{0, 1, 2, 3, 4\}) = \{-2, -1, 0, 1, 2\}$.
:::

::: solution exr:fun-compose-compute
1. $(g \circ f)(x) = 3x^2 + 1$, $(f \circ g)(x) = (3x - 2)^2 + 1 = 9x^2 - 12x + 5$, $(f \circ f)(x) = (x^2 + 1)^2 + 1 = x^4 + 2x^2 + 2$ and $(g \circ g)(x) = 9x - 8$. At $x = 2$ the values are $13$, $17$, $26$ and $10$.
2. $u \circ u$ sends $1 \mapsto 3$, $2 \mapsto 1$, $3 \mapsto 2$. Then $u \circ u \circ u$ sends each element back to itself, so it is $\operatorname{id}_{\{1, 2, 3\}}$.
3. Let $a(x) = x - 1$ on $\mathbb{R}$, $b(y) = y^2 + 4$ from $\mathbb{R}$ to $(0, \infty)$ and $c(z) = \tfrac1z$ from $(0, \infty)$ to $\mathbb{R}$. Then $F = c \circ b \circ a$.
:::

::: solution exr:fun-decide-injective
1. Bijective. If $5 - 4x = 5 - 4x'$, then $x = x'$. For $y \in \mathbb{R}$, the number $x = \tfrac{5 - y}{4}$ gives $f(x) = y$.
2. Bijective. If $n + 7 = n' + 7$, then $n = n'$, and $g(m - 7) = m$ for each $m \in \mathbb{Z}$.
3. Injective, since $3n = 3n'$ gives $n = n'$. Not surjective: $3n = 1$ has no solution in $\mathbb{N}$.
4. Neither. $k(0) = k(-4) = 0$. Since $k(x) = (x + 2)^2 - 4 \geq -4$, the number $-5$ is not a value.
5. Surjective, since $m(y) = y$ for $y \in [0, 1)$. Not injective, since $m(0) = m(1) = 0$.
6. Surjective, since $s(n, 0) = n$. Not injective, since $s(0, 1) = s(1, 0) = 1$.
:::

::: solution exr:fun-count-maps
1. The eight lists $aaa$, $aab$, $aba$, $abb$, $baa$, $bab$, $bba$ and $bbb$, as @prop:fun-count-functions predicts: $2^3 = 8$.
2. All except $aaa$ and $bbb$, so six are surjective. None is injective, since three elements cannot have three different values in a set of two.
3. $3^2 = 9$ functions, and $3 \cdot 2 = 6$ of them are injective.
4. $4 \cdot 3 \cdot 2 \cdot 1 = 24$. Each injection of a set of four elements into itself is a bijection.
:::

::: solution exr:fun-image-intersection
1. For $b \in B$: $b \in f(S \cup S')$ means $b = f(s)$ for some $s$ in $S$ or in $S'$. This means that $b = f(s)$ for some $s \in S$, or $b = f(s)$ for some $s \in S'$, that is $b \in f(S) \cup f(S')$.
2. Let $b \in f(S \cap S')$, so $b = f(s)$ with $s \in S$ and $s \in S'$. Then $b \in f(S)$ and $b \in f(S')$.
3. Let $f$ be injective, and let $b \in f(S) \cap f(S')$. Then $b = f(s) = f(s')$ with $s \in S$ and $s' \in S'$. Injectivity gives $s = s'$, so $s \in S \cap S'$ and $b \in f(S \cap S')$. With part 2 the two sets are equal. Conversely, suppose that equality holds for all subsets, and let $f(a) = f(a')$. Take $S = \{a\}$ and $S' = \{a'\}$. Then $f(S) \cap f(S') = \{f(a)\}$ is not empty, so $f(S \cap S')$ is not empty, so $S \cap S' \neq \varnothing$. Hence $a = a'$.
:::

::: solution exr:fun-preimage-operations
For $a \in A$: $a \in f^{-1}(\bigcup_{i} T_i)$ means $f(a) \in T_i$ for some $i$, which means $a \in f^{-1}(T_i)$ for some $i$, that is $a \in \bigcup_{i} f^{-1}(T_i)$. The intersection is the same with "for all $i$" in place of "for some $i$". For the difference, $a \in f^{-1}(T \setminus U)$ means $f(a) \in T$ and $f(a) \notin U$, which means $a \in f^{-1}(T)$ and $a \notin f^{-1}(U)$. For the example, let $f(x) = x^2$ on $\mathbb{R}$, $S = \{-1, 1\}$ and $S' = \{1\}$. Then $f(S \setminus S') = f(\{-1\}) = \{1\}$, but $f(S) \setminus f(S') = \{1\} \setminus \{1\} = \varnothing$.
:::

::: solution exr:fun-prove-bijective
1. If $\tfrac{x + 1}{x - 1} = 1$, then $x + 1 = x - 1$, so $1 = -1$, which is false. So $f(x) \in A$ for each $x \in A$.
2. Multiply the top and the bottom by $x - 1$:
$$ f(f(x)) = \frac{\frac{x + 1}{x - 1} + 1}{\frac{x + 1}{x - 1} - 1} = \frac{(x + 1) + (x - 1)}{(x + 1) - (x - 1)} = \frac{2x}{2} = x . $$
3. Part 2 says $f \circ f = \operatorname{id}_A$. So $f$ is an inverse of itself, and $f$ is a bijection by @thm:bijective-iff-inverse, with $f^{-1} = f$.
:::

::: solution exr:fun-image-preimage-equal
1. Let $f$ be surjective and $T \subseteq B$. By @prop:fun-image-preimage, $f(f^{-1}(T)) \subseteq T$. Conversely, let $b \in T$. Then $b = f(a)$ for some $a \in A$, and $f(a) \in T$ gives $a \in f^{-1}(T)$, so $b \in f(f^{-1}(T))$. If the equality holds for all $T$, take $T = B$: then $B = f(f^{-1}(B)) = f(A)$, so $f$ is surjective.
2. Let $f$ be injective and $S \subseteq A$. By @prop:fun-image-preimage, $S \subseteq f^{-1}(f(S))$. Conversely, let $a \in f^{-1}(f(S))$. Then $f(a) \in f(S)$, so $f(a) = f(s)$ for some $s \in S$, and injectivity gives $a = s \in S$. If the equality holds for all $S$, let $f(a) = f(a')$ and take $S = \{a\}$. Then $a' \in f^{-1}(f(\{a\})) = \{a\}$, so $a' = a$.
:::

::: solution exr:fun-lean-surjective-comp
```lean
example {α β γ : Type} (f : α → β) (g : β → γ)
    (hf : Function.Surjective f) (hg : Function.Surjective g) :
    Function.Surjective (g ∘ f) := by
  intro c
  obtain ⟨b, hb⟩ := hg c
  obtain ⟨a, ha⟩ := hf b
  exact ⟨a, by rw [Function.comp_apply, ha, hb]⟩
```

The second `obtain` gives $a$ with $f(a) = b$. The last line offers $a$ and proves $(g \circ f)(a) = c$: it rewrites $(g \circ f)(a)$ as $g(f(a))$, then $f(a)$ as $b$, then $g(b)$ as $c$. These are the steps of the proof of @prop:comp-surjective. Mathlib's version is `hg.comp hf`, with the lemma `Function.Surjective.comp`.
:::

::: hint exr:fun-right-inverse-choice
1. Each set $f^{-1}(\{b\})$ is nonempty because $f$ is surjective. A choice function picks $h(b) \in f^{-1}(\{b\})$, which means $f(h(b)) = b$.
2. If $h$ is a right inverse of $f$, then $f$ is a left inverse of $h$. Use @prop:left-inverse-injective.
3. $h(a)$ is 1 or 2, and $h(b)$ is 3 or 4: four right inverses.
4. Take $h(y) = \sqrt{y}$. A formula makes all the choices at once.
:::

::: hint exr:fun-comp-injective-converse
1. If $f(a) = f(a')$, apply $g$ to both sides.
2. Each $c \in C$ is $g(f(a))$ for some $a$, so it is a value of $g$.
3. Let $A = C = \{1\}$, $B = \{1, 2\}$, $f(1) = 1$, and $g(1) = g(2) = 1$.
4. Let $g(b) = g(b')$, and write $b = f(a)$ and $b' = f(a')$, since $f$ is surjective. Then $(g \circ f)(a) = (g \circ f)(a')$.
:::

::: hint exr:fun-cancel
1. One direction uses @prop:fun-equal-functions: compare $u(x)$ and $v(x)$ for each $x$. For the other direction, take a set $X = \{0\}$ with one element, and let $u(0) = a$ and $v(0) = a'$ for two elements with $f(a) = f(a')$.
2. For the hard direction take $Y = \{0, 1\}$. Let $u(b) = 1$ for $b$ in the range $f(A)$ and $u(b) = 0$ otherwise, and let $v(b) = 1$ for all $b$. Then $u \circ f = v \circ f$.
:::

::: hint exr:fun-finite-inj-surj
1. If $f$ is injective, then $f(A)$ is a subset of $A$ with as many elements as $A$. If $f$ is not injective, then two elements share a value, and $f(A)$ has fewer elements than $A$.
2. Try $n \mapsto n + 1$ and $n \mapsto \lfloor n/2 \rfloor$.
3. By part 1 the function $f$ is a bijection, and so are its composites. There are only finitely many bijections of $A$, so two composites $f^{i}$ and $f^{j}$ with $i < j$ are equal. Compose both sides $i$ times with $f^{-1}$.
:::

::: hint exr:fun-lean-left-inverse
After `intro a b hab`, the line `rw [← h a, ← h b, hab]` turns the goal $a = b$ into $g(f(a)) = g(f(b))$ and then into $g(f(b)) = g(f(b))$, which Lean closes. The one-line proof is `h.injective`, with the lemma `Function.LeftInverse.injective`.
:::

::: hint exr:fun-imo-1987
1. $f(f(f(n)))$ is $f(n + 1987)$ and also $f(n) + 1987$.
2. By part 1, $f(n + 1987k) = f(n) + 1987k$ for each $k \in \mathbb{N}$.
3. $r(r(k))$ is the remainder of $f(f(k)) = k + 1987$, which is $k$. The elements $k$ with $r(k) \neq k$ come in pairs $\{k, r(k)\}$, so there is an even number of them. As 1987 is odd, at least one $k$ has $r(k) = k$.
4. Then $f(k) = k + 1987t$ for some $t \in \mathbb{N}$, since $f(k) \geq 0$ and $k < 1987$. Compute $f(f(k))$ with part 2 and compare with $k + 1987$: you get $2t = 1$.
5. Exactly the even $m$. For $m = 2j$ take $f(n) = n + j$. For odd $m$ the same proof works.
:::
