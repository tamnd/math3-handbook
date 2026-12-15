---
title: Algebra
---

To expand $(a + b)^2$ by hand, you use the distributive law, commutativity and the collection of like terms. The tactic `ring` does this for any expression in a commutative ring. This section explains how it works, and gives the tactics for fields, for linear combinations of hypotheses and for groups.

## ring

```lean
example (a b : ℝ) : (a + b) ^ 2 = a ^ 2 + 2 * a * b + b ^ 2 := by ring
example (a b : ℝ) : (a + b) * (a - b) = a ^ 2 - b ^ 2 := by ring
example (a b : ℕ) : (a + b) ^ 3 = a ^ 3 + 3 * a ^ 2 * b + 3 * a * b ^ 2 + b ^ 3 := by ring
example {R : Type*} [CommRing R] (a b : R) : (a + b) ^ 2 = a ^ 2 + 2 * a * b + b ^ 2 := by ring
```

`ring` works in every commutative ring, and in every commutative semiring such as `ℕ`, where there is no subtraction. When the equation is false, `ring` fails and shows the normal forms of the two sides:

```text
example (a b : ℝ) : (a + b) ^ 2 = a ^ 2 + b ^ 2 := by ring
Try this:
  [apply] ring_nf

  The `ring` tactic failed to close the goal. Use `ring_nf` to obtain a normal form.

  Note that `ring` works primarily in *commutative* rings. If you have a noncommutative ring, abelian group or module, consider using `noncomm_ring`, `abel` or `module` instead.
error: unsolved goals
a b : ℝ
⊢ a * b * 2 + a ^ 2 + b ^ 2 = a ^ 2 + b ^ 2
```

From the left side you read the term $2ab$ that the right side lacks. The tactic `ring_nf` puts the goal, or a hypothesis with `ring_nf at h`, into this normal form and leaves it there.

## The normal form of a polynomial

Every expression built from variables, integers, `+`, `-`, `*` and powers with constant exponents is equal to a sum of monomials. A monomial is a coefficient times a product of variables. Multiply out each product with the distributive law, sort the variables of each monomial in a fixed order, and add the coefficients of equal monomials. Drop the monomials with coefficient $0$, and sort the monomials in a fixed order too. The result is the normal form, and @fig:auto-ring-normal shows it for two expressions.

::: figure fig:auto-ring-normal {fig=f4-auto-ring-normal width=1.0}
Two expressions with the same normal form. Each side is multiplied out into monomials, the monomials are sorted, and equal monomials are added. Both sides give $a^2 + 2ab + b^2$, so they are equal in every commutative ring.
:::

::: proposition prop:auto-ring-normal-form (Equality by normal form) {lean="none: a statement about all commutative rings at once, proved with the polynomial ring"}
Let $e_1$ and $e_2$ be expressions built from the variables $x_1, \dots, x_n$, integers, addition, subtraction, multiplication and powers with constant exponents. Then $e_1 = e_2$ holds for all values of the variables in every commutative ring if and only if $e_1$ and $e_2$ have the same normal form.
:::

::: proof
Each step that computes the normal form uses an axiom of a commutative ring: the distributive law, associativity, commutativity, or the rules for $0$ and $1$. So in every commutative ring, each expression is equal to its normal form, for all values of the variables. If the normal forms of $e_1$ and $e_2$ are the same, then $e_1 = e_2$ in every commutative ring.

For the converse, take the ring $\mathbb{Z}[x_1, \dots, x_n]$ of polynomials with integer coefficients, and give each variable the value $x_i$ itself. A polynomial is a finite sum of monomials with integer coefficients, and two polynomials are equal exactly when they have the same coefficient at each monomial. A normal form is such a sum, written in a fixed order. So if the normal forms of $e_1$ and $e_2$ differ, then $e_1$ and $e_2$ are different polynomials, and $e_1 = e_2$ fails in this ring.
:::

So `ring` is a decision procedure for the equations of commutative rings (@def:auto-decision-procedure). It computes the two normal forms and, when they agree, it builds a proof that each side equals the common form. Then the kernel checks this proof. The normal form also explains what `ring` does not prove:

- In `ZMod 3`, the equation $a^3 = a$ holds for all $a$, but it does not hold in every commutative ring, so `ring` fails on it.
- In a ring that is not commutative, $(a + b)^2 = a^2 + ab + ba + b^2$, and `ring` fails on the commutative form. The tactic `noncomm_ring` handles such rings.
- In a field, `ring` treats $x^{-1}$ almost as a new variable. It fails on $x \cdot x^{-1} = 1$, which needs $x \ne 0$.

## A program

The program `examples/F4/ringnf` computes normal forms over the integers. A monomial is the sorted list of its variables, with repeats, such as `a*a*b` for $a^2 b$. A polynomial is a map from monomials to nonzero coefficients.

::: algorithm alg:auto-ring-normal-form (The normal form of a polynomial expression)
1. given an expression $e$
2. if $e$ is an integer $c$, return the polynomial $\{1 \mapsto c\}$, or the empty map if $c = 0$
3. if $e$ is a variable $x$, return $\{x \mapsto 1\}$
4. if $e = e_1 + e_2$, add the coefficients of the forms of $e_1$ and $e_2$ at each monomial, and delete the zeros
5. if $e = e_1 \cdot e_2$, then for each term $c_1 m_1$ of the form of $e_1$ and $c_2 m_2$ of the form of $e_2$
6. | let $m$ be the sorted list of the variables of $m_1$ and $m_2$
7. | add $c_1 c_2$ to the coefficient at $m$, and delete it if it becomes zero
8. if $e = e_1^k$, multiply $k$ copies of the form of $e_1$
9. if $e = -e_1$ or $e = e_1 - e_2$, negate the coefficients where needed and add
:::

Line 6 is the only place where commutativity is used: the variables of a product are sorted. In Go:

```go file=examples/F4/ringnf/ringnf.go region=mul
// Mul returns p * q. The product of two monomials joins their lists of
// variables and sorts the result; this is where commutativity is used.
func Mul(p, q Poly) Poly {
    r := Poly{}
    for k1, c1 := range p {
        for k2, c2 := range q {
            var vs []string
            if k1 != "" {
                vs = append(vs, strings.Split(k1, "*")...)
            }
            if k2 != "" {
                vs = append(vs, strings.Split(k2, "*")...)
            }
            sort.Strings(vs)
            r.addTerm(Mono(vs).key(), new(big.Int).Mul(c1, c2))
        }
    }
    return r
}
```

The method `String` writes the monomials in order of degree, so the forms are easy to compare. The tests check that $(a + b)(a - b) + b^2$ gives `a^2`, that $(a + b + c)^4$ and $(c + b + a)^4$ give the same form, and that $(a - b)^2$ and $(b - a)^2 + 1$ give different forms. The form of $(a + b + c)^6$ has 28 monomials, and the coefficient of $a^2 b^2 c^2$ is 90, the number of ways to choose which two of six factors give $a$ and which two of the rest give $b$.

The `ring` of Mathlib works in the same way. Its normal form is a sum of products of powers of atoms, with numerals as coefficients, where an atom is a subterm that is not built by the ring operations. It produces a proof of each step at the same time. A form of size $s$ costs time that grows with $s$, and Section 7.6 measures it.

## Fields

In a field, a hypothesis $x \ne 0$ allows you to clear a denominator. The tactic `field_simp` multiplies out the denominators that it can prove nonzero, and leaves an equation without division:

```lean
example (x : ℝ) (hx : x ≠ 0) : (x ^ 2 + x) / x = x + 1 := by field_simp
example (a b c d : ℝ) (hb : b ≠ 0) (hd : d ≠ 0) :
    a / b + c / d = (a * d + b * c) / (b * d) := by field_simp
```

Here `field_simp` closes the goals itself. When it leaves an equation without division, write `ring` after it. Without `hx`, `field_simp` cannot clear $x$, and it leaves the goal `x * (x + 1) / x = x + 1`.

## Linear combinations of hypotheses

From $x + y = 3$ and $x - y = 1$ you get $x = 2$: add the equations and divide by 2. The tactic `linear_combination` takes this combination and checks the rest with `ring`:

```lean
example (x y : ℝ) (h1 : x + y = 3) (h2 : x - y = 1) : x = 2 := by
  linear_combination (h1 + h2) / 2
```

Exactly, `linear_combination e` proves the goal $l = r$ when $e$ is a proof of $a = b$ and $l - r - (a - b) = 0$ holds by `ring`. The coefficients may be any expressions, not only numbers. From $xy = 1$ and $x = 2$ you get $y = 1/2$, with the coefficient $y$ on the second equation:

```lean
example (x y : ℝ) (h : x * y = 1) (hx : x = 2) : y = 1 / 2 := by
  linear_combination (h - y * hx) / 2
```

Here $(xy - 1) - y(x - 2) = 2y - 1$, and half of it is $y - 1/2$. With a wrong combination, `linear_combination` shows what `ring` could not close:

```text
example (x y : ℝ) (h1 : x + y = 3) (h2 : x - y = 1) : x = 2 := by
  linear_combination h1 + h2
error: ring failed, ring expressions not equal
x y : ℝ
h1 : x + y = 3
h2 : x - y = 1
⊢ 2 - x = 0
```

The rest is $x - 2 - (2x - 4) = 2 - x$, which is not $0$: the coefficient must be $1/2$. You find the coefficients by hand, as in the elimination of A1, Chapter 2, and `ring` checks them.

## Groups

The tactic `abel` proves equations in commutative additive groups, and `group` proves equations that follow from the axioms of a group:

```lean
example {G : Type*} [AddCommGroup G] (a b c : G) : a + b - (c + a) = b - c := by abel
example {G : Type*} [Group G] (a b : G) : a * b * b⁻¹ * a⁻¹ = 1 := by group
```

In a group that is not commutative, $a b a^{-1} b^{-1} = 1$ is false in general, and `group` leaves the goal `a * b * a ^ (-1) * b ^ (-1) = 1`. This is right: the goal is the commutator of A3, which is $1$ only when $a$ and $b$ commute.

::: check chk:auto-algebra
1. Does `ring` prove $(a + b)^2 = a^2 + 2ab + b^2$ in `ZMod 2`? Does it prove $(a + b)^2 = a^2 + b^2$ there, which is true?
2. Find the coefficients for `linear_combination` that prove $x = 1$ from $2x + y = 3$ and $x + y = 2$.
3. Why does `field_simp` need the hypothesis $x \ne 0$, and why can it not find it by itself in the goal?
:::
