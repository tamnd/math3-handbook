package index

import (
	"math"
	"math/cmplx"
	"testing"

	"github.com/tamnd/math3-handbook/examples/N24/toeplitz"
)

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if math.IsNaN(got) || math.Abs(got-want) > tol {
		t.Errorf("%s: got %.12g, want %.12g", name, got, want)
	}
}

func same(t *testing.T, name string, got, want int) {
	t.Helper()
	if got != want {
		t.Errorf("%s: got %d, want %d", name, got, want)
	}
}

var (
	opening = Band{1: 0.5, 2: 1}
	ellipse = Band{1: 1, -1: 0.25}
)

func TestOpening(t *testing.T) {
	cases := []struct {
		lambda complex128
		turns  int
	}{{0, 2}, {-0.5, 2}, {1, 1}, {1i, 1}, {2, 0}}
	for _, c := range cases {
		a := opening.Minus(c.lambda)
		same(t, "turns", Winding(a.At, 400), c.turns)
		same(t, "null space", Nullity(a, 60, 1e-3), 0)
		same(t, "adjoint", Nullity(a.Adjoint(), 60, 1e-3), c.turns)
		if m := InverseNorm(a, 8); math.IsInf(m, 0) || math.IsNaN(m) {
			t.Log("singular matrix")
		}
	}
	t.Log(cmplx.Sqrt(complex(1.0/16, 1))-0.25, -cmplx.Sqrt(complex(1.0/16, 1))-0.25)
	t.Log(math.Sqrt(17)/4-0.25, -math.Sqrt(17)/4-0.25)
}

func TestTraces(t *testing.T) {
	l, r := Traces(func(z complex128) complex128 { return 2*z + 1 }, 256, 60)
	near(t, "left", real(l), 0, 1e-12)
	near(t, "right", real(r), 1, 1e-12)
	l, r = Traces(ellipse.Minus(0).At, 256, 60)
	t.Log("ellipse", l, r)
	l, r = Traces(func(z complex128) complex128 { return z * z * cmplx.Exp(0.8/z-0.5*z) }, 256, 60)
	t.Log("exp", l, r)
	near(t, "exp", real(l-r), -2, 1e-10)
}

func TestEllipse(t *testing.T) {
	for _, n := range []int{10, 20, 40} {
		t.Log(n, InverseNorm(ellipse.Minus(0.5i), n), InverseNorm(ellipse.Minus(1i), n), InverseNorm(ellipse.Minus(1.5i), n))
		for j := 1; j <= n && n < 41; j++ {
			mu := complex(math.Cos(math.Pi*float64(j)/float64(n+1)), 0)
			b := ellipse.Minus(mu)
			d := toeplitz.Det(func(k int) complex128 { return b[k] }, n)
			near(t, "eigenvalue", cmplx.Abs(d), 0, 1e-9)
		}
	}
	same(t, "in", Toeplitz(ellipse.Minus(0.5i).At, 200), -1)
	same(t, "out", Toeplitz(ellipse.Minus(1i).At, 200), 0)
	for _, l := range Picture(ellipse.At, -1.5, 1.5, -1, 1, 31, 11, 400) {
		t.Log(l)
	}
	for _, l := range Picture(opening.At, -1.5, 2, -1.75, 1.75, 41, 21, 400) {
		t.Log(l)
	}
}

func TestSingular(t *testing.T) {
	a := func(z complex128) complex128 { return 1 + z }
	b := func(z complex128) complex128 { return 1 - z }
	same(t, "noether", Singular(a, b, 200), 1)
}

func TestLine(t *testing.T) {
	g := func(w float64) float64 { return w / ((1 + math.Abs(w)) * math.Log(math.E+math.Abs(w))) }
	s := func(w float64) complex128 {
		c := complex(w, 0)
		return (c - 1i) / (c + 1i) * complex(1+g(w)/2, 0)
	}
	same(t, "slow", Toeplitz(FromLine(s, 1), 4000), -1)
}

func TestBlock(t *testing.T) {
	for _, e := range []complex128{0, 0.1, 1} {
		a := Block{
			-1: {{1, 0}, {0, 0}},
			0:  {{0, 0}, {e, 0}},
			1:  {{0, 0}, {0, 1}},
		}
		t.Log(e, BlockNullity(a, 60, 1e-3), BlockNullity(a.Adjoint(), 60, 1e-3))
		b := Block{
			1:  {{1, 0}, {0, 0}},
			0:  {{0, 0}, {e, 0}},
			-1: {{0, 0}, {0, 1}},
		}
		t.Log(e, BlockNullity(b, 60, 1e-3), BlockNullity(b.Adjoint(), 60, 1e-3))
	}
}

func TestJump(t *testing.T) {
	for _, beta := range []float64{-0.75, -0.35, 0.35, 0.45, 0.55, 0.65, 1.4, 1.6} {
		f := func(t float64) complex128 { return cmplx.Rect(1, beta*t) }
		t.Log(beta, Jump(f, 1000))
	}
}
