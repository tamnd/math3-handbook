---
title: Reading the library
---

This section maps the folder `Mathlib/CategoryTheory`, gives the names of Chapters 8 to 12 in it, and shows how to find a name. It ends with the places where Mathlib's choices differ from the book's.

## The folders

At the pin of the book, the folder `Mathlib/CategoryTheory` holds $1140$ Lean files. $57$ of them sit at the top, among them `Iso.lean`, `NatTrans.lean`, `Equivalence.lean` and `Yoneda.lean`, and the others fill $60$ folders. @fig:ctml-folders shows the largest folders. A short script counts the files of each folder.

```python
import os
from collections import Counter

root = "Mathlib/CategoryTheory"
count = Counter()
for folder, _, files in os.walk(root):
    top = os.path.relpath(folder, root).split(os.sep)[0]
    count[top] += sum(f.endswith(".lean") for f in files)
for name, n in count.most_common(15):
    print(n, name)
```

The entry `"."` collects the $57$ files at the top, and each other entry is a folder with the files of its subfolders. The script prints the top and the $14$ largest folders.

::: figure fig:ctml-folders {fig=f6-ctml-folders width=0.95}
The $14$ largest folders of Mathlib/CategoryTheory at the pin of the book, by their number of Lean files, subfolders included. Limits has $214$ files, Sites $119$ and Monoidal $100$. The coloured bars mark the folders that hold the definitions of Chapters 1, 2, 5, 6, 7, 9, 10, 11 and 12. Together the $14$ folders hold $827$ of the $1140$ files.
:::

The names of Chapters 8 to 12 are in these folders.

- *Monads* (Chapter 8) are in `Monad`: the structure `Monad` with its unit `Monad.η` and multiplication `Monad.μ`, the algebras `Monad.Algebra`, the category `Kleisli`, and the monad `Adjunction.toMonad` of an adjunction.
- *Abelian categories* (Chapter 9) are in `Preadditive` and `Abelian`: the classes `Preadditive` and `Abelian`, with `Limits.kernel` and `Limits.cokernel` in `Limits`.
- *Monoidal and closed categories* (Chapter 10) are in `Monoidal`: the class `MonoidalCategory`, the class `BraidedCategory`, and in the subfolder `Monoidal/Closed`, with $14$ files, the class `MonoidalClosed` and the internal hom `ihom`. There is no folder `Closed` at the top. A cartesian closed category is a `CartesianMonoidalCategory` with `MonoidalClosed`.
- *Kan extensions* (Chapter 11) are in `Functor/KanExtension`, with $13$ files: `Functor.LeftExtension`, `Functor.IsLeftKanExtension` and the adjunction `Functor.lanAdjunction`.
- *Sheaves* (Chapter 12) are in `Sites`, for sheaves on a category with a `GrothendieckTopology`, and in `Mathlib/Topology/Sheaves`, with $30$ files, for sheaves on a space: `TopCat.Sheaf` and `TopCat.Presheaf.stalk`.

## Finding a name

The command `#check` prints the type of a name, with its implicit arguments. With `@` before the name, it prints the statement as one ∀-formula, with fresh universe names `u_1` and `u_2`.

```lean
#check @Category.assoc
```

Lean answers with the statement of the axiom: for objects `W X Y Z` and morphisms `f`, `g` and `h`, the equation `(f ≫ g) ≫ h = f ≫ g ≫ h`. The tactic `exact?` searches the library for a term that closes the goal and prints it. Take the goal `m ≤ n` with a morphism `f : m ⟶ n` of the preorder ℕ in context. Then it finds a proof such as `leOfHom f` of @prop:ctml-preorder-thin, and it may print the alias `f.le`.

The names follow rules, so they can often be guessed. A theorem is named after its statement, in lower case with underscores: `Functor.map_comp` says that `map` preserves `comp`, and `limit.hom_ext` is the extensionality of morphisms into `limit F`. A structure or class has a name in upper case, such as `IsLimit` or `HasLimit`. A name ending in `_assoc` comes from `@[reassoc]`. A name with `Iso` is about an isomorphism `X ≅ Y`, the structure of Mathlib for @def:cat-isomorphism.

## Where Mathlib differs from the book

1. *Hom-sets live in a universe.* The book asks for locally small categories, in which each $\operatorname{Hom}(X, Y)$ is a set. Mathlib asks that each `X ⟶ Y` live in one universe `Type v`, fixed with the category. The book's set becomes a type of `Type v`, and the class `LocallySmall.{w}` compares a category with another universe.
2. *Morphisms of types are wrapped.* The morphisms of `Type u` are terms of a structure `TypeCat.Hom` around the functions, made by `↾f`, and not the functions themselves (@sec:ctml-categories).
3. *Objects are bundled.* The book's $\mathsf{Grp}$ has groups as objects. In Mathlib its objects are structures of type `GrpCat`, its morphisms wrap homomorphisms, and the passage to the unbundled library goes through `GrpCat.of`, `f.hom` and `GrpCat.ofHom` (@sec:ctml-bundled).
4. *Composites go in the order of the arrows.* The book's $g \circ f$ is `f ≫ g`, and the book's $G \circ F$ for functors is `F ⋙ G`.
5. *Existence is separate from data.* The book says "a limit" and then speaks of "the limit", unique up to a unique isomorphism. Mathlib separates the proposition `HasLimit F` from the data `IsLimit`, and `limit F` is a choice (@sec:ctml-limits).

None of these changes a theorem of the book. They change how a statement is written, and they make the proofs in Lean handle universes, wrappers and choices that the book leaves implicit.

::: check chk:ctml-library
1. In which folder are the definitions of Chapter 8 at the pin of the book, and how many files does it have, subfolders included?
2. What does `#check @Functor.map_comp` print, in words?
3. How does the book's $\operatorname{Hom}(X, Y)$ for groups $X$ and $Y$ appear in Mathlib?
:::
