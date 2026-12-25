package chains

import "fmt"

// An Aleph is the infinite cardinal with the index omega*Limit + Finite.
type Aleph struct{ Limit, Finite int }

// Next is the successor cardinal.
func (a Aleph) Next() Aleph { return Aleph{a.Limit, a.Finite + 1} }

// Less compares two cardinals.
func (a Aleph) Less(b Aleph) bool {
	return a.Limit < b.Limit || a.Limit == b.Limit && a.Finite < b.Finite
}

// String writes the index.
func (a Aleph) String() string {
	switch {
	case a.Limit == 0:
		return fmt.Sprintf("aleph_%d", a.Finite)
	case a.Finite == 0:
		return "aleph_" + omega(a.Limit)
	}
	return fmt.Sprintf("aleph_%s+%d", omega(a.Limit), a.Finite)
}

func omega(n int) string {
	if n == 1 {
		return "omega"
	}
	return fmt.Sprintf("omega*%d", n)
}

// A Gap says which cardinals an extension removes: those above aleph_Low and up to High. If High is not above
// aleph_Low, then no cardinal is removed.
type Gap struct {
	Low  int
	High Aleph
}

// Collapse is the gap of Fn(aleph_k, lambda, aleph_k) over a model of GCH, for lambda above aleph_k. The upper end is
// lambda^(<aleph_k). A cardinal of the form aleph_(omega*n) with n > 0 has cofinality omega, and the other ones here
// are regular.
func Collapse(k int, lambda Aleph) Gap {
	// region collapse
	singular := lambda.Limit > 0 && lambda.Finite == 0
	if singular && k > 0 { // cf(lambda) = omega < aleph_k
		return Gap{k, lambda.Next()}
	}
	return Gap{k, lambda}
	// endregion
}

// Name gives the name in M[G] of a cardinal mu of M, and false if mu is not a cardinal of M[G].
func (g Gap) Name(mu Aleph) (Aleph, bool) {
	// region name
	low := Aleph{0, g.Low}
	switch {
	case !low.Less(mu) || !low.Less(g.High):
		return mu, true
	case !g.High.Less(mu):
		return Aleph{}, false
	case mu.Limit == g.High.Limit: // the first cardinal above the gap is the successor of aleph_Low
		return Aleph{0, g.Low + mu.Finite - g.High.Finite}, true
	}
	return Aleph{mu.Limit - g.High.Limit, mu.Finite}, true
	// endregion
}
