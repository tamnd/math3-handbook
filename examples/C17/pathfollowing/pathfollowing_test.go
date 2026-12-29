package pathfollowing

import (
	"math"
	"math/big"
	"math/rand"
	"testing"
)

// thm:pfol-short-step: after each step the decrement is at most 1/9, before the Newton step at most 1/4, and the
// gap at most (41/36) nu / t.
func TestShortStepInvariant(t *testing.T) {
	cases := []struct {
		name string
		phi  Barrier
		c    Vec
		opt  float64
	}{
		{"volume", vol, volC, -11},
		{"disk", Disk{}, Vec{1, 1}, -math.Sqrt(2)},
	}
	for _, cs := range cases {
		x := must(Centre(cs.phi, cs.c, 1, Vec{0.5, 0.5}, 1e-10))
		steps, err := ShortSteps(cs.phi, cs.c, 1, x, 80)
		if err != nil {
			t.Fatal(err)
		}
		for k, s := range steps {
			if s.Before > 0.25 || s.After > Beta {
				t.Errorf("%s step %d: decrements %g, %g", cs.name, k, s.Before, s.After)
			}
			if !cs.phi.Inside(s.X) {
				t.Errorf("%s step %d leaves the domain", cs.name, k)
			}
			if gap := Dot(cs.c, s.X) - cs.opt; gap > 41.0/36*cs.phi.Nu()/s.T || gap < 0 {
				t.Errorf("%s step %d: gap %g at t = %g", cs.name, k, gap, s.T)
			}
		}
	}
}

// On the path of the volume program the gap is at most 5/t (prop:pfol-gap with lambda = 0).
func TestPathGap(t *testing.T) {
	x := Vec{1, 1}
	for tt := 0.01; tt < 1e5; tt *= 1.7 {
		x = must(Centre(vol, volC, tt, x, 1e-10))
		if gap := 11 - 3*x[0] - 2*x[1]; gap > 5/tt || gap < 0 {
			t.Errorf("t = %g: gap %g", tt, gap)
		}
		// the dual point y_i = 1/(t s_i) is feasible and its gap is exactly 5/t
		s := vol.Slack(x)
		y := make(Vec, 5)
		for i := range y {
			y[i] = 1 / (tt * s[i])
		}
		if r := math.Abs(Dot(volB, y) + Dot(volC, x) - 5/tt); r > 1e-8*(1+5/tt) {
			t.Errorf("t = %g: dual gap off by %g", tt, r)
		}
	}
}

// thm:pfol-nesterov-todd: the proximity stays at most 1/4 and mu falls by sigma at each step.
func TestNesterovTodd(t *testing.T) {
	rng := rand.New(rand.NewSource(3))
	for trial := 0; trial < 20; trial++ {
		n := 2 + trial%4
		c := Zeros(n)
		for i := 0; i < n; i++ {
			for j := 0; j <= i; j++ {
				c[i][j] = float64(rng.Intn(7) - 3)
				c[j][i] = c[i][j]
			}
		}
		e := Elliptope{C: c}
		p := e.Start()
		if Frob(c) == 0 {
			continue
		}
		sigma := 1 - 0.25/math.Sqrt(float64(n))
		pts, err := e.ShortStepSDP(p, 30)
		if err != nil {
			t.Fatal(err)
		}
		for k := 1; k < len(pts); k++ {
			if pts[k].Mu() == 0 {
				break
			}
			if r := pts[k].Mu() / pts[k-1].Mu(); math.Abs(r-sigma) > 1e-8 {
				t.Errorf("trial %d step %d: mu ratio %g", trial, k, r)
			}
			if pr := pts[k].Proximity(); pr > 0.25+1e-9 {
				t.Errorf("trial %d step %d: proximity %g", trial, k, pr)
			}
		}
	}
}

// thm:pfol-scaling-point: W S W = X.
func TestScalingPoint(t *testing.T) {
	rng := rand.New(rand.NewSource(5))
	pd := func(n int) Mat {
		b := Zeros(n)
		for i := range b {
			for j := range b {
				b[i][j] = rng.NormFloat64()
			}
		}
		a := MatMul(b, transpose(b))
		for i := range a {
			a[i][i] += 0.1
		}
		return a
	}
	for trial := 0; trial < 20; trial++ {
		n := 2 + trial%3
		x, s := pd(n), pd(n)
		w := ScalingPoint(x, s)
		d := MatMul(MatMul(w, s), w)
		for i := range d {
			for j := range d {
				if math.Abs(d[i][j]-x[i][j]) > 1e-8*Frob(x) {
					t.Fatalf("trial %d: W S W differs from X", trial)
				}
			}
		}
	}
}

func transpose(a Mat) Mat {
	b := Zeros(len(a))
	for i := range a {
		for j := range a {
			b[i][j] = a[j][i]
		}
	}
	return b
}

// The exact certificates bracket the optimal values -11 and -9/2.
func TestCertificates(t *testing.T) {
	x := Vec{1, 1}
	for _, tt := range []float64{1, 10, 1000} {
		x = must(Centre(vol, volC, tt, x, 1e-10))
		s := vol.Slack(x)
		y := make(Vec, 5)
		for i := range y {
			y[i] = 1 / (tt * s[i])
		}
		ra := RatMat([][]int64{{1, 1}, {1, 3}, {1, 0}, {-1, 0}, {0, -1}})
		rb := []*big.Rat{big.NewRat(4, 1), big.NewRat(6, 1), big.NewRat(3, 1), new(big.Rat), new(big.Rat)}
		rc := []*big.Rat{big.NewRat(-3, 1), big.NewRat(-2, 1)}
		b, err := LPCertificate(ra, rb, rc, x, y)
		if err != nil {
			t.Fatal(err)
		}
		v := big.NewRat(-11, 1)
		if b.Lower.Cmp(v) > 0 || b.Upper.Cmp(v) < 0 {
			t.Errorf("t = %g: bounds miss -11", tt)
		}
	}
	e := Elliptope{C: Mat{{0, 1, 1}, {1, 0, 2}, {1, 2, 0}}}
	pts := must(e.ShortStepSDP(e.Start(), 60))
	for _, p := range pts {
		b, err := SDPCertificate(RatMat([][]int64{{0, 1, 1}, {1, 0, 2}, {1, 2, 0}}), p)
		if err != nil {
			t.Fatal(err)
		}
		v := big.NewRat(-9, 2)
		if b.Lower.Cmp(v) > 0 || b.Upper.Cmp(v) < 0 {
			t.Errorf("bounds miss -9/2")
		}
	}
}
