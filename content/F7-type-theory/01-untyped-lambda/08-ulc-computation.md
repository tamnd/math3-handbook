---
title: "Link: computation"
---

This section meets F5, which uses the λ-calculus as a model of computation in its Chapter 5. It explains why a calculus that computes everything cannot serve as a logic, and so why the next chapter adds types. The later chapters do not depend on it.

## Computation {#sec:ulc-link-f5 link=F5}

Numbers can be coded as terms. Write $f^n x$ for $f(f(\cdots(f x)\cdots))$ with $n$ copies of $f$, so that $f^0 x = x$. The Church numeral of $n$ is the term $\overline{n} = \lambda f.\lambda x.f^n x$, which applies a function $n$ times. So $\overline{0} = \lambda f.\lambda x.x$, $\overline{1} = \lambda f.\lambda x.f x$ and $\overline{2} = \lambda f.\lambda x.f(f x)$. Arithmetic is then a set of terms. The successor $\lambda n.\lambda f.\lambda x.f(n f x)$ applies $f$ once more than $n$ does, and row 19 of the table of @sec:ulc-strategies shows it sending $\overline{1}$ to $\overline{2}$ in three steps. The term $\overline{m}\,\overline{n}$ applies the function "apply $f$ $n$ times" $m$ times, so it computes $\overline{n^m}$. Row 9 is the case $\overline{2}\,\overline{2}$: normal order reaches $\lambda x.\lambda x'.x(x(x(x x')))$, which is $\overline{4}$ with other bound names.

A program also needs loops, and the λ-calculus gets them from self-application. Let $W = \lambda x.f(x x)$. Then $Y f \to_\beta W W \to_\beta f(W W)$, and $f(Y f) \to_\beta f(W W)$, so
$$ Y f =_\beta f(Y f). $$
So $Y f$ is a fixed point of $f$, for every term $f$. With $Y$, a function can call itself, as in a [[recursive-definition|recursive definition]]. The term $Y f$ has no normal form when $f$ is a variable (row 16 of the table): each step of normal order after the first makes one more copy of $f$.

A partial function on the natural numbers is λ-definable if some term $F$ does two things. It sends each $\overline{n}$ to the numeral of the value at $n$ where the function is defined, and to a term with no normal form where it is not. Church proposed that the λ-definable functions are exactly the functions that can be computed by an algorithm [@church1936a], and Turing showed that they are the functions that his machines compute [@turing1937]. F5 proves in its Chapter 5 that the λ-definable functions are the [[computable-function|computable functions]] of its Chapter 1.

This has two consequences for this chapter. First, since some computable functions are partial, some terms have no normal form, as $\Omega$ showed in @prop:ulc-omega. Second, no algorithm decides whether a term has a normal form [@church1936a], so no simple condition on untyped terms separates the ones that terminate.

For logic this is fatal. Church meant his calculus of 1932 as a foundation for logic, in which formulas are terms [@church1932]. Fixed points such as $Y f$ let a formula speak about itself, and Kleene and Rosser proved that the systems of logic of Church and of Curry are inconsistent [@kleenerosser1935]. What survived was the part of the calculus without logic, the subject of this chapter, which is consistent in the sense of part 3 of @prop:ulc-unique-normal-form.

The cure is to give each term a type, and to allow $M N$ only when the type of $N$ fits the type of $M$. Then $x x$ has no type, since $x$ would need a type $A$ and a type $A \to B$ at once. The next chapter defines the simply typed λ-calculus and proves that every typed term is strongly normalizing. Lean is typed in this way, and it rejects the term $\lambda x.x x$:

```lean
#check fun x => x x
```

```text
D.lean:1:16: error: Function expected at
  x
but this term has type
  ?m.1

Note: Expected a function because this term is being applied to the argument
  x
fun x => ?m.3 : (x : ?m.1) → ?m.4 x
```

Lean gives $x$ an unknown type `?m.1`, finds that `x` is applied to an argument while its type is not a function type, and stops with an error.
