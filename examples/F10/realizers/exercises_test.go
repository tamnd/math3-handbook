package realizers

import "testing"

// Exercise skk: s k c a = a when c a has a value, for c = k, s, k k.
func TestExerciseSKC(t *testing.T) {
	ff := norm(t, False)
	for _, c := range []*Term{K, S, Ap(K, K)} {
		for _, a := range []*Term{K, S, ff, Numeral(2)} {
			if v := app(t, Ap(S, K, c), a); !Equal(v, norm(t, a)) {
				t.Errorf("s k %v %v = %v", c, a, v)
			}
		}
	}
}

// Exercise and-swap: the two swaps of conjunction and disjunction.
func TestExerciseSwaps(t *testing.T) {
	orSwap := Lam(Case(Ap(Fst, u), Ap(Pair, False, Ap(Snd, u)), Ap(Pair, True, Ap(Snd, u))), "u")
	for _, a := range []*Term{K, S, Numeral(1)} {
		if v := app(t, orSwap, Ap(Pair, True, a)); !Equal(v, app(t, Pair, False, a)) {
			t.Errorf("or-swap of left %v = %v", a, v)
		}
		if v := app(t, orSwap, Ap(Pair, False, a)); !Equal(v, app(t, Pair, True, a)) {
			t.Errorf("or-swap of right %v = %v", a, v)
		}
		if v := app(t, Swap, Ap(Pair, a, K)); !Equal(v, app(t, Pair, K, a)) {
			t.Errorf("and-swap of %v = %v", a, v)
		}
	}
}

// Exercise induction: trackers of addition and multiplication on pairs.
func TestExerciseInduction(t *testing.T) {
	add := el(Lam(Ap(Rec, Ap(Fst, u), Lam(Ap(Succ, Var("b")), "m", "b"), Ap(Snd, u)), "u"))
	mul := el(Lam(Ap(Rec, Numeral(0), Lam(Ap(add, Ap(Pair, Var("c"), Ap(Fst, u))), "m", "c"), Ap(Snd, u)), "u"))
	for a := 0; a < 4; a++ {
		for b := 0; b < 4; b++ {
			if v := app(t, add, Ap(Pair, Numeral(a), Numeral(b))); !Equal(v, Numeral(a+b)) {
				t.Errorf("add %d %d = %v", a, b, v)
			}
			if v := app(t, mul, Ap(Pair, Numeral(a), Numeral(b))); !Equal(v, Numeral(a*b)) {
				t.Errorf("mul %d %d = %v", a, b, v)
			}
		}
	}
}

// Exercise markov: mu = z (<h d n> case(p0 (d n), p n (p1 (d n)), h d (succ n))).
// The decider d gives p tt k at odd n and p ff k at even n, so mu d n stops
// at the least odd m >= n. The Go name of d is dd, since Case binds d.
func TestExerciseMarkov(t *testing.T) {
	d := el(Lam(Ap(Pair, Case(Ap(Fst, Ap(Snd, Ap(Parity, x))), False, True), K), "x"))
	dn := Ap(Var("dd"), Var("n"))
	mu := el(Ap(Fix, Lam(Case(Ap(Fst, dn), Ap(Pair, Var("n"), Ap(Snd, dn)),
		Ap(Var("h"), Var("dd"), Ap(Succ, Var("n")))), "h", "dd", "n")))
	for start := 0; start < 5; start++ {
		want := start | 1
		v := app(t, mu, d, Numeral(start))
		if !Equal(v, app(t, Pair, Numeral(want), K)) {
			t.Errorf("mu d %d = %v, want p %d k", start, v, want)
		}
	}
}
