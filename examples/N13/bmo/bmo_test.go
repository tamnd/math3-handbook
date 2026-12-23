package bmo

import (
	"math"
	"math/rand"
	"testing"
)

// want fails unless x and w differ by at most tol.
func want(t *testing.T, name string, x, w, tol float64) {
	t.Helper()
	if !(math.Abs(x-w) <= tol) {
		t.Errorf("%s = %.12g, want %.12g", name, x, w)
	}
}

func TestLogarithm(t *testing.T) {
	last := 0.0
	for m := 4; m <= 12; m++ {
		a := Seminorm(LogCells(1 << m))
		if a < last || a > 2/math.E {
			t.Errorf("m = %d: seminorm %.10f after %.10f", m, a, last)
		}
		last = a
	}
	want(t, "2/e", last, 2/math.E, 1e-8)
	best, at := 0.0, 0.0
	for i := 0; i <= 100000; i++ {
		a := float64(i) / 100000
		if s := LogOscillation(a); s > best {
			best, at = s, a
		}
	}
	want(t, "largest oscillation", best, 0.9306, 5e-5)
	want(t, "end point", at, 0.1374, 5e-5)
}

func TestSmallTable(t *testing.T) {
	want(t, "seminorm of 0, 0, 0, 1", Seminorm([]float64{0, 0, 0, 1}), 0.5, 0)
}

func TestThree(t *testing.T) {
	r := rand.New(rand.NewSource(1))
	n := 1 << 12
	b, f := Haar(12, r), Signs(n, r)
	low, high, diag := Three(b, f)
	for x := range b {
		want(t, "product", low[x]+high[x]+diag[x], b[x]*f[x], 1e-12)
	}
}

// The table of ex:hbm-three-parts.
func TestSizes(t *testing.T) {
	b := LogSine(1 << 14)
	want(t, "seminorm", Seminorm(b), 0.735, 5e-4)
	table := [][5]float64{
		{2, 0.75, 0.07, 0.60, 1.14},
		{4, 0.63, 0.36, 1.79, 2.18},
		{6, 0.59, 1.26, 2.42, 3.46},
		{8, 0.56, 2.46, 2.61, 4.80},
	}
	for _, row := range table {
		f := Block(1<<14, math.Exp2(-row[0]))
		low, high, diag := Three(b, f)
		p := make([]float64, len(b))
		for x := range b {
			p[x] = b[x] * f[x]
		}
		want(t, "b with f", Norm(low), row[1], 5e-3)
		want(t, "f with b", Norm(high), row[2], 5e-3)
		want(t, "diagonal", Norm(diag), row[3], 5e-3)
		want(t, "product", Norm(p), row[4], 5e-3)
	}
}

func TestLevels(t *testing.T) {
	r := rand.New(rand.NewSource(7))
	for trial := 0; trial < 50; trial++ {
		f := Haar(12, r)
		a := Seminorm(f)
		for alpha := 0.1; alpha < 40*a; alpha += 0.1 {
			if s := Share(f, alpha); s > Bound(alpha, a) {
				t.Errorf("trial %d, alpha %.1f: share %g", trial, alpha, s)
			}
		}
	}
}

// The numbers in the solution of exr:hbm-compute-levels.
func TestHilbertLevels(t *testing.T) {
	r := rand.New(rand.NewSource(7))
	f := Hilbert(Steps(1<<16, Signs(64, r)))
	a := Seminorm(f)
	want(t, "seminorm", a, 0.8377, 5e-5)
	want(t, "first height with a bound below 1", 2*math.E*a, 4.554, 5e-4)
	for i, w := range []float64{0.2605, 0.0549, 0.0113, 0.0023} {
		want(t, "share", Share(f, float64(i+1)), w, 5e-5)
	}
}
