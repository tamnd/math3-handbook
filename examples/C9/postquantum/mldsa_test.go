package postquantum

import (
	"fmt"
	"math"
	"testing"
)

// The sizes of FIPS 204, Table 2, from the formulas of its Algorithms 6 and 7.
func TestDSASizes(t *testing.T) {
	want := map[string][3]int{ // public key, private key, signature
		"ML-DSA-44": {1312, 2560, 2420},
		"ML-DSA-65": {1952, 4032, 3309},
		"ML-DSA-87": {2592, 4896, 4627},
	}
	for _, p := range []DSAParams{MLDSA44, MLDSA65, MLDSA87} {
		w := want[p.Name]
		if p.PKSize() != w[0] || p.SKSize() != w[1] || p.SigSize() != w[2] {
			t.Errorf("%s: %d %d %d", p.Name, p.PKSize(), p.SKSize(), p.SigSize())
		}
	}
}

// The expected numbers of tries 4.25, 5.1 and 3.85 of FIPS 204, Table 1:
// eq. (5) rounds to them, and the exact products of the two probabilities
// give 4.30, 5.12 and 3.87.
func TestDSATries(t *testing.T) {
	for _, c := range []struct {
		p          DSAParams
		table      string
		eq5, exact float64
	}{
		{MLDSA44, "4.25", 4.2550, 4.2969},
		{MLDSA65, "5.1", 5.0941, 5.1179},
		{MLDSA87, "3.85", 3.8519, 3.8747},
	} {
		e := c.p.Eq5()
		x := 1 / (c.p.PassZ() * c.p.PassR())
		digits := len(c.table) - 2
		if fmt.Sprintf("%.*f", digits, e) != c.table || math.Abs(e-c.eq5) > 1e-4 || math.Abs(x-c.exact) > 1e-4 {
			t.Errorf("%s: eq. (5) gives %.4f and the product %.4f", c.p.Name, e, x)
		}
	}
}

// The rounding maps: Decompose puts r back together, HighBits does not move
// under a small s when the low bits are far from the edge (the second fact
// of Section 11.6), and UseHint undoes MakeHint (the first fact).
func TestDecompose(t *testing.T) {
	for _, g2 := range []int64{(DSAQ - 1) / 88, (DSAQ - 1) / 32, 1 << 12} {
		m := (DSAQ - 1) / (2 * g2)
		step := int64(97)
		for r := int64(0); r < DSAQ; r += step {
			r1, r0 := Decompose(r, g2)
			if mod(r1*2*g2+r0, DSAQ) != r || r1 < 0 || r1 >= m || r0 < -g2 || r0 > g2 {
				t.Fatalf("Decompose(%d) = %d, %d", r, r1, r0)
			}
			for _, s := range []int64{-200, -78, -1, 0, 1, 78, 200} {
				beta := int64(200)
				if r0 > -g2+beta && r0 < g2-beta {
					if a, _ := Decompose(r+s, g2); a != r1 {
						t.Fatalf("HighBits moves: r = %d, s = %d", r, s)
					}
				}
				z := s * 40
				if z <= g2 && -z <= g2 {
					b, _ := Decompose(r+z, g2)
					if UseHint(MakeHint(z, r, g2), r, g2) != b {
						t.Fatalf("UseHint(MakeHint(%d, %d)) is wrong", z, r)
					}
				}
			}
		}
	}
	if a, b := Power2Round(DSAQ-1, 13); a<<13+b != DSAQ-1 || b > 1<<12 || b <= -(1<<12) {
		t.Fatal("Power2Round")
	}
}

// The toy signer: 10000 signatures under one key. Every signature verifies,
// the share of tries that pass the check on z is the probability of
// thm:pqcs-aborts, and the mean number of tries is 1 / (PassZ PassR), both
// to within 3 percent.
func TestToyDSA(t *testing.T) {
	p := ToyDSA
	pk, sk := p.KeyGen(make([]byte, 32))
	rnd := make([]byte, 32)
	var tries, failZ, failR, failHint int
	const count = 10000
	for i := 0; i < count; i++ {
		msg := []byte(fmt.Sprintf("message %d", i))
		sig, st := p.Sign(sk, msg, rnd)
		if !p.Verify(pk, msg, sig) {
			t.Fatalf("signature %d does not verify", i)
		}
		if i < 100 && p.Verify(pk, []byte(fmt.Sprintf("message %d", i+count)), sig) {
			t.Fatalf("signature %d verifies for another message", i)
		}
		tries += st.Tries
		failZ += st.FailZ
		failR += st.FailR
		failHint += st.FailHint
	}
	mean := float64(tries) / count
	want := 1 / (p.PassZ() * p.PassR())
	passZ := float64(tries-failZ) / float64(tries)
	t.Logf("tries %d, mean %.4f, expected %.4f; z passes %.4f, expected %.4f; fails z %d, r0 %d, hint %d",
		tries, mean, want, passZ, p.PassZ(), failZ, failR, failHint)
	if math.Abs(mean/want-1) > 0.03 {
		t.Errorf("mean number of tries %.4f, expected %.4f", mean, want)
	}
	if math.Abs(passZ/p.PassZ()-1) > 0.03 {
		t.Errorf("share of tries that pass the check on z %.4f, expected %.4f", passZ, p.PassZ())
	}
}
