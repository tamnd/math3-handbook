package areaformula

import (
	"math"
	"math/rand"
	"testing"
)

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if !(math.Abs(got-want) <= tol) {
		t.Errorf("%s = %.9g, want %.9g", name, got, want)
	}
}

func norm(x []float64) float64 {
	s := 0.0
	for _, a := range x {
		s += a * a
	}
	return math.Sqrt(s)
}

func TestPrint(t *testing.T) {
	for _, n := range []int{4, 10, 20, 30, 100, 1000} {
		t.Logf("lantern 10 %d: %.6f", n, Lantern(10, n))
	}
	for _, N := range []int{30, 60, 120, 240, 480} {
		h := 3 / float64(N)
		t.Logf("circle N=%d h=%.4f: d=2h %.6f 3h %.6f d=4h %.6f d=8h %.6f d=.1 %.6f", N, h, LevelArea(norm, 2, 1.5, 1, 2*h, N), LevelArea(norm, 2, 1.5, 1, 3*h, N), LevelArea(norm, 2, 1.5, 1, 4*h, N), LevelArea(norm, 2, 1.5, 1, 8*h, N), LevelArea(norm, 2, 1.5, 1, 0.1, N))
	}
	for _, N := range []int{15, 30, 60, 120} {
		h := 3 / float64(N)
		t.Logf("sphere N=%d: d=2h %.6f 3h %.6f 4h %.6f", N, LevelArea(norm, 3, 1.5, 1, 2*h, N), LevelArea(norm, 3, 1.5, 1, 3*h, N), LevelArea(norm, 3, 1.5, 1, 4*h, N))
	}
	for _, v := range []float64{0.04, 0.25, 0.81, 1, 1.21, 2, 4, 9} {
		t.Logf("quartic t=%g: exact %.7f %.7f", v, QuarticLength(v, 20000), QuarticLength(v, 40000))
		for _, N := range []int{200, 400, 800} {
			r := 2.0
			if v > 3 {
				r = 4
			}
			h := 2 * r / float64(N)
			t.Logf("   N=%d: 4h %.5f, 10h %.5f, .05 %.5f", N, LevelArea(Quartic, 2, r, v, 4*h, N), LevelArea(Quartic, 2, r, v, 10*h, N), LevelArea(Quartic, 2, r, v, .05, N))
		}
	}
	for _, v := range []float64{0.1, 0.3, 0.499999, 0.5, 0.500001, 1} {
		const n = 1500
		c, w := 0, 0.002
		h := 6.0 / n
		for i := range n {
			for j := range n {
				d := SlotDist(-1.5+(float64(i)+.5)*h, -1.5+(float64(j)+.5)*h)
				if math.Abs(d-v) < w*5 {
					c++
				}
			}
		}
		t.Logf("slot %g: %.5f grid %.5f", v, SlotLength(v), float64(c)*h*h/(w*10))
	}
	var cube [][3]float64
	for c := range 8 {
		cube = append(cube, [3]float64{float64(c & 1), float64(c >> 1 & 1), float64(c >> 2)})
	}
	for _, n := range []int{10, 50, 200} {
		t.Logf("cube %d %.7f", n, MeanShadow(cube, n))
	}
	r := rand.New(rand.NewSource(1))
	_ = r
}
