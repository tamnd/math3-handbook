---
title: Computing with names
---

For the three conditions of Section 5.1 you found all values by hand. A program does the same for each finite poset and each finite name. It can also test the forcing theorem: it computes "$p$ forces $\varphi$" in two ways and compares. The programs are in `examples/F9/names`. The function `NewPoset` builds posets that are trees. For another poset, fill the field `Below` yourself.

## Which model is this?

Let $\mathbb{P}$ be a finite poset with antisymmetric order, given as a hereditarily finite set, and let $M$ be any countable transitive model of ZFC. Then $\mathbb{P} \in M$, and every subset of $\mathbb{P}$ is in $M$. So a filter is generic over $M$ if and only if it meets *all* dense subsets of $\mathbb{P}$. Such a filter $G$ is in $M$, and $M[G] = M$ by part 4 of @thm:fnam-extension.

A dense set contains each minimal condition $m$, since $m$ is the only extension of $m$. And the set of the minimal conditions is dense. So a generic filter $G$ contains a minimal condition $m$. Each $p \in G$ has a common extension with $m$, and this is $m$. So the generic filters are the sets $\{p : m \le p\}$ for the minimal conditions $m$. The program lists them.

The names in the program are finite: a finite list of entries, whose names are finite again. Their values are hereditarily finite sets. The statements are bounded formulas, so they are true in $M[G]$ if and only if they are true in $\mathbf{V}$. So the program does not work with a small copy of forcing. It computes the forcing relation of this chapter, for finite posets, finite names and bounded formulas. What it cannot show is a filter that is not in $M$.

## Values

A value is stored as its Ackermann code (@thm:zfc-ackermann). The code of $\emptyset$ is $0$, and the bit with the number $y$ of the code of $x$ is $1$ if the set with the code $y$ is an element of $x$. The sets $0, 1, 2$ have the codes $0, 1, 3$.

::: algorithm alg:fnam-evaluate (The value of a name)
Input: a finite name $\tau$ and a filter $G$. Output: the code of $\tau_G$.

1. Set $v = 0$.
2. For each entry $(\sigma, p) \in \tau$ with $p \in G$:
   1. compute the code $y$ of $\sigma_G$ with this algorithm;
   2. set the bit $y$ of $v$ to $1$.
3. Give out $v$.
:::

The recursion ends, since $\sigma$ has a smaller level than $\tau$. If two entries give the same $y$, then the bit is set twice, and the value has the element once. In the program `t` is the name, and the filter is a number whose bits are the conditions in it.

```go file=examples/F9/names/names.go region=evaluate
value := uint64(0)
for _, e := range t {
    if filter>>e.Cond&1 == 1 {
        value |= 1 << e.Name.Value(filter)
    }
}
return value
```

For the 8 names of Section 5.1 the program gives the table there. For the name $\rho$ of @ex:fnam-level-two it gives the code $3$ for both filters, which is the set $2$. A code has 64 bits here, so the level of a name can be at most $4$. The set of all 16 sets of $V_4$ has the code $2^{16} - 1$, and one level more needs $2^{16}$ bits.

## The forcing relation for bounded formulas

Clause 5 of @def:fnam-star speaks about all names, and there are infinitely many. For a bounded quantifier only the names in one domain matter.

::: proposition prop:fnam-bounded (Bounded quantifiers)
Let $\tau \in M^{\mathbb{P}}$, let $\varphi(x)$ be a statement of the forcing language with a free variable $x$, and let $p \in \mathbb{P}$.

1. $p \Vdash \forall x \in \tau\ \varphi(x)$ if and only if $q \Vdash \varphi(\sigma)$ for each entry $(\sigma, r) \in \tau$ and each $q$ with $q \le p$ and $q \le r$.
2. $p \Vdash \exists x \in \tau\ \varphi(x)$ if and only if the set of the $q \le p$ with the following property is dense below $p$: there is an entry $(\sigma, r) \in \tau$ with $q \le r$ and $q \Vdash \varphi(\sigma)$.
:::

::: proof
*Part 1.* Let $p$ force the statement, and let $(\sigma, r) \in \tau$ and $q \le p, r$. Then $q \Vdash \sigma \in \tau$ and $q \Vdash \forall x \in \tau\ \varphi(x)$, so $q \Vdash \varphi(\sigma)$. For the converse let $G$ be generic with $p \in G$, and let $x \in \tau_G$. Then $x = \sigma_G$ for an entry $(\sigma, r) \in \tau$ with $r \in G$. A common extension $q \in G$ of $p$ and $r$ forces $\varphi(\sigma)$. So $\varphi(x)$ is true in $M[G]$.

*Part 2.* The statement is $\neg \forall x \in \tau\ \neg \varphi(x)$. By rule 2 of @cor:fnam-rules it is forced by $p$ if and only if no $s \le p$ forces $\forall x \in \tau\ \neg \varphi(x)$. By part 1 this says: for each $s \le p$ there are an entry $(\sigma, r)$ and $q' \le s, r$ such that $q'$ does not force $\neg \varphi(\sigma)$. Then some $q \le q'$ forces $\varphi(\sigma)$. So the set is dense below $p$. If the set is dense below $p$, then we can take $q' = q$.
:::

So for a finite poset, finite names and a bounded formula, each clause asks finitely many questions, and the relation can be computed.

::: algorithm alg:fnam-force (The forcing relation without a filter)
Input: a condition $p$ and a bounded statement with finite names. Output: yes if $p$ forces it, and no if not. The letters $q$ and $s$ stand for conditions.

1. For $\sigma = \tau$: answer yes if for all $q \le p$ and all $\pi$ in the two domains, $q$ forces $\pi \in \sigma$ exactly when $q$ forces $\pi \in \tau$.
2. For $\pi \in \tau$: answer yes if each $s \le p$ has a $q \le s$ and an entry $(\sigma, r) \in \tau$ with $q \le r$ such that $q$ forces $\pi = \sigma$.
3. For $\neg \varphi$: answer yes if no $q \le p$ forces $\varphi$.
4. For $\varphi \wedge \psi$: answer yes if $p$ forces both.
5. For $\forall x \in \tau\ \varphi(x)$: use part 1 of @prop:fnam-bounded.
:::

The program has the same five cases. Its functions `each`, `dense`, `all` and `some` say "for each $q \le p$", "dense below $p$", "for each entry" and "for some entry".

```go file=examples/F9/names/force.go region=force
switch f := f.(type) {
case Eq:
    same := func(q int, x Name) bool { return P.Forces(q, In{x, f.A}) == P.Forces(q, In{x, f.B}) }
    return P.each(p, func(q int) bool {
        return all(f.A, func(e Entry) bool { return same(q, e.Name) }) &&
            all(f.B, func(e Entry) bool { return same(q, e.Name) })
    })
case In:
    return P.dense(p, func(q int) bool {
        return some(f.B, func(e Entry) bool { return P.Le(q, e.Cond) && P.Forces(q, Eq{f.A, e.Name}) })
    })
case Not:
    return P.each(p, func(q int) bool { return !P.Forces(q, f.F) })
case And:
    return P.Forces(p, f.F) && P.Forces(p, f.G)
case All:
    return P.each(p, func(q int) bool {
        return all(f.T, func(e Entry) bool { return !P.Le(q, e.Cond) || P.Forces(q, f.Body(e.Name)) })
    })
}
```

## A test of the forcing theorem

Take the poset with the five conditions $\mathbb{1}, a, b, a_1, a_2$. Here $a$ and $b$ are incompatible and lie below $\mathbb{1}$, and $a_1$ and $a_2$ are incompatible and lie below $a$. There are three generic filters: $\{\mathbb{1}, a, a_1\}$, $\{\mathbb{1}, a, a_2\}$ and $\{\mathbb{1}, b\}$. Let $\tau = \{(\emptyset, a_1), (\check{1}, b)\}$. The program finds these answers.

| statement | conditions that force it |
|---|---|
| $\tau = \check{0}$ | $a_2$ |
| $\check{0} \in \tau$ | $a_1$ |
| $\check{1} \in \tau$ | $b$ |
| $\neg\, \tau = \check{0}$ | $b$, $a_1$ |
| $\tau = \check{0} \vee \check{0} \in \tau$ | $a$, $a_1$, $a_2$ |
| $\exists x \in \tau\ (x = \check{0})$ | $a_1$ |
| $\forall x \in \tau\ (x = \check{0})$ | $a$, $a_1$, $a_2$ |

In the fifth row $a$ forces the disjunction and neither part. The set in each row is a Boolean value: with a condition it contains all stronger ones, and it contains $a$ if it contains $a_1$ and $a_2$.

The second way to compute uses the definition: $p$ forces $\varphi$ if $\varphi$ is true for the values of the names, for each generic filter that contains $p$. A test compares the two ways for a list of 3237 bounded statements about 8 names and for all five conditions. They always agree, as the forcing theorem says.

This is a check of the program and no proof of the theorem. For a finite poset both ways end. For $\operatorname{Fn}(\omega, 2)$ the second way speaks about uncountably many filters, and only the first way can be read in $M$. That is what Sections 5.4 and 5.5 are for.

::: check chk:fnam-computing
1. Which code has the value of $\{(\check{1}, \mathbb{1}), (\check{2}, \mathbb{1})\}$?
2. In the table, find the conditions that force $\tau = \check{1}$.
3. Why does the program not need the set of all dense subsets of $\mathbb{P}$?
:::
