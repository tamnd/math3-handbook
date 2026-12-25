package logarithms

import "math/big"

// Form returns a log 2 - b log 3.
func Form(a, b int64) Iv {
	return ln2.Times(big.NewInt(a)).Sub(Int(3).Log().Times(big.NewInt(b)))
}

// Pair is a solution (a, b) of 0 < |2^a - 3^b| < 100 with a, b >= 0.
type Pair struct{ A, B int64 }

// NearPowers lists the pairs a, b >= 0 with b <= b0 and 0 < |2^a - 3^b| < 100.
func NearPowers(b0 int64) []Pair {
	var out []Pair
	hundred, p3 := big.NewInt(100), big.NewInt(1)
	for b := int64(0); b <= b0; b++ {
		// 2^a < 3^b + 100 < 2^(a + 1) for the largest candidate a.
		top := int64(new(big.Int).Add(p3, hundred).BitLen())
		for a := max(0, top-8); a <= top; a++ {
			x := new(big.Int).Lsh(big.NewInt(1), uint(a))
			if x.Sub(x, p3).Abs(x); x.Sign() > 0 && x.Cmp(hundred) < 0 {
				out = append(out, Pair{a, b})
			}
		}
		p3.Mul(p3, big.NewInt(3))
	}
	return out
}

// TwoLogs returns the exponent c with |a log 2 - b log 3| >= e^(-c) from the
// theorem of Laurent, Mignotte and Nesterenko, for positive a and b.
func TwoLogs(a, b int64) Iv {
	l3 := Int(3).Log()
	x := Int(b).Add(Int(a).Div(l3)).Log().Add(Frac(14, 100))
	if x.Less(Int(21)) {
		x = Int(21)
	}
	return Frac(2434, 100).Mul(l3).Mul(x).Mul(x)
}
