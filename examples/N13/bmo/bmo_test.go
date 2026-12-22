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
	for m := 4; m <= 12; m += 2 {
		t.Logf("n = %d: %.10f", 1<<m, Seminorm(LogCells(1<<m)))
	}
	want(t, "2/e", Seminorm(LogCells(1<<12)), 2/math.E, 1e-6)
	best, at := 0.0, 0.0
	for i := 0; i <= 100000; i++ {
		a := float64(i) / 100000
		if s := LogOscillation(a); s > best {
			best, at = s, a
		}
	}
	t.Logf("largest %.6f at %.5f", best, at)
	want(t, "largest oscillation", best, 0.9306, 5e-5)
	want(t, "end point", at, 0.1374, 1e-3)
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

func TestSizes(t *testing.T) {
	b := LogSine(1 << 14)
	t.Logf("seminorm %.4f", Seminorm(b))
	for k := 2; k <= 12; k += 2 {
		low, high, diag := Three(b, Block(1<<14, math.Exp2(-float64(k))))
		t.Logf("h = 2^-%d: %.4f %.4f %.4f", k, Norm(low), Norm(high), Norm(diag))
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
	g := Hilbert(Signs(1<<16, r))
	t.Logf("Hilbert: seminorm %.4f sup %.4f", Seminorm(g), Share(g, 0))
	for alpha := 1.0; alpha <= 5; alpha++ {
		t.Logf("alpha %.0f: %.5f", alpha, Share(g, alpha))
	}
}
