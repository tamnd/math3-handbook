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
		lambda, w1, w2 complex128
		turns          int
	}{
		{0, 0, -0.5, 2},
		{-0.5, -0.25 + 0.6614i, -0.25 - 0.6614i, 2},
		{1i, 0.4795 + 0.6854i, -0.9795 - 0.6854i, 1},
		{1, 0.7808, -1.2808, 1},
		{2, 1.1861, -1.6861, 0},
		{-0.75, -0.25 + 0.8292i, -0.25 - 0.8292i, 2},
	}
	for _, c := range cases {
		a := opening.Minus(c.lambda)
		same(t, "turns", Winding(a.At, 400), c.turns)
		same(t, "null space", Nullity(a, 60, 1e-3), 0)
		same(t, "adjoint", Nullity(a.Adjoint(), 60, 1e-3), c.turns)
		inside := 0
		for _, w := range []complex128{c.w1, c.w2} {
			near(t, "zero", cmplx.Abs(w*w+w/2-c.lambda), 0, 2e-4)
			if cmplx.Abs(w) < 1 {
				inside++
			}
		}
		same(t, "zeros in the disc", inside, c.turns)
	}
}

func TestTraces(t *testing.T) {
	l, r := Traces(func(z complex128) complex128 { return 2*z + 1 }, 256, 60)
	near(t, "left", real(l), 0, 1e-12)
	near(t, "right", real(r), 1, 1e-12)
	l, r = Traces(func(z complex128) complex128 { return z * cmplx.Exp(4/(5*z)-9*z/10) }, 256, 60)
	near(t, "exp left", real(l), 0.0944274, 5e-8)
	near(t, "exp right", real(r), 1.0944274, 5e-8)
	near(t, "exp", real(l-r), -1, 1e-12)
	l, r = Traces(func(z complex128) complex128 { return z * z * z }, 256, 60)
	near(t, "cube left", real(l), 0, 1e-12)
	near(t, "cube right", real(r), 3, 1e-12)
}

func TestEllipse(t *testing.T) {
	cases := []struct {
		lambda complex128
		norms  [3]float64
		tol    [3]float64
	}{
		{0.5i, [3]float64{21.37, 183.8, 12749}, [3]float64{5e-3, 5e-2, 0.5}},
		{1i, [3]float64{2.703, 3.366, 3.764}, [3]float64{5e-4, 5e-4, 5e-4}},
		{1.5i, [3]float64{1.206, 1.289, 1.320}, [3]float64{5e-4, 5e-4, 5e-4}},
	}
	for _, c := range cases {
		for i, n := range []int{10, 20, 40} {
			near(t, "norm of the inverse", InverseNorm(ellipse.Minus(c.lambda), n), c.norms[i], c.tol[i])
		}
	}
	growth := InverseNorm(ellipse.Minus(0.5i), 40) / InverseNorm(ellipse.Minus(0.5i), 20)
	near(t, "growth", growth, 69.4, 0.05)
	near(t, "expected growth", math.Pow(4/(1+math.Sqrt(5)), 20), 69.3, 0.05)
	for _, n := range []int{10, 20, 40} {
		for j := 1; j <= n; j++ {
			mu := complex(math.Cos(math.Pi*float64(j)/float64(n+1)), 0)
			b := ellipse.Minus(mu)
			d := toeplitz.Det(func(k int) complex128 { return b[k] }, n)
			near(t, "eigenvalue", cmplx.Abs(d), 0, 1e-9)
		}
	}
	same(t, "in", Toeplitz(ellipse.Minus(0.5i).At, 200), -1)
	same(t, "out", Toeplitz(ellipse.Minus(1i).At, 200), 0)
}

func TestPicture(t *testing.T) {
	want := []string{
		"...........",
		"...*****...",
		"..*11111*..",
		".*1111111*.",
		"..*11111*..",
		"...*****...",
		"...........",
	}
	got := Picture(ellipse.At, -1.75, 1.75, -1.05, 1.05, 11, 7, 400)
	for i, line := range got {
		if line != want[i] {
			t.Errorf("row %d: got %s, want %s", i, line, want[i])
		}
	}
}

// TestCounts has the numbers of the solution of the exercise with a curve of
// the reader.
func TestCounts(t *testing.T) {
	a := Band{2: 1, -1: 1.5}
	cases := []struct {
		lambda            complex128
		turns, null, dual int
	}{{0, -1, 1, 0}, {2, 1, 0, 1}, {1 + 1i, 0, 0, 0}}
	for _, c := range cases {
		b := a.Minus(c.lambda)
		same(t, "turns", Winding(b.At, 400), c.turns)
		same(t, "null space", Nullity(b, 120, 1e-3), c.null)
		same(t, "adjoint", Nullity(b.Adjoint(), 120, 1e-3), c.dual)
	}
	// The zeros 0.8490 +- 0.4031i of a - 2 are close to the circle, and 60
	// columns do not show the null vector.
	same(t, "few columns", Nullity(a.Minus(2).Adjoint(), 60, 1e-3), 0)
	w := 0.8490 + 0.4031i
	near(t, "zero", cmplx.Abs(w*w*w-2*w+1.5), 0, 2e-4)
	near(t, "modulus", cmplx.Abs(w), 0.940, 5e-4)
	// On the curve the count depends on the size and on the tolerance.
	on := a.Minus(2.5)
	for i, n := range []int{60, 120, 240} {
		same(t, "0.1", Nullity(on, n, 0.1), []int{2, 5, 11}[i])
		same(t, "0.03", Nullity(on, n, 0.03), []int{1, 2, 4}[i])
		same(t, "0.01", Nullity(on, n, 0.01), []int{0, 0, 1}[i])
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
	for _, c := range []struct {
		e    complex128
		null int
	}{{0, 1}, {0.1, 0}, {1, 0}} {
		a := Block{
			-1: {{1, 0}, {0, 0}},
			0:  {{0, 0}, {c.e, 0}},
			1:  {{0, 0}, {0, 1}},
		}
		same(t, "null space", BlockNullity(a, 60, 1e-3), c.null)
		same(t, "adjoint", BlockNullity(a.Adjoint(), 60, 1e-3), c.null)
	}
}

func TestJump(t *testing.T) {
	for _, c := range []struct {
		beta  float64
		turns int
	}{{0.35, 0}, {0.45, 0}, {0.55, 1}, {0.65, 1}, {1.4, 1}, {1.6, 2}, {-0.35, 0}, {-0.75, -1}} {
		f := func(t float64) complex128 { return cmplx.Rect(1, c.beta*t) }
		same(t, "jump", Jump(f, 1000), c.turns)
	}
}
