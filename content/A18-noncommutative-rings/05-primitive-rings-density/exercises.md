---
title: Exercises
---

::: exercise exr:prmt-integers {level=1}
Show that $\mathbb{Z}$ and $\mathbb{Q} \times \mathbb{Q}$ are not left primitive. For each of them, find a simple module and its annihilator.
:::

::: exercise exr:prmt-matrix-ring {level=1}
Let $D$ be a division ring and $n \geq 1$. Show that $M_n(D)$ is left primitive, with the columns $D^n$ as a faithful simple module. Show that the right multiplications $v \mapsto v d$ with $d \in D$ are $M_n(D)$-linear.
:::

::: exercise exr:prmt-weyl-square {level=1}
Find all $a \in A_1(\mathbb{Q})$ with $a(1) = 0$ and $a(x) = x^2$. Show that they form the set $x^2 \partial + A_1(\mathbb{Q}) \partial^2$, and find the one of least order.
:::

::: exercise exr:prmt-boolean {level=1}
A ring is Boolean when $x^2 = x$ for all $x$. Show that a Boolean ring has $2 = 0$ and is commutative. Hint: expand $(x + x)^2$ and $(x + y)^2$.
:::

::: exercise exr:prmt-minimal-left {level=2}
Let $R$ be a prime ring with a minimal left ideal $L$. Show that $R$ is left primitive.
:::

::: exercise exr:prmt-corner {level=2}
Let $R$ be a left primitive ring and $e \neq 0$ an element with $e^2 = e$. Show that $eRe$ is left primitive. Hint: if $V$ is a faithful simple $R$-module, use $eV$.
:::

::: exercise exr:prmt-matrices {level=2}
Let $R$ be a ring and $n \geq 1$. Show that $M_n(R)$ is left primitive exactly when $R$ is left primitive. Hint: for one direction use the columns $V^n$, and for the other use @exr:prmt-corner.
:::

::: exercise exr:prmt-finite-rank {level=2}
Let $D$ be a division ring, $V$ a right $D$-space of any dimension, and $F$ the set of maps of finite rank in $\operatorname{End}(V_D)$. Show that $F$ is an ideal, and that every nonzero ideal of $\operatorname{End}(V_D)$ contains $F$.
:::

::: exercise exr:prmt-cube {level=2}
Let $R$ be a ring with $x^3 = x$ for all $x \in R$. Prove that $R$ is commutative by equations only, without @thm:prmt-commutativity, in these steps.

1. Show that $6 = 0$ in $R$, and that $e = 3$ satisfies $e^2 = e$.
2. Show that $R \cong eR \times (1 - e)R$ as rings, that $2 = 0$ in $eR$ and $3 = 0$ in $(1 - e)R$, and that both factors satisfy $x^3 = x$.
3. If $2 = 0$, show that $x^2 = x$ for all $x$, and apply @exr:prmt-boolean.
4. If $3 = 0$, show that every $x$ with $x^2 = x$ is central, that every $x^2$ is central, and then that every $x$ is central.
:::

::: exercise exr:prmt-center {level=2}
Show that the center of a left primitive ring is a commutative domain. Show that it is a field when the faithful simple module has finite dimension over its division ring. Compare with @exr:prsr-centre.
:::

::: exercise exr:prmt-countable-nil {level=2}
Show that every $\mathbb{C}$-algebra of countable dimension has a nil Jacobson radical. Then show that the local ring $\mathbb{C}[t]_{(t)}$ has a Jacobson radical that is not nil, and find which hypothesis of @thm:prmt-amitsur-nil fails for it.
:::

::: exercise exr:prmt-compute {level=2 compute=true}
Use `Prescribe` of `examples/A18/density`, or your own program. For each list $(g_0, \dots, g_4)$, find the operator of least order in $A_1(\mathbb{Q})$ with $a(x^j) = g_j$ for $j = 0, \dots, 4$, and explain the answer.

1. $g_j = x^j + j x^{j-1}$.
2. $(0, 0, 2, 6x, 12x^2)$.
3. $(1, x, x^2, x^3, x^4 + 1)$.
:::

::: exercise exr:prmt-square-central {level=3}
Let $R$ be a ring in which $x^2 - x$ is central for every $x$. Show that $R$ is commutative. Hint: replace $x$ by $x + y$.
:::

::: exercise exr:prmt-two-modules {level=3}
Let $V_1$ and $V_2$ be simple left $R$-modules that are not isomorphic, with division rings $D_1$ and $D_2$. Let $v_1, \dots, v_n \in V_1$ be independent over $D_1$ and $u_1, \dots, u_m \in V_2$ independent over $D_2$. Show that for any $w_1, \dots, w_n \in V_1$ and $y_1, \dots, y_m \in V_2$ there is $r \in R$ with $r v_i = w_i$ and $r u_j = y_j$ for all $i$ and $j$. Hint: let $z = (v_1, \dots, v_n, u_1, \dots, u_m)$ in $M = V_1^n \oplus V_2^m$, and show that $Rz = M$.
:::

::: exercise exr:prmt-end-quotient {level=4}
Let $k$ be a field, $V$ a $k$-space with basis $e_1, e_2, \dots$, $R = \operatorname{End}_k(V)$ and $F$ the ideal of maps of finite rank.

1. Show that the ideals of $R$ are $0$, $F$ and $R$. Hint: for $T$ of infinite rank, find $A$ and $B$ in $R$ with $A T B = 1$.
2. Show that $R/F$ is a simple ring, so that it is left primitive.
3. Show that $R/F$ is not left Artinian.

We wrote this exercise ourselves. Its facts are classical, but we did not open a source for them.
:::

::: exercise exr:prmt-lean {level=2 lean=true}
In Lean 4 with Mathlib, fill in the proof. Mathlib's `jacobson_density` takes a semisimple module $M$ over $R$, a map $f$ that commutes with every $R$-linear map of $M$, and a finite set $s$ of vectors. It gives $r \in R$ that agrees with $f$ on $s$. Apply it to two vectors.

```lean
example {R M : Type*} [Ring R] [AddCommGroup M] [Module R M] [IsSemisimpleModule R M]
    (f : Module.End (Module.End R M) M) (m₁ m₂ : M) :
    ∃ r : R, f m₁ = r • m₁ ∧ f m₂ = r • m₂ := by
  sorry
```
:::

## Talk about it

- The density theorem asks for vectors independent over $D$, not over $\mathbb{Z}$ or over a field inside $R$. What goes wrong for vectors that are independent only over a smaller ring?
- Why does the definition of a left primitive ring ask for a faithful module? Which results of this chapter fail for a ring with a simple module that is not faithful?
- The proof of @thm:prmt-commutativity passes to division rings. Which steps would be easier if one exponent $n$ worked for all $x$?
- *Teach it.* Explain to a friend why $M_2(\mathbb{Q})$ sends the vectors $(1, 1)$ and $(1, -1)$ to any two vectors, and why no ring element sends $(1, 1)$ and $(2, 2)$ to $(1, 0)$ and $(0, 1)$.
- Project: extend `examples/A18/density` to the operators of @eq:prmt-free-operators on three letters $x, y, z$ with $z e_i = e_{i^3 + 2}$, and test whether the index polynomials of distinct words of length at most $6$ are distinct.
