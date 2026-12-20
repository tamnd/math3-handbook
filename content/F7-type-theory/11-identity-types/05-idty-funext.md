---
title: "Function extensionality"
---

Function extensionality for the identity type is the statement
$$ \Pi f\,g{:}(\Pi x{:}A.\,B\,x).\,(\Pi x{:}A.\,\mathrm{Id}(f\,x, g\,x)) \to \mathrm{Id}(f, g). $$
The converse is a theorem: from $p : \mathrm{Id}(f, g)$, the term $\mathrm{ap}_{\lambda h.\,h\,x}(p)$ of @prop:idty-ap is a path from $f\,x$ to $g\,x$ for each $x$.

The statement itself has no proof by the rules of Section 11.2. Hofmann studied this gap, and the ways to add extensional principles to intensional type theory, in his thesis [@hofmann1997]. One argument uses canonicity: in the theory with no axioms, each closed term of an identity type reduces to a $\mathrm{refl}$. Take $f = \lambda n.\,n + 0$ and $g = \lambda n.\,0 + n$ on $\mathbb{N}$, with the addition that recurses on its second argument. Induction on $n$ gives a closed proof of $\Pi n.\,\mathrm{Id}(f\,n, g\,n)$. If function extensionality were a closed term, it would give a closed term of $\mathrm{Id}(f, g)$, and so $\mathrm{refl}_f : \mathrm{Id}(f, g)$ and $f \equiv g$. But $f$ reduces to $\lambda n.\,n$, and $\lambda n.\,0 + n$ is a different normal form.

Lean does not take function extensionality as an axiom. It proves the theorem `funext` from the quotient types of F4, as @prop:sfq-funext-from-quot showed, and Lean 4.36.0 reports this:

```text
#print axioms funext
'funext' depends on axioms: [Quot.sound]
```

The proof does not come from the rules of `Eq`: it moves the functions into a quotient, where `Quot.sound` makes the pointwise equal functions equal. So the axiom `Quot.sound` adds to Lean the extensional part of equality that the rules leave out.

Chapter 8 needed this principle at one place. The W-types of @def:indt-w-type have a branch function at each node, and two trees with pointwise equal branches are equal only by function extensionality. So the encoding of ℕ as a W-type is an equivalence only with it (@prop:indt-nat-w), and so is the uniqueness half of @thm:indt-w-initial. Section 11.6 states that the univalence axiom implies function extensionality (@thm:idty-ua-funext).
