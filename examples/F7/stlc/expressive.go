package stlc

import "github.com/tamnd/math3-handbook/examples/F7/ulc"

// Church is the untyped Church numeral n: λf.λx.f(f(...(fx))).
func Church(n int) *ulc.Term {
	body := ulc.V(0)
	for k := 0; k < n; k++ {
		body = ulc.A(ulc.V(1), body)
	}
	return ulc.LN("f", ulc.LN("x", body))
}

// ReadNumeral gives n if m is the Church numeral n, and false otherwise.
func ReadNumeral(m *ulc.Term) (int, bool) {
	if m.Kind != ulc.Lam || m.Body.Kind != ulc.Lam {
		return 0, false
	}
	n, b := 0, m.Body.Body
	for b.Kind == ulc.App && b.Fun.Kind == ulc.Var && b.Fun.Index == 1 {
		n, b = n+1, b.Arg
	}
	if b.Kind != ulc.Var || b.Index != 0 {
		return 0, false
	}
	return n, true
}

// region stlc-value
// Value applies the closed term m to the numerals of args, normalizes the
// result in normal order, and reads the normal form as a numeral. It gives
// false if there is no normal form within limit steps or the normal form is
// not a numeral.
func Value(m *ulc.Term, limit int, args ...int) (int, bool) {
	for _, a := range args {
		m = ulc.A(m, Church(a))
	}
	ts, ok := ulc.Reduce(ulc.NormalOrder, m, limit)
	if !ok {
		return 0, false
	}
	return ReadNumeral(ts[len(ts)-1])
}

// endregion
