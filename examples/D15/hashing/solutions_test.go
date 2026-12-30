package hashing

import (
	"math"
	"testing"
)

// TestSolutions checks the numbers in the solutions of the exercises and in Section 3.7.
func TestSolutions(t *testing.T) {
	// exr:hash-bloom-small: m = 16, k = 3, n = 4
	e, c, a := F(RateExact(16, 4, 3)), RateClassic(16, 4, 3), RateApprox(16, 4, 3)
	t.Logf("m=16 n=4 k=3: exact %.6f classical %.6f approximation %.6f", e, c, a)
	near(t, "classical m=16", c, 0.1566, 5e-5)
	near(t, "approx m=16", a, 0.1469, 5e-5)
	near(t, "exact m=16", e, 0.1650, 5e-5)
	// exr:hash-bloom-exact: small cases of the exact law
	wantRat(t, "m=2 n=1 k=2", RateExact(2, 1, 2), 5, 8)
	wantRat(t, "m=3 n=1 k=2", RateExact(3, 1, 2), 1, 3)
	wantRat(t, "classic m=3 n=1 k=2", RateClassicExact(3, 1, 2), 25, 81)
	// Section 3.7: bits per key for eps = 0.01
	eps := 0.01
	near(t, "Bloom bits per key", math.Log2(1/eps)/math.Ln2, 9.585, 5e-4)
	near(t, "log2(1/eps)", math.Log2(1/eps), 6.644, 5e-4)
	// prop:hash-space-lower with u = 2^32, n = 10^6, eps = 0.01: bits per key
	u, n := math.Pow(2, 32), 1e6
	near(t, "lower bound per key", math.Log2(u/(n+eps*(u-n))), 6.61, 5e-3)
	// exr:hash-fingerprints: f = ceil(log2(1/eps)) = 7 bits for eps = 0.01
	if f := math.Ceil(math.Log2(1 / eps)); f != 7 {
		t.Errorf("f = %g, want 7", f)
	}
}
