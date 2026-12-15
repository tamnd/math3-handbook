---
title: Imports and the import graph
---

A Lean file can use a declaration only if the file that declares it is imported, directly or through other files. The line `import Mathlib` of the earlier chapters imports the file `Mathlib.lean`, which imports each of the 8712 files of the library. This section looks at the imports of one file, at the graph that the imports of all the files make, and at what an import costs.

## The header of a file

The rank-nullity theorem of A1 for linear maps is `LinearMap.finrank_range_add_finrank_ker`, at line 173 of the file `Mathlib/LinearAlgebra/FiniteDimensional/Lemmas.lean`. The file starts with these lines.

```text
/-
Copyright (c) 2019 Chris Hughes. All rights reserved.
Released under Apache 2.0 license as described in the file LICENSE.
Authors: Chris Hughes
-/
module

public import Mathlib.LinearAlgebra.Dimension.DivisionRing
public import Mathlib.LinearAlgebra.Dimension.FreeAndStrongRankCondition
public import Mathlib.LinearAlgebra.FiniteDimensional.Basic
public import Mathlib.Tactic.IntervalCases

/-!
# Finite-dimensional vector spaces

This file contains some further development of finite-dimensional vector spaces, their dimensions,
and linear maps on such spaces.

Definitions are in `Mathlib/LinearAlgebra/FiniteDimensional/Defs.lean`
and results that require fewer imports are in `Mathlib/LinearAlgebra/FiniteDimensional/Basic.lean`.
-/

@[expose] public section

assert_not_exists Monoid.exponent Module.IsTorsion
```

Each file of Mathlib has this form. A comment gives the copyright, the license and the authors. The word `module` says that the file uses the module system of Lean: its declarations are private unless they are marked public, and `public section` marks all the declarations that follow. The attribute `@[expose]` also lets other files unfold the definitions. A `public import` passes the imported declarations on to each file that imports this one, and a plain `import` keeps them for this file. The comment that starts with `/-!` documents the module, and the documentation pages on the web are made from such comments.

The last line is a test. The command `assert_not_exists` fails if the declarations that it names are in scope. Here it says that the file must not depend on the exponent of a monoid or on torsion modules. A change elsewhere that adds such an import makes this line fail, and the author of the change sees that the file has become more expensive to import.

## The import graph

::: definition def:mlib-import-graph (Import graph) {lean="none: a graph made from the headers of the files, not a declaration"}
The **import graph** of a library is the directed graph with a vertex for each file and an edge $a \to b$ when the file $a$ imports the file $b$. Lean rejects an import that closes a cycle, so the graph has no cycle. The *depth* of a file is $0$ if it imports no file of the library, and otherwise one more than the largest depth of the files that it imports.
:::

Imports from outside the library, such as the files of Lean itself, are not vertices. A file can use the declarations of the files that it can reach by a path in the graph. Since the graph has no cycle, the depth is well defined, and it has a direct meaning.

::: proposition prop:mlib-depth (Depth is the longest path) {lean="none: a fact about finite graphs, used here for files"}
In a finite directed graph with no cycle, the depth of a vertex $a$ is the largest length of a path that starts at $a$. For each edge $a \to b$, the depth of $a$ is larger than the depth of $b$.
:::

::: proof
A path in a graph with no cycle never visits a vertex twice, so a path from $a$ has fewer edges than the graph has vertices, and a longest path from $a$ exists. Let $\ell(a)$ be its length. Use induction on $\ell(a)$. If $\ell(a) = 0$, then $a$ has no edge out, and its depth is $0$. Otherwise, each edge $a \to b$ followed by a longest path from $b$ is a path from $a$, so $\ell(b) + 1 \le \ell(a)$. A longest path from $a$ starts with some edge $a \to b$ and then goes on by a path from $b$, so $\ell(a) \le \ell(b) + 1$ for this $b$. Hence $\ell(a)$ is the largest value of $\ell(b) + 1$ over the edges $a \to b$, and each such $b$ has $\ell(b) < \ell(a)$. By induction, $\ell(b)$ is the depth of $b$, so $\ell(a)$ is the depth of $a$ by the definition. The second claim is the inequality $\ell(b) + 1 \le \ell(a)$.
:::

The depth matters for a build. A file can be compiled only after all the files that it imports, so with enough cores the files of depth $d$ compile at the same time, after those of smaller depth. The largest depth is the length of the longest chain of files that must compile one after the other.

## Counting the graph

The program `examples/F4/mathlibstats` reads a checkout of Mathlib and computes the import graph. Its function `Imports` reads the header of each file: it skips comments and the words `module`, `public` and `meta`, and stops at the first line that is not an import. Then each file is visited once: its depth is computed from the depths of its imports, then stored. A file that is met again while it is still being visited is on a cycle.

::: algorithm alg:mlib-count (Depths in the import graph)
1. given the files of a library, each with its imports
2. for each file $a$ whose depth is not yet known, visit $a$
3. to visit $a$: mark $a$ as busy, and let $d \leftarrow 0$
4. | for each import $b$ of $a$ that is a file of the library
5. | | if the depth of $b$ is not known and $b$ is busy, stop: the imports have a cycle
6. | | if the depth of $b$ is not known, visit $b$
7. | | let $d \leftarrow \max(d, \operatorname{depth}(b) + 1)$
8. | set $\operatorname{depth}(a) \leftarrow d$
:::

Each file is visited once and each import is looked at once, so the time is proportional to the number of files plus the number of imports. In Go:

```go file=examples/F4/mathlibstats/mathlibstats.go region=depth
// Depths gives each file its depth in the import graph: 0 for a file that
// imports no file of the library, and otherwise one more than the largest
// depth of the files that it imports. Imports from outside the library,
// such as Lean itself, do not count.
func Depths(files map[string]*File) (map[string]int, error) {
    depth := map[string]int{}
    busy := map[string]bool{}
    var visit func(m string) (int, error)
    visit = func(m string) (int, error) {
        if d, ok := depth[m]; ok {
            return d, nil
        }
        if busy[m] {
            return 0, fmt.Errorf("import cycle through %s", m)
        }
        busy[m] = true
        d := 0
        for _, im := range files[m].Imports {
            if _, ok := files[im]; !ok {
                continue
            }
            e, err := visit(im)
            if err != nil {
                return 0, err
            }
            d = max(d, e+1)
        }
        depth[m] = d
        return d, nil
    }
    for m := range files {
        if _, err := visit(m); err != nil {
            return nil, err
        }
    }
    return depth, nil
}
```

The tests of the program check it on a small library `tiny` of four files with a diamond of imports: `Logic.Basic` at the bottom, `Order.Basic` and `Algebra.Group` above it, and `Algebra.Order` on top, importing both. The depths are 0, 1, 1 and 2. The top file has depth 2, not 3, since the two paths share the bottom file.

The test `TestMathlib` runs the same code on the checkout of the pin. It found these counts, where an import counts only if both files are in the library:

```text
files 8712, lines 2368060, imports 23893
mean depth 77.7, deepest Mathlib.NumberTheory.ModularForms.DimensionFormulas.LevelOne at 178
depth of Mathlib.LinearAlgebra.FiniteDimensional.Lemmas 85, files it needs 1394
```

A file has fewer than three imports from the library on average, but the chains are long. @fig:mlib-import-depth shows how many files have each depth. Below depth 6 are 41 files of `Tactic`, `Lean` and `Util`, mostly linters. At depth 6 is `Mathlib.Init`, which imports the linters, so that each file above it has them. The 193 files that import only `Mathlib.Init`, 109 of them tactics, give the spike at depth 7. Half of the library lies between depth 54 and depth 98. The deepest file is about modular forms, which use algebra, analysis and topology at once.

::: figure fig:mlib-import-depth {fig=f4-mlib-import-depth width=0.9}
The number of files of Mathlib at each depth of the import graph, at the pin. The dashed line is the mean depth, 77.7. The coloured bar holds the file of the rank-nullity theorem, at depth 85. The deepest file has depth 178.
:::

The file of the rank-nullity theorem has depth 85, near the mean, and it needs 1394 files, itself included. @fig:mlib-imports-slice shows the first two levels below it. The four imports lead to twelve more files, from the dimension of a module over a ring to a tactic that does cases on bounded numbers.

::: figure fig:mlib-imports-slice {fig=f4-mlib-imports-slice width=0.85}
The file `FiniteDimensional.Lemmas`, its four imports, and the twelve files that these import. The prefix `Mathlib.LinearAlgebra.` is left out of the names. Below these levels, the file needs 1394 files in all.
:::

## What an import costs

To import a file is to load the compiled form of the file and of each file below it. A file that imports less starts faster. This file imports the one file of the theorem:

```lean
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas

#check LinearMap.finrank_range_add_finrank_ker
```

```text
LinearMap.finrank_range_add_finrank_ker.{u, v, v'} {K : Type u} {V : Type v} [Ring K] [HasRankNullity.{v, u} K]
  [StrongRankCondition K] [AddCommGroup V] [Module K V] {V₂ : Type v'} [AddCommGroup V₂] [Module K V₂]
  [Module.Finite K V] (f : V →ₗ[K] V₂) : Module.finrank K ↥f.range + Module.finrank K ↥f.ker = Module.finrank K V
```

The statement is more general than in A1. The scalars form a ring `K` with two conditions on its modules, and a field has both, so it covers each vector space of A1. On the server of this book, under a high load from other jobs, this file took 14 to 17 seconds and 2.2 GB of memory to check. The same `#check` after `import Mathlib` took 29 to 41 seconds and 6.6 GB.

A narrow import has a risk: the name must be in the files that you import. The file `Dimension.RankNullity`, whose name looks right, is at depth 82 and does not import `FiniteDimensional.Lemmas`:

```text
import Mathlib.LinearAlgebra.Dimension.RankNullity

#check LinearMap.finrank_range_add_finrank_ker
#check Real.pi
```

```text
error: Unknown constant `LinearMap.finrank_range_add_finrank_ker`
error: Unknown identifier `Real.pi`
```

For your own projects, `import Mathlib` is the simple choice, and this book uses it. Mathlib itself must import narrowly, since a change to a file means a new compile of each file above it in the graph. Of the 8712 files, 7933 import `Mathlib.Order.Basic` directly or through other files, and 1673 import the file of the rank-nullity theorem. A change to `Order.Basic` makes almost the whole library compile again. This is why Mathlib has a cache of compiled files, which `lake exe cache get` downloads, and why a reviewer asks about each new import in a low file.

::: check chk:mlib-imports
1. Give the depths of the four files of `tiny` if the file `Mathlib.Algebra.Group` also imports `Mathlib.Order.Basic`.
2. Why can the depth of a file not be computed if two files import each other?
3. The file `Mathlib.Order.Basic` has 7933 files above it. Which files must compile again after a change to a file that no other file imports?
:::
