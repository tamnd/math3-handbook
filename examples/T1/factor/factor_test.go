package factor

import (
	"math/rand"
	"testing"

	"github.com/tamnd/math3-handbook/examples/T1/primality"
)

const f5 = 1<<32 + 1 // the Fermat number F_5 = 641 · 6700417

func TestFermat(t *testing.T) {
	cases := [][3]uint64{{8051, 83, 97}, {5959, 59, 101}, {f5, 641, 6700417}, {97, 1, 97}, {9, 3, 3}}
	for _, c := range cases {
		if a, b := Fermat(c[0]); a != c[1] || b != c[2] {
			t.Errorf("Fermat(%d) = %d, %d", c[0], a, b)
		}
	}
	rnd := rand.New(rand.NewSource(1))
	for range 2000 {
		n := uint64(rnd.Int63n(1<<20)) | 1
		if n < 3 {
			continue
		}
		a, b := Fermat(n)
		if a*b != n || a > b || (a == 1) != primality.IsPrime(n) {
			t.Fatalf("Fermat(%d) = %d, %d", n, a, b)
		}
	}
}

func TestPMinus1(t *testing.T) {
	// 640 = 2^7 · 5, while 6700416 = 2^7 · 3 · 17449.
	if d, ok := PMinus1(f5, 128); !ok || d != 641 {
		t.Errorf("PMinus1(F_5, 128) = %d, %v", d, ok)
	}
	if _, ok := PMinus1(f5, 100); ok {
		t.Error("PMinus1(F_5, 100) should fail, since 2^7 > 100")
	}
	// 2^67 - 1 does not fit; use 2^59 - 1 = 179951 · 3203431780337,
	// with 179950 = 2 · 5^2 · 59 · 61.
	if d, ok := PMinus1(1<<59-1, 61); !ok || d != 179951 {
		t.Errorf("PMinus1(2^59 - 1, 61) = %d, %v", d, ok)
	}
}

func TestRho(t *testing.T) {
	if d, ok := Rho(f5, 1); !ok || d != 641 {
		t.Errorf("Rho(F_5, 1) = %d, %v", d, ok)
	}
	if d, ok := Rho(8051, 1); !ok || (d != 83 && d != 97) {
		t.Errorf("Rho(8051, 1) = %d, %v", d, ok)
	}
	rnd := rand.New(rand.NewSource(2))
	for range 3000 {
		n := uint64(rnd.Int63n(1<<62)) + 2
		ps := Factor(n)
		m := uint64(1)
		for _, p := range ps {
			if !primality.IsPrime(p) {
				t.Fatalf("Factor(%d) = %v", n, ps)
			}
			m *= p
		}
		if m != n {
			t.Fatalf("Factor(%d) = %v", n, ps)
		}
	}
	if ps := Factor(1<<59 - 1); len(ps) != 2 || ps[0] != 179951 || ps[1] != 3203431780337 {
		t.Errorf("Factor(2^59 - 1) = %v", ps)
	}
}
