package cyclic

import (
	"slices"
	"testing"

	"github.com/tamnd/math3-handbook/examples/D5/gf"
	"github.com/tamnd/math3-handbook/examples/D5/golay"
)

// TestBurstCorrection checks the code of length 15 in the exercise on the correction of bursts: the 1 + 15 + 15 + 30
// bursts of length at most 3 and the zero word have different syndromes.
func TestBurstCorrection(t *testing.T) {
	g := poly(0, 3, 4, 5, 6)
	Check(f2, g, 15)
	seen := map[int]bool{0: true}
	for _, b := range []int{1, 3, 5, 7} {
		for i := range 15 {
			e := make([]int, 15)
			for j := range 3 {
				e[(i+j)%15] = b >> j & 1
			}
			s := 0
			for j, v := range Syndrome(f2, g, e) {
				s |= v << j
			}
			if seen[s] {
				t.Errorf("the burst %b at %d has the syndrome of another word", b, i)
			}
			seen[s] = true
		}
	}
	if len(seen) != 61 {
		t.Errorf("%d syndromes", len(seen))
	}
}

// mulMod returns ab modulo the binary polynomial g of degree r <= 32; bit i is the coefficient of x^i.
func mulMod(a, b, g uint64, r int) uint64 {
	var s uint64
	for i := r - 1; i >= 0; i-- {
		if s <<= 1; s>>r&1 == 1 {
			s ^= g
		}
		if b>>i&1 == 1 {
			s ^= a
		}
	}
	return s
}

func powMod(k, g uint64, r int) uint64 { // x^k modulo g
	s, a := uint64(1), uint64(2)
	for ; k > 0; k >>= 1 {
		if k&1 == 1 {
			s = mulMod(s, a, g, r)
		}
		a = mulMod(a, a, g, r)
	}
	return s
}

// TestCRC finds the order of x modulo two generators of cyclic redundancy checks. 2^31 - 1 is a prime.
func TestCRC(t *testing.T) {
	for _, tc := range []struct {
		g      uint64
		r      int
		order  uint64
		primes []uint64
	}{{0x11edc6f41, 32, 1<<31 - 1, []uint64{1<<31 - 1}}, {0x11021, 16, 1<<15 - 1, []uint64{7, 31, 151}}} {
		if powMod(tc.order, tc.g, tc.r) != 1 {
			t.Errorf("%x: the order does not divide %d", tc.g, tc.order)
		}
		for _, l := range tc.primes {
			if powMod(tc.order/l, tc.g, tc.r) == 1 {
				t.Errorf("%x: the order divides %d", tc.g, tc.order/l)
			}
		}
		ones := 0
		for a := tc.g; a > 0; a &= a - 1 {
			ones++
		}
		if ones%2 != 0 {
			t.Errorf("%x is not divisible by x + 1", tc.g)
		}
	}
}

// TestResidueWeights prints the weight distributions for p = 7, 17, 23 and 31, and compares the odd weights 2i - 1 with
// the words of weight 2i in the extended code.
func TestResidueWeights(t *testing.T) {
	for _, p := range []int{7, 17, 23, 31} {
		g, _ := Residue(p)
		w := golay.BinaryWeights(Rows(g, p), p)
		t.Log(p, w)
		for i := 2; i <= p; i += 2 {
			if (p+1)*w[i-1] != i*(w[i-1]+w[i]) {
				t.Errorf("p = %d, weight %d", p, i)
			}
		}
	}
}

// TestSmallExercises checks the lengths 9 and 8 and two small gcds.
func TestSmallExercises(t *testing.T) {
	var dims []int
	for _, c := range Codes(2, 9) {
		dims = append(dims, 9-c.G.Deg())
		t.Log(c.G)
	}
	slices.Sort(dims)
	if !slices.Equal(dims, []int{0, 1, 2, 3, 6, 7, 8, 9}) {
		t.Errorf("dimensions %v", dims)
	}
	if g := f2.PolyGCD(poly(0, 1, 2, 3), XnMinus1(f2, 7)); !slices.Equal(g, poly(0, 1)) {
		t.Errorf("gcd %v", g)
	}
	// g^(q^m - 1) is the generating idempotent.
	for _, c := range Codes(2, 7) {
		p := gf.Poly{1}
		for range 7 {
			p = Mul(f2, p, c.G, 7)
		}
		if !slices.Equal(p, Idempotent(f2, c.G, 7)) {
			t.Errorf("the power of %v is %v", c.G, p)
		}
	}
}
