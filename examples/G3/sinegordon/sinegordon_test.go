package sinegordon

import (
	"math"
	"testing"
)

const (
	u0 = -2.2
	n  = 200
	L  = 2.0
)

// grid solves the Goursat problem for the kink on [u0, u0 + L]^2 with n steps.
func grid() ([][]float64, float64) {
	h := L / n
	a, b := make([]float64, n+1), make([]float64, n+1)
	for i := 0; i <= n; i++ {
		a[i] = Kink(u0+float64(i)*h, u0)
		b[i] = Kink(u0, u0+float64(i)*h)
	}
	return Goursat(a, b, h), h
}

func TestGoursatKink(t *testing.T) {
	th, h := grid()
	worst := 0.0
	for i := 0; i <= n; i++ {
		for j := 0; j <= n; j++ {
			worst = math.Max(worst, math.Abs(th[i][j]-Kink(u0+float64(i)*h, u0+float64(j)*h)))
		}
	}
	t.Logf("largest error of theta on the grid: %.2e", worst)
	if worst > 1e-4 {
		t.Errorf("Goursat error %v", worst)
	}
}

func TestSurfaceCurvature(t *testing.T) {
	th, h := grid()
	x := Surface(th, h)
	worstK, worstE, worstF := 0.0, 0.0, 0.0
	for i := 10; i < n; i += 10 {
		for j := 10; j < n; j += 10 {
			k, e, f, g := Curvature(x, i, j, h)
			worstK = math.Max(worstK, math.Abs(k+1))
			worstE = math.Max(worstE, math.Max(math.Abs(e-1), math.Abs(g-1)))
			worstF = math.Max(worstF, math.Abs(f-math.Cos(th[i][j])))
		}
	}
	t.Logf("largest |K + 1| = %.2e, |E - 1| or |G - 1| = %.2e, |F - cos theta| = %.2e", worstK, worstE, worstF)
	if worstK > 1e-2 || worstE > 1e-3 || worstF > 1e-3 {
		t.Errorf("K error %v, E error %v, F error %v", worstK, worstE, worstF)
	}
}

// The kink depends on u + v only, so the shift (u, v) to (u + c, v - c) keeps E, F, G, e, f and g, and by
// Bonnet's theorem it moves the surface by a rigid motion: a turn about the axis of the pseudosphere. So the
// distance of two points on the line u + v = const depends only on the shift between them.
func TestSurfaceIsPseudosphere(t *testing.T) {
	th, h := grid()
	x := Surface(th, h)
	const m, k = 200, 10
	d0 := x[60][m-60].Sub(x[60+k][m-60-k]).Norm()
	worst := 0.0
	for i := 60; i+k <= 140; i += 5 {
		d := x[i][m-i].Sub(x[i+k][m-i-k]).Norm()
		worst = math.Max(worst, math.Abs(d-d0))
	}
	t.Logf("chord %.6f, largest change along the parallel %.2e", d0, worst)
	if worst > 1e-4 {
		t.Errorf("chords along a parallel differ by %v", worst)
	}
}
