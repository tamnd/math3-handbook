package linsys

import (
	"math"
	"math/big"
	"math/rand"
	"testing"
)

// ex:ctrb-pendulum-determinant with exact numbers: g = 981/100, l1 = 1 and
// l2 = 1/2 give the rank 4, and equal rods give the rank 2.
func TestPendulumRankExact(t *testing.T) {
	g := big.NewRat(981, 100)
	pend := func(l1, l2 *big.Rat) (Rat, Rat) {
		a, b := NewRat(4, 4), NewRat(4, 1)
		a[0][1].SetInt64(1)
		a[2][3].SetInt64(1)
		a[1][0].Quo(g, l1)
		a[3][2].Quo(g, l2)
		b[1][0].Neg(new(big.Rat).Inv(l1))
		b[3][0].Neg(new(big.Rat).Inv(l2))
		return a, b
	}
	one, half := big.NewRat(1, 1), big.NewRat(1, 2)
	if r := RankRat(CtrbRat(pend(one, half))); r != 4 {
		t.Errorf("rank = %d, want 4", r)
	}
	if r := RankRat(CtrbRat(pend(one, one))); r != 2 {
		t.Errorf("rank for equal rods = %d, want 2", r)
	}
	// A difference of 10^-12 m is still seen.
	near1 := new(big.Rat).Add(one, big.NewRat(1, 1000000000000))
	if r := RankRat(CtrbRat(pend(one, near1))); r != 4 {
		t.Errorf("rank for almost equal rods = %d, want 4", r)
	}
}

// checkForm checks A S = S A~, B = S B~ and the zero blocks of
// eq:ctrb-decomposition, and that the first pair is controllable.
func checkForm(t *testing.T, a, b Rat) (int, Rat) {
	t.Helper()
	n, m := len(a), len(b[0])
	r, s, ta, tb := Decompose(a, b)
	if !EqualRat(MulRat(a, s), MulRat(s, ta)) || !EqualRat(b, MulRat(s, tb)) {
		t.Errorf("S does not change (A, B) into the block form")
	}
	if r > 0 && r < n {
		if !EqualRat(Block(ta, r, n, 0, r), NewRat(n-r, r)) || !EqualRat(Block(tb, r, n, 0, m), NewRat(n-r, m)) {
			t.Errorf("a lower block is not 0")
		}
	}
	if r > 0 {
		if q := RankRat(CtrbRat(Block(ta, 0, r, 0, r), Block(tb, 0, r, 0, m))); q != r {
			t.Errorf("the first pair has the rank %d, want %d", q, r)
		}
	}
	return r, ta
}

// ex:ctrb-tanks-hautus: r = 2 and A_22 = -1. The program takes the basis
// e2, Ab, e1 and not the basis of the example, so A_11 and A_12 differ from
// the text. By thm:ctrb-decomposition r and the polynomial of A_22 agree.
func TestDecomposeTanks(t *testing.T) {
	a := Ints([][]int64{{-1, 1, 0}, {1, -2, 1}, {0, 1, -1}})
	r, ta := checkForm(t, a, Ints([][]int64{{0}, {1}, {0}}))
	if r != 2 || ta[2][2].Cmp(big.NewRat(-1, 1)) != 0 {
		t.Errorf("r = %d and A22 = %s, want 2 and -1", r, ta[2][2])
	}
	// The characteristic polynomial of A_11 is s(s+3).
	c := CharPoly(Block(ta, 0, 2, 0, 2))
	if c[0].Cmp(big.NewRat(3, 1)) != 0 || c[1].Sign() != 0 {
		t.Errorf("the polynomial of A11 has the coefficients %s, %s, want 3, 0", c[0], c[1])
	}
	if r, _ := checkForm(t, a, NewRat(3, 1)); r != 0 {
		t.Errorf("r = %d for B = 0, want 0", r)
	}
}

// thm:ctrb-decomposition on random pairs with a hidden part of the size 2.
func TestDecomposeRandom(t *testing.T) {
	rng := rand.New(rand.NewSource(24))
	for trial := 0; trial < 20; trial++ {
		a, b := NewRat(5, 5), NewRat(5, 2)
		for i := 0; i < 5; i++ {
			for j := 0; j < 5; j++ {
				if i < 3 || j >= 3 {
					a[i][j].SetInt64(rng.Int63n(7) - 3)
				}
			}
			for j := 0; j < 2 && i < 3; j++ {
				b[i][j].SetInt64(rng.Int63n(7) - 3)
			}
		}
		// A unit lower triangular P hides the form.
		p := IdentityRat(5)
		for i := 0; i < 5; i++ {
			for j := 0; j < i; j++ {
				p[i][j].SetInt64(rng.Int63n(5) - 2)
			}
		}
		r, _ := checkForm(t, MulRat(p, MulRat(a, InverseRat(p))), MulRat(p, b))
		if r > 3 {
			t.Errorf("trial %d: r = %d, want at most 3", trial, r)
		}
	}
}

// ex:ctrb-controller-form and the formula S = C(A, b) C(A_c, e_n)^{-1}.
func TestControllerForm(t *testing.T) {
	a := Ints([][]int64{{1, 1}, {0, 2}})
	s, ac, ok := ControllerForm(a, Ints([][]int64{{0}, {1}}))
	if !ok || !EqualRat(s, Ints([][]int64{{1, 0}, {-1, 1}})) || !EqualRat(ac, Ints([][]int64{{0, 1}, {-2, 3}})) {
		t.Errorf("S = %v and A_c = %v", s, ac)
	}
	// The satellite of ex:ctrb-satellite with the tangential thruster.
	a = Ints([][]int64{{0, 1, 0, 0}, {3, 0, 0, 2}, {0, 0, 0, 1}, {0, -2, 0, 0}})
	b := Ints([][]int64{{0}, {0}, {0}, {1}})
	e := b
	s, ac, ok = ControllerForm(a, b)
	if !ok || !EqualRat(MulRat(a, s), MulRat(s, ac)) || !EqualRat(MulRat(s, e), b) {
		t.Errorf("the controller form of the satellite is wrong")
	}
	if want := MulRat(CtrbRat(a, b), InverseRat(CtrbRat(ac, e))); !EqualRat(s, want) {
		t.Errorf("S differs from C(A, b) C(A_c, e_n)^{-1}")
	}
	if _, _, ok = ControllerForm(Ints([][]int64{{1, 0}, {0, 2}}), IdentityRat(2)); ok {
		t.Errorf("a pair with two inputs has a controller form")
	}
	if _, _, ok = ControllerForm(IdentityRat(2), b[2:]); ok {
		t.Errorf("the identity matrix has a controller form with one input")
	}
}

// The two ways to W_T agree.
func TestGramianBlock(t *testing.T) {
	a := Matrix{{0, 1, 0, 0}, {3, 0, 0, 2}, {0, 0, 0, 1}, {0, -2, 0, 0}}
	b := Matrix{{0, 0}, {1, 0}, {0, 0}, {0, 1}}
	for _, T := range []float64{0.5, 1, 2} {
		w, v := GramianBlock(a, b, T), Gramian(a, b, T, 2000)
		for i := range w {
			for j := range w {
				near(t, "W_T", w[i][j], v[i][j], 1e-9*math.Max(1, math.Abs(v[i][j])))
			}
		}
	}
}

// ex:ctrb-satellite: the least energies from the block exponential.
func TestSatelliteEnergyBlock(t *testing.T) {
	a := Matrix{{0, 1, 0, 0}, {3, 0, 0, 2}, {0, 0, 0, 1}, {0, -2, 0, 0}}
	b := Matrix{{0}, {0}, {0}, {1}}
	d := []float64{0, 0, 1, 0}
	for _, c := range []struct{ T, want, tol float64 }{{1, 10953.49, 0.05}, {2, 80.021, 1e-3}, {6, 0.019600, 1e-6}} {
		near(t, "energy", Solve(GramianBlock(a, b, c.T), d)[2], c.want, c.tol)
	}
}
