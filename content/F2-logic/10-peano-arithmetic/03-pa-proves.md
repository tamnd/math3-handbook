---
title: What Peano arithmetic proves
---

With the induction schema, the laws of arithmetic that F1 proved by induction become theorems of $\mathsf{PA}$. We prove them in an arbitrary model $\mathfrak{M}$ of $\mathsf{PA}$ and then use completeness, as in @sec:pa-axioms. To apply $\mathrm{I}_\varphi$ we check $\varphi(0)$ and the step from $\varphi(x)$ to $\varphi(S(x))$, for fixed values of the parameters. We write $\mathsf{PA} \vdash \varphi$ for a formula $\varphi$ when $\mathsf{PA}$ derives its universal closure.

## The laws of addition and multiplication

::: proposition prop:pa-add-commutative (Laws of arithmetic in PA)
$\mathsf{PA}$ proves the following formulas:

1. $0 + x = x$ and $S(x) + y = S(x + y)$;
2. $x + y = y + x$ and $(x + y) + z = x + (y + z)$;
3. $x + z = y + z \to x = y$;
4. $x \cdot y = y \cdot x$, $(x \cdot y) \cdot z = x \cdot (y \cdot z)$ and $x \cdot (y + z) = x \cdot y + x \cdot z$.
:::

::: proof
We prove parts 1 and 2. @exr:pa-arith-laws asks for parts 3 and 4.

1. Let $\varphi(x)$ be $0 + x = x$. Then $\varphi(0)$ holds by Q4, and if $0 + x = x$ then $0 + S(x) = S(0 + x) = S(x)$ by Q5. So $\mathrm{I}_\varphi$ gives $\forall x \, \varphi(x)$. For the second law, fix $x$ and use induction on $y$ with the parameter $x$. For $y = 0$, $S(x) + 0 = S(x) = S(x + 0)$ by Q4. If $S(x) + y = S(x + y)$, then $S(x) + S(y) = S(S(x) + y) = S(S(x + y)) = S(x + S(y))$ by Q5 twice.
2. Fix $x$ and use induction on $y$. For $y = 0$, $x + 0 = x = 0 + x$ by Q4 and part 1. If $x + y = y + x$, then $x + S(y) = S(x + y) = S(y + x) = S(y) + x$ by Q5 and part 1. For associativity, fix $x$ and $y$ and use induction on $z$. For $z = 0$ both sides equal $x + y$. The step is $(x + y) + S(z) = S((x + y) + z) = S(x + (y + z)) = x + S(y + z) = x + (y + S(z))$, by Q5 three times.
:::

The proof of commutativity uses induction for the formula $x + y = y + x$ with the parameter $x$. The model of @prop:pa-q-not-commutative satisfies $\mathsf{Q}$ but not this induction axiom.

## The order

::: proposition prop:pa-order (Order laws in PA)
$\mathsf{PA}$ proves the following formulas:

1. $\neg (x < x)$, and $(x < y \wedge y < z) \to x < z$;
2. $x < y \vee x = y \vee y < x$;
3. $x < S(y) \leftrightarrow x \leq y$;
4. $0 \leq x$;
5. $x < y \to x + z < y + z$, and $(x < y \wedge z \neq 0) \to x \cdot z < y \cdot z$.
:::

::: proof
Part 3 was proved from $\mathsf{Q}$ in @prop:pa-numerals. Part 4 follows from Q3, since $0 + S(y) = S(y)$ by @prop:pa-add-commutative.

For part 1: by Q8, $x < x$ means $x + S(z) = x$ for some $z$. We show $\forall z \, (x + S(z) \neq x)$ by induction on $x$. For $x = 0$, $0 + S(z) = S(z) \neq 0$ by Q1. If $S(x) + S(z) = S(x)$, then $S(x + S(z)) = S(x)$ by part 1 of @prop:pa-add-commutative, so $x + S(z) = x$ by Q2. For transitivity, if $x + S(u) = y$ and $y + S(v) = z$, then $z = x + (S(u) + S(v)) = x + S(S(u) + v)$, so $x < z$.

For part 2 we use induction on $x$ for the formula $\forall y \, (x < y \vee x = y \vee y < x)$. For $x = 0$, part 4 gives $0 = y$ or $0 < y$. Assume the claim for $x$, and let $y$ be given. If $y \leq x$, then $y < S(x)$ by part 3. If $x < y$, then $x + S(z) = y$ for some $z$. If $z = 0$, then $y = S(x)$. If $z = S(w)$, then $y = S(x + S(w)) = S(x) + S(w)$, so $S(x) < y$.

Part 5 is @exr:pa-arith-laws.
:::

So in each model of $\mathsf{PA}$ the relation $<$ is a linear order with least element $0$. By part 3 no element lies strictly between $x$ and $S(x)$, so the order is *discrete*.

## The least number principle

The well-ordering principle of F1 says that each nonempty set of natural numbers has a least element. In $\mathsf{PA}$ this becomes a schema, one sentence for each formula.

::: proposition prop:pa-least-number (Least number principle)
For each formula $\varphi(x, \bar{y})$ of $\mathcal{L}_A$,
$$ \mathsf{PA} \vdash \exists x \, \varphi(x, \bar{y}) \to \exists x \, \bigl( \varphi(x, \bar{y}) \wedge \forall z \, (z < x \to \neg \varphi(z, \bar{y})) \bigr) . $$
:::

::: proof
Fix values of $\bar{y}$ in a model $\mathfrak{M}$ of $\mathsf{PA}$, and assume that no element $x$ is a least element with $\varphi$. Let $\psi(x)$ be $\forall z \, (z < x \to \neg \varphi(z))$, with the parameters $\bar{y}$. Then $\psi(0)$ holds by part 3 of @prop:pa-numerals. Assume $\psi(x)$. If $z < S(x)$, then $z < x$ or $z = x$ by part 3 of @prop:pa-order. In the first case $\neg \varphi(z)$ by $\psi(x)$. In the second case, $\varphi(x)$ would make $x$ a least element with $\varphi$, so $\neg \varphi(x)$. So $\psi(S(x))$ holds, and $\mathrm{I}_\psi$ gives $\forall x \, \psi(x)$. Now each $x$ satisfies $x < S(x)$ and $\psi(S(x))$, so $\neg \varphi(x)$. Hence $\neg \exists x \, \varphi(x)$.
:::

## Division with remainder

::: proposition prop:pa-division (Division with remainder in PA)
$\mathsf{PA} \vdash y \neq 0 \to \exists q \, \exists r \, (r < y \wedge x = y \cdot q + r)$, and the pair $q, r$ is unique. In particular, $\mathsf{PA}$ proves that each $x$ is even or odd and not both:
$$ \mathsf{PA} \vdash \exists q \, (x = q + q \vee x = S(q + q)) . $$
:::

::: proof
Fix $y \neq 0$ and use induction on $x$. For $x = 0$, take $q = 0$ and $r = 0$: then $0 < y$ by part 4 of @prop:pa-order, and $y \cdot 0 + 0 = 0$. Assume $x = y \cdot q + r$ with $r < y$. Then $S(x) = y \cdot q + S(r)$ by Q5. From $r < y$ we get $S(r) \leq y$: otherwise $y < S(r)$ by part 2 of @prop:pa-order, so $y \leq r$ by part 3, against $r < y$ and part 1. If $S(r) < y$, the pair $q, S(r)$ works. If $S(r) = y$, then $S(x) = y \cdot q + y = y \cdot S(q) + 0$ by Q7 and Q4, and the pair $S(q), 0$ works.

For uniqueness, let $y \cdot q + r = y \cdot q' + r'$ with $r, r' < y$, and assume $q < q'$, so $q' = q + S(k)$ for some $k$. Then $y \cdot q' + r' = y \cdot q + y \cdot S(k) + r'$, and $y \cdot S(k) \geq y > r$. With part 5 of @prop:pa-order this gives $y \cdot q' + r' > y \cdot q + r$, a contradiction. So $q = q'$, and then $r = r'$ by part 3 of @prop:pa-add-commutative. The last claim is the case $y = \bar{2}$, since $\bar{2} \cdot q = q + q$.
:::

## Bounded quantifiers

Some formulas can be checked by a finite search. If $x$ does not occur in the term $t$, we write
$$ \forall x < t \; \varphi \quad \text{for} \quad \forall x \, (x < t \to \varphi), \qquad \exists x < t \; \varphi \quad \text{for} \quad \exists x \, (x < t \wedge \varphi) . $$
These are the *bounded quantifiers*.

::: definition def:pa-delta-zero (Bounded formula)
The **bounded formulas**, or $\Delta_0$ formulas, of $\mathcal{L}_A$ form the least set of formulas that contains the atomic formulas and is closed under the connectives and under the bounded quantifiers $\forall x < t$ and $\exists x < t$.
:::

::: lean def:pa-delta-zero
:::

The formula $\exists z < S(y) \; (x \cdot z = y)$ says that $x$ divides $y$. The formula
$$ \bar{1} < x \wedge \forall y < x \; \forall z < x \; \neg (y \cdot z = x) $$
says that $x$ is prime. The formula $\exists y \, (y + y = x)$ is not bounded, but it is equivalent in $\mathfrak{N}$ to the bounded formula $\exists y < S(x) \; (y + y = x)$.

::: proposition prop:pa-delta-zero-absolute (Bounded formulas are decided by Q)
Let $\varphi(x_1, \dots, x_k)$ be a bounded formula and $n_1, \dots, n_k \in \mathbb{N}$. If $\mathfrak{N} \models \varphi[n_1, \dots, n_k]$, then $\mathsf{Q} \vdash \varphi(\bar{n}_1, \dots, \bar{n}_k)$. Otherwise $\mathsf{Q} \vdash \neg \varphi(\bar{n}_1, \dots, \bar{n}_k)$.
:::

::: proof
Let $\mathfrak{M} \models \mathsf{Q}$. We show by induction on $\varphi$ that $\mathfrak{M} \models \varphi(\bar{n}_1, \dots, \bar{n}_k)$ if and only if $\mathfrak{N} \models \varphi[n_1, \dots, n_k]$. Then completeness gives the claim. Let $t$ be a term with variables among $x_1, \dots, x_k$, and let $m$ be its value in $\mathfrak{N}$ at $n_1, \dots, n_k$. By part 1 of @prop:pa-numerals and induction on $t$, $\mathsf{Q} \vdash t(\bar{n}_1, \dots, \bar{n}_k) = \bar{m}$. So an atomic formula $t = u$ or $t < u$ compares two numerals in $\mathfrak{M}$, and parts 2 and 4 of @prop:pa-numerals show that $\mathfrak{M}$ gives the same answer as $\mathfrak{N}$. The steps for the connectives are direct.

Let $\varphi$ be $\forall x < t \; \psi$, and let $m$ be the value of $t$ as above. By part 3 of @prop:pa-numerals, the elements of $\mathfrak{M}$ below $\bar{m}$ are exactly the values of $\bar{0}, \dots, \overline{m - 1}$. So $\mathfrak{M} \models \varphi(\bar{n}_1, \dots, \bar{n}_k)$ if and only if $\mathfrak{M} \models \psi(\bar{j}, \bar{n}_1, \dots, \bar{n}_k)$ for each $j < m$. By the induction hypothesis, this holds if and only if $\mathfrak{N} \models \psi[j, n_1, \dots, n_k]$ for each $j < m$, that is, if and only if $\mathfrak{N} \models \varphi[n_1, \dots, n_k]$. The case $\exists x < t \; \psi$ is the same with "some $j < m$".
:::

A formula $\exists x \, \varphi$ with $\varphi$ bounded is called a $\Sigma_1$ formula. If a $\Sigma_1$ sentence $\exists x \, \varphi(x)$ is true in $\mathfrak{N}$, then $\mathfrak{N} \models \varphi[n]$ for some $n$. So $\mathsf{Q} \vdash \varphi(\bar{n})$ by @prop:pa-delta-zero-absolute, and $\mathsf{Q} \vdash \exists x \, \varphi(x)$. Each true $\Sigma_1$ sentence is a theorem of $\mathsf{Q}$. Chapter 11 uses this fact.

The proof gives an algorithm. Each bounded quantifier ranges over finitely many numbers, so its truth value is found by trying them.

::: algorithm alg:pa-delta-zero (Truth of a bounded formula)
Input: a bounded formula $\varphi$ and numbers for its free variables. Output: whether $\mathfrak{N} \models \varphi$ at these numbers.

1. if $\varphi$ is atomic, compute the values of its two terms in $\mathbb{N}$ and compare them
2. if $\varphi$ is $\neg \varphi_1$ or $(\varphi_1 \circ \varphi_2)$, decide the parts and combine the answers
3. if $\varphi$ is $\forall x < t \; \psi$ or $\exists x < t \; \psi$, compute the value $m$ of $t$, and decide $\psi$ with $x = 0, 1, \dots, m - 1$ in turn; stop at the first $x$ that decides the answer
:::

The function `Sat` of examples/F2/arith carries out the algorithm. Its step 3 reads:

```go file=examples/F2/arith/delta0.go region=bounded
t, body, ok := bound(f)
if !ok {
    return false, fmt.Errorf("arith: the quantifier %s%s is not bounded", map[fol.Kind]string{fol.All: "∀", fol.Ex: "∃"}[f.Kind], f.Var)
}
n := Value(t, s) // the bound, computed before x changes
old, had := s[f.Var]
defer func() {
    if had {
        s[f.Var] = old
    } else {
        delete(s, f.Var)
    }
}()
for a := uint64(0); a < n; a++ {
    s[f.Var] = a
    v, err := Sat(body, s)
    if err != nil {
        return false, err
    }
    if v == (f.Kind == fol.Ex) { // a witness for ∃, or a counterexample for ∀
        return v, nil
    }
}
return f.Kind == fol.All, nil
```

The tests check `Sat` against direct computation, for the formulas for "even", "prime" and "a square" and for one formula with four nested bounded quantifiers. A formula with an unbounded quantifier is refused, since no finite search decides it in general.

::: check chk:pa-proves
1. Which induction axiom proves $0 + x = x$ in part 1 of @prop:pa-add-commutative? Name its formula and its parameters.
2. Write a bounded formula that says "$x$ is a power of $2$", that is, each divisor of $x$ other than $1$ is even, and $x \neq 0$.
3. Is $\forall x \, \exists y < S(x) \; (x = y + y \vee x = S(y + y))$ a bounded formula? Is it true in $\mathfrak{N}$? Does $\mathsf{PA}$ prove it?
:::
