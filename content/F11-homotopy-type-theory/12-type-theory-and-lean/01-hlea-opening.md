---
title: Write it in Lean
---

The circle of Chapter 6 is a type with a point and a loop. Lean cannot add a path as a constructor, but it can speak about every type that has a point and a loop. We put the three data into a structure.

```lean
structure Space where
  C : Type
  base : C
  loop : base = base
```

In the type theory of this book the circle gives an element $(S^1, \mathrm{base}, \mathrm{loop})$ of the matching Σ-type, and its loop is not $\mathrm{refl}$ (@prop:hits-loop-nontrivial). So let us ask Lean for a `Space` whose loop is not `rfl`. We try, we fail, and then we try to prove the opposite. This works at once.

```lean
theorem loop_is_rfl (S : Space) : S.loop = rfl := rfl
```

Read this statement with care. It speaks about every type of `Type` with a point and a loop, and not about one type that we built badly. No choice of `C`, `base` and `loop` gives a loop that differs from `rfl`. The proof is `rfl`, so the kernel of Lean sees nothing to prove.

Where is the step that differs? It is not path induction. Lean has it as `Eq.rec`, the based form of @thm:mltt-based-induction. Path induction does not prove the statement either. To use it on a loop $p : a = a$ we need a family over all paths $q : a = z$ with a free end $z$, and $q = \mathrm{refl}_a$ makes no sense for such a $q$. This is the obstruction of F7 behind @thm:idty-k-uip, and the checker of @sec:hlea-checker reports it for exactly this family. The proof in Lean never uses `Eq.rec`. So another rule must be at work, and the next section names it.

::: check chk:hlea-opening

1. What does `loop_is_rfl` say about a type that has only one loop at `base`?
2. Which element of the Σ-type $\sum_{C : \mathcal{U}_0} \sum_{b : C} (b = b)$ shows that the same statement is false in the type theory of this book?
3. Why is the family $q \mapsto (q = \mathrm{refl}_a)$ not a motive for path induction on $p : a = a$?
:::
