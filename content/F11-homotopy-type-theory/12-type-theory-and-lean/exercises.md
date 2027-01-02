---
title: Exercises
---

::: exercise exr:hlea-two-proofs {level=1}
Let $p$ and $q$ be two elements of the type in each line. In which cases does Lean accept `rfl` as a proof of $p = q$? In which cases is $p = q$ true at all?

1. `a = b`, for `a b : α`
2. `∃ n : ℕ, 0 < n`
3. `{n : ℕ // 0 < n}`
4. `Ident a b`, for `a b : α`
:::

::: exercise exr:hlea-true-in-lean {level=1}
Read these four statements in Lean, as in @sec:hlea-sets. Is each one false, true for a trivial reason, or true and useful?

1. For $a : A$ the type $\sum_{x : A} (a = x)$ is contractible.
2. The universe is not a set.
3. The sphere $S^2$ is $1$-connected.
4. Each map is a surjection followed by an embedding.
:::

::: exercise exr:hlea-count-simplices {level=1}
Let $\mathcal{C}$ have two objects $0$ and $1$, their identities and one more arrow $0 \to 1$. Let $\mathcal{E}$ have two objects and exactly one arrow from each object to each object. Count all $n$-simplices of $N(\mathcal{C})$ and of $N(\mathcal{E})$, and those that are not degenerate.
:::

::: exercise exr:hlea-nondegenerate {level=1}
Write a $2$-simplex of $N(\mathbb{Z}/2)$ as the pair $(f_{01}, f_{12})$. Three of the four are degenerate. Write each of these as $s_0(y)$ or $s_1(y)$ in all possible ways.
:::

::: exercise exr:hlea-existence-part {level=2}
Let $C$ be a type of Lean with $\mathrm{base}$ and $\mathrm{loop}$, and let $\Phi_B$ be as in @sec:hlea-collapse. Prove that $\Phi_B$ is surjective for every $B$, whatever $C$ is. Then let $B$ be one type with two different elements, and let $\Phi_B$ be injective. Prove $x = \mathrm{base}$ for all $x : C$. You may use excluded middle.
:::

::: exercise exr:hlea-set-pushout {level=2}
In Lean let $f : A \to B$ and $g : A \to C$. Let $P$ be the quotient of the sum $B + C$ by the relation that relates $\mathrm{inl}(f(a))$ to $\mathrm{inr}(g(a))$ for each $a : A$. Prove that for every type $D$ the map $t \mapsto (t \circ [\mathrm{inl}], t \circ [\mathrm{inr}])$ is a bijection from $P \to D$ to the set of the pairs $(h, k)$ with $h \circ f = k \circ g$. Here $[\mathrm{inl}] : B \to P$ sends $b$ to the class of $\mathrm{inl}(b)$, and $[\mathrm{inr}]$ is the same for $C$.
:::

::: exercise exr:hlea-set-join {level=2}
The join of two types is the pushout of the projections $X \leftarrow X \times Y \to Y$. Take the quotient $P$ of @exr:hlea-set-pushout for these maps. How many elements does $P$ have if $X$ and $Y$ both have an element? What is $P$ if $X$ is empty? Compare with @cor:hits-join-circles.
:::

::: exercise exr:hlea-three-horns {level=2}
In $S_3$ let $a := (1\,2)$ and $b := (1\,2\,3)$, where $hg$ means "first $g$, then $h$". Fill these horns in $N(S_3)$.

1. $\Lambda^2_1$ with $f_{01} = a$ and $f_{12} = b$
2. $\Lambda^2_0$ with $f_{01} = a$ and $f_{02} = b$
3. $\Lambda^2_2$ with $f_{02} = a$ and $f_{12} = b$

Why do the first two have the same new arrow?
:::

::: exercise exr:hlea-outer-horn {level=2}
Let $\mathcal{C}$ be a category whose objects form a set. Suppose that every horn $\Lambda^2_0$ in $N(\mathcal{C})$ has a filler. Prove that $\mathcal{C}$ is a groupoid.
:::

::: exercise exr:hlea-eq-rec {level=2}
The definition of `Ident.ofEq` takes a proof of a proposition and returns data.

1. Which rule of F7 allows this for `Eq`, and which property of the constructor does it need?
2. Lean refuses a function from `∃ n : ℕ, 0 < n` to `ℕ` that returns the witness $n$. Suppose that $w$ is such a function, with $w(\langle n, h \rangle) = n$ for all $n$ and $h$. Derive a contradiction.
3. Why does the argument of part 2 give no contradiction for `Ident.ofEq`?
:::

::: exercise exr:hlea-ring {level=2}
Let $e : \mathbb{N} \simeq \mathbb{Z}$ send $2k$ to $k$ and $2k + 1$ to $-(k + 1)$. Carry the ring $\mathbb{Z}$ to $\mathbb{N}$ by @prop:hlea-transport. Find the zero and the unit of the new ring, and compute $3 + 4$ and $3 \cdot 4$ in it. Then prove the law $x (y + z) = x y + x z$ of the new ring from the formulas, without part 2 of the proposition.
:::

::: exercise exr:hlea-checker-k {level=2 compute=true}
Use the checker in `examples/F11/checker`.

1. Write a term of the type `Π(A : U). Π(a : A). Π(p : Id A a a). Id (Σ(x : A). Id A a x) (a, p) (a, refl a)`, and let the checker accept it. Why does this not prove $p = \mathrm{refl}_a$?
2. Write `KType` for the type of `K` in the file proofs.go. Write a term that takes an element of `KType` and proves $p = q$ for all $p, q : x = y$ in all types. Which step uses path induction?
:::

::: exercise exr:hlea-lean-susp {level=2 lean=true}
With the definitions of @sec:hlea-collapse, prove part 2 of @prop:hlea-suspension-collapse in Lean. Which axiom does `#print axioms` show?

```lean
theorem Susp.one {A : Type u} (a : A) (x : Susp A) : x = Susp.N := by
  sorry
```
:::

::: exercise exr:hlea-checker-circle {level=3 compute=true}
Add a circle to a copy of the checker: a type `Circle` in `U` and the constants `base` and `loop`. Add an eliminator `rec(B, b, l, x)` for a type `B`, an element `b`, a path `l : Id B b b` and an element `x` of the circle. Let `rec` compute at `base`. Which type must the checker ask for in each place? Then state the path rule of @lem:hits-circle-rec for `rec`, and try to prove it with `refl`. Explain the message.
:::

::: exercise exr:hlea-segal {level=3}
Let $X$ be a simplicial set in which every horn $\Lambda^n_k$ with $n = 2$ or $n = 3$ has exactly one filler. Prove that $X_0$ is the set of objects and $X_1$ the set of arrows of a groupoid, where $f \in X_1$ goes from $d_1(f)$ to $d_0(f)$. Define $g \circ f$ by a horn $\Lambda^2_1$, prove the unit laws with $s_0(f)$ and $s_1(f)$, and prove associativity with a horn $\Lambda^3_1$.
:::

## Talk about it

- A friend says: "Lean proves that homotopy type theory is wrong." Which statement does Lean refute, and about which equality? What would you answer?
- In Lean the equality is a proposition, and in this book it is a type. Name one proof that becomes shorter in Lean, and one theorem that Lean loses.
- *Teach it.* Draw the three horns of @fig:hlea-horn. Let the listener find the missing arrow in each, first in a group and then in the category with one arrow $0 \to 1$.
- Project: write a term for the inverse law $p \bullet p^{-1} = \mathrm{refl}$ and one for the Eckmann-Hilton theorem, and let the checker of @sec:hlea-checker accept both.
