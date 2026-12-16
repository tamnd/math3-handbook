---
title: The attribute book
---

A statement of the book and a declaration of math3-lean meet in one string: the label of the statement. This section makes that precise.

## Ties

::: definition def:m3l-tie (Book tie) {lean="none: a relation between a text and a Lean project, not a Lean object"}
A **book tie** is a pair of a label of the handbook and a declaration of math3-lean in the namespace `Math3`, such that the declaration carries the attribute `@[book "label"]`. A label has the form `kind:slug`. The kind is one of `def`, `thm`, `prop`, `lem`, `cor`, `alg` and `exr`. The slug is not empty, has only lower case letters, digits and hyphens, and does not start or end with a hyphen.
:::

A tie says that the declaration is the Lean form of the statement with that label. The Markdown never names the Lean declaration, so a rename in Lean changes nothing in the text. A label does not change after a release, so a tie stays valid while the Lean side moves.

Here is a file of the form of math3-lean, checked at the pin. It imports two narrow modules of Mathlib and the module `Math3.Core`, which makes the attribute.

```lean
import Mathlib.Algebra.BigOperators.Intervals
import Mathlib.Tactic.Ring
import Math3.Core

namespace Math3.F4

/-- **Theorem (odd numbers and squares).** For each natural number $n$,
$2n + 1 + n^2 = (n + 1)^2$. -/
@[book "thm:m3l-odd-square"]
theorem odd_add_sq (n : ℕ) : 2 * n + 1 + n ^ 2 = (n + 1) ^ 2 := by
  ring

end Math3.F4
```

The attribute checks the form of the label when Lean reads the file. A label with an upper case kind, or with the sign `_` in its slug, gives an error at the label.

```text
error: `Thm:m3l-odd-square` is not a book label: write `kind:slug`, with a kind of def, thm, prop, lem, cor, alg, exr and a slug of lower case letters, digits and hyphens
```

A declaration outside the namespace `Math3` cannot carry a label at all.

```text
error: only a declaration in the namespace `Math3` can carry `@[book]`
```

The attribute is a *parametric attribute*: Lean stores one string for each declaration that carries it, and it writes these strings into the compiled file of the module. So the labels travel with the library, and a program that imports the library can read them all. One detail of Lean shapes the layout: an attribute that a module registers works only in the modules that import it. This is why the attribute is in Core and the tests are in their own library.

## The file book.json

The program `lake exe bookexport` imports the libraries, walks through all declarations, and writes one entry for each tied declaration into `book.json`. Here is the entry of a theorem of the test library, as the golden file of Section 11.3 holds it.

```json
{
 "name": "Math3Test.double_add",
 "label": "thm:double-add",
 "kind": "theorem",
 "library": "Math3Test",
 "module": "Math3Test.Fixture",
 "file": "Math3Test/Fixture.lean",
 "lines": [27, 32],
 "statement": "Math3Test.double_add (m n : Nat) : Math3Test.double (m + n) = Math3Test.double m + Math3Test.double n",
 "axioms": ["propext", "Quot.sound"],
 "complete": true,
 "status": "proved"
}
```

The entry also has the volume, the docstring, and the fields `sorry`, `proves` and `deprecated`. They are left out here, and the file lists the fields in another order. @fig:m3l-attribute puts the declaration and its entry side by side.

::: figure fig:m3l-attribute {fig=f4-m3l-attribute width=1.0}
Lines 27 to 32 of `Math3Test/Fixture.lean` and some fields of their entry in `book.json`. The label, the name, the file, the lines and the axioms come from the declaration. The kind and the status are computed from them.
:::

The status follows from the kind and the axioms, in this order. If the axioms contain `sorryAx`, the status is `sorry`. Else, if they contain an axiom beyond the three standard ones, it is `axiom`. Else a theorem is `proved`, a definition whose type ends in `Prop` is `stated`, and any other definition is `defined`.

A statement can come before its proof. Then it is a `def` of type `Prop` with the label, and a later theorem of that type carries the same label. For this theorem, the field `proves` names the statement. The tests have such a pair, `Math3Test.NoLargest` and `Math3Test.noLargest`.

At the pin, `book.json` has 1398 entries: 821 proved, 305 stated and 272 defined, with no `sorry` and no other axiom. The 305 stated entries are the 47 exercises and the definitions of predicates, such as `Math3.A1.Orthogonal`, whose type ends in `Prop`.

::: check chk:m3l-attribute
1. Which of `exr:2x2-inverse`, `rmk:note` and `def:dot-product-` are labels?
2. What is the status of a theorem whose proof uses `Classical.choice` and `sorry`?
3. Why does a rename of a Lean declaration not change the text of the book?
:::
