package extract

// region minimum

// Minimum is the proof that f has a smallest value, after the negative
// translation: from h, "no n is the place of a smallest value", falsity
// follows. The induction shows that no value of f is at most m.
func Minimum(f *Term) *Deriv {
	n, k, m := newVar("n", Nat), newVar("k", Nat), newVar("m", Nat)
	fn, fk := Ap(f, n), Ap(f, k)
	least := Forall(k, LessEq(fn, fk))
	noMinimum := Forall(n, Not(least))
	h := Assume("h", noMinimum)
	claim := Forall(n, Not(LessEq(fn, m)))

	zero := Gen(n, Suppose("a", LessEq(fn, O), Use(At(h, n), Gen(k,
		Use(ByFact(Then(LessEq(fn, O), LessEq(fn, fk))), Assume("a", LessEq(fn, O)))))))
	step := Gen(n, Suppose("a", LessEq(fn, S(m)), Use(At(h, n), Gen(k,
		Use(ByFact(Then(LessEq(fn, S(m)), Then(Not(LessEq(fk, m)), LessEq(fn, fk)))),
			Assume("a", LessEq(fn, S(m))), At(Assume("ih", claim), k))))))
	all := Induct(claim, m, zero, "ih", step, Ap(f, O))
	return Suppose("h", noMinimum,
		Use(At(all, O), ByFact(LessEq(Ap(f, O), Ap(f, O)))))
}

// NoDescent is the first proof of Section 7.1: a place n of the smallest
// value satisfies f(n) <= f(n + 1).
func NoDescent(f *Term) *Deriv {
	i, n, k := newVar("i", Nat), newVar("n", Nat), newVar("k", Nat)
	good := func(t *Term) *Formula { return LessEq(Ap(f, t), Ap(f, S(t))) }
	least := Forall(k, LessEq(Ap(f, n), Ap(f, k)))
	noPlace := Forall(i, Not(good(i)))
	return Suppose("g", noPlace, Use(Minimum(f), Gen(n, Suppose("b", least,
		Use(At(Assume("g", noPlace), n), At(Assume("b", least), S(n)))))))
}

// endregion

// EvenOdd is the proof of "each x is even or odd" by induction.
func EvenOdd() *Deriv {
	x, y, t := newVar("x", Nat), newVar("y", Nat), newVar("t", Nat)
	twice := func(a *Term) *Term { return Mul(Num(2), a) }
	even := func(a *Term) *Formula { return Exists(y, Equal(a, twice(y))) }
	odd := func(a *Term) *Formula { return Exists(y, Equal(a, S(twice(y)))) }
	claim := Disj(even(x), odd(x))
	zero := Left(Witness(even(O), O, ByFact(Equal(O, twice(O)))), odd(O))
	fromEven := Right(even(S(x)), Take(Assume("e", even(x)), y, "c", Witness(odd(S(x)), y,
		Use(ByFact(Then(Equal(x, twice(y)), Equal(S(x), S(twice(y))))), Assume("c", Equal(x, twice(y)))))))
	fromOdd := Left(Take(Assume("o", odd(x)), y, "c", Witness(even(S(x)), S(y),
		Use(ByFact(Then(Equal(x, S(twice(y))), Equal(S(x), twice(S(y))))), Assume("c", Equal(x, S(twice(y))))))), odd(S(x)))
	step := Either(Assume("ih", claim), "e", fromEven, "o", fromOdd)
	return Gen(t, Induct(claim, x, zero, "ih", step, t))
}

// region division

// Division proves: for all x there are q and r with x = q(b + 1) + r and
// r <= b. In the step, r = b starts a new multiple of b + 1.
func Division(b *Term) *Deriv {
	x, q, r, t := newVar("x", Nat), newVar("q", Nat), newVar("r", Nat), newVar("t", Nat)
	body := func(x, q, r *Term) *Formula {
		return Conj(Equal(x, Add(Mul(q, S(b)), r)), LessEq(r, b))
	}
	inner := func(x, q *Term) *Formula { return Exists(r, body(x, q, r)) }
	claim := func(x *Term) *Formula { return Exists(q, inner(x, q)) }
	pair := func(x, q, r *Term, d *Deriv) *Deriv {
		return Witness(claim(x), q, Witness(inner(x, q), r, d))
	}
	zero := pair(O, O, O, ByFact(body(O, O, O)))
	full := Equal(r, b)
	c := Assume("c", body(x, q, r))
	next := pair(S(x), S(q), O,
		Use(ByFact(Then(body(x, q, r), Then(full, body(S(x), S(q), O)))), c, Assume("y", full)))
	same := pair(S(x), q, S(r),
		Use(ByFact(Then(body(x, q, r), Then(Not(full), body(S(x), q, S(r))))), c, Assume("n", Not(full))))
	step := Take(Assume("ih", claim(x)), q, "i", Take(Assume("i", inner(x, q)), r, "c",
		Either(ByCases(full), "y", next, "n", same)))
	return Gen(t, Induct(claim(x), x, zero, "ih", step, t))
}

// endregion

// region walk

// Walk is the program of Section 7.1. It begins at 0 and goes from i to K(i)
// as long as the value of f falls.
func Walk(f, K func(int) int) int {
	i := 0
	for f(K(i)) < f(i) {
		i = K(i)
	}
	return i
}

// endregion
