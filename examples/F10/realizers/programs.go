package realizers

// region programs
var (
	x, y, z, u = Var("x"), Var("y"), Var("z"), Var("u")

	// I is the identity s k k.
	I = Ap(S, K, K)
	// True and False are the truth values tt = k and ff = k i.
	True  = K
	False = Ap(K, I)
	// Pair is p = <x y z> z x y, with the parts Fst = <u> u k and
	// Snd = <u> u ff.
	Pair = Lam(Ap(z, x, y), "x", "y", "z")
	Fst  = Lam(Ap(u, K), "u")
	Snd  = Lam(Ap(u, False), "u")
	// Swap = <u> p (p1 u) (p0 u) exchanges the parts of a pair.
	Swap = Lam(Ap(Pair, Ap(Snd, u), Ap(Fst, u)), "u")
)

// el returns the normal form of a closed term, the element that it names.
func el(t *Term) *Term {
	v, ok := Normal(t)
	if !ok {
		panic("realizers: no normal form for " + t.String())
	}
	return v
}

// Case is b (<d>e1) (<d>e2) k. For b = tt it has the value of e1 and for
// b = ff the value of e2, and it never computes the other branch. The
// variable d must not occur in e1 or e2.
func Case(b, e1, e2 *Term) *Term {
	return Ap(b, Abstract("d", e1), Abstract("d", e2), K)
}

// Numeral returns the Curry numeral of n in normal form: 0 is i, and
// n+1 is p ff n.
func Numeral(n int) *Term {
	t := I
	for ; n > 0; n-- {
		t = Ap(Pair, False, t)
	}
	v, _ := Normal(t)
	return v
}

// Zero tests a numeral for 0, and Pred gives its predecessor.
var Zero, Pred = Fst, Snd

// Succ is <x> p ff x.
var Succ = Lam(Ap(Pair, False, x), "x")

// w = <x f a> f (x x f) a, and Fix = w w. Then Fix f has a value, and
// Fix f a has the value of f (Fix f) a.
var w = Lam(Ap(Var("f"), Ap(x, x, Var("f")), Var("a")), "x", "f", "a")

// Fix is the fixed point element z of the text.
var Fix = el(Ap(w, w))

// Rec is the recursion element: Rec a f 0 = a and
// Rec a f (n+1) = f n (Rec a f n).
var Rec = el(Ap(Fix, Lam(Case(Ap(Zero, Var("n")), Var("a"),
	Ap(Var("f"), Ap(Pred, Var("n")),
		Ap(Var("h"), Var("a"), Var("f"), Ap(Pred, Var("n"))))),
	"h", "a", "f", "n")))

// endregion programs

// region parity
// Parity realizes "each n is even or odd": Parity n is p m (p tt k) with
// n = 2m, or p m (p ff k) with n = 2m + 1. The step reads the answer y for
// n and uses its tag p0 (p1 y) to choose the answer for n + 1.
var Parity = el(Ap(Rec, Ap(Pair, Numeral(0), Ap(Pair, True, K)),
	Lam(Ap(Fst, Ap(Snd, y),
		Ap(Pair, Ap(Fst, y), Ap(Pair, False, K)),
		Ap(Pair, Ap(Succ, Ap(Fst, y)), Ap(Pair, True, K))),
		"x", "y")))

// endregion parity

// region diagonal
// SelfApply returns d d. If d decided the predicate "a a = ff", then d d
// would be tt exactly when d d is ff; Refutes shows that this fails at d.
func SelfApply(d *Term) (*Term, bool) { return App(d, d) }

// Refutes reports why d is not a decider: d d has no value, or d d is
// neither tt nor ff, or d d is tt (then d d = ff is false), or d d is ff
// (then d d = ff is true but d d is not tt).
func Refutes(d *Term) string {
	v, ok := SelfApply(d)
	tt, _ := Normal(True)
	ff, _ := Normal(False)
	switch {
	case !ok:
		return "d d has no value"
	case Equal(v, tt):
		return "d d = tt, but d d = ff is false"
	case Equal(v, ff):
		return "d d = ff, but d d is not tt"
	}
	return "d d is neither tt nor ff"
}

// endregion diagonal
