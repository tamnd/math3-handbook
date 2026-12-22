package embeddings

import (
	"math"
	"testing"
)

func close(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol {
		t.Errorf("%s = %.10f, want %.10f", name, got, want)
	}
}

func TestExtremals(t *testing.T) {
	for n, want := range map[int]float64{3: 0.42726, 4: 0.31219, 5: 0.25983} {
		close(t, "BestConstant", BestConstant(n), want, 1e-5)
		close(t, "RadialQuotient", RadialQuotient(Extremal(n), n, 2, 16, 40), want, 1e-5)
		close(t, "both", RadialQuotient(Extremal(n), n, 2, 16, 40), BestConstant(n), 1e-9)
	}
}

// others is a list of twenty radial functions that are not extremal in R^3.
func others() []Radial {
	list := []Radial{}
	for _, a := range []float64{0.3, 0.35, 0.4, 0.45, 0.55, 0.6, 0.75, 1, 1.5, 2, 3, 5} {
		list = append(list, Power(a))
	}
	for _, b := range []float64{1, 1.5, 2, 3, 4} { // exp(-r^b)
		b := b
		list = append(list, Radial{
			U:  func(r float64) float64 { return math.Exp(-math.Pow(r, b)) },
			DU: func(r float64) float64 { return -b * math.Pow(r, b-1) * math.Exp(-math.Pow(r, b)) },
		})
	}
	for _, b := range []float64{1.5, 3, 4} { // 1/(1 + r^b)
		b := b
		list = append(list, Radial{
			U:  func(r float64) float64 { return 1 / (1 + math.Pow(r, b)) },
			DU: func(r float64) float64 { s := 1 + math.Pow(r, b); return -b * math.Pow(r, b-1) / (s * s) },
		})
	}
	return list
}

func TestOthersAreLess(t *testing.T) {
	list := others()
	if len(list) != 20 {
		t.Fatalf("%d functions", len(list))
	}
	best := BestConstant(3)
	for i, u := range list {
		q := RadialQuotient(u, 3, 2, 16, 60)
		t.Logf("function %2d: %.6f", i, q)
		if !(q < best-1e-6) {
			t.Errorf("function %d: quotient %.8f is not less than %.8f", i, q, best)
		}
	}
}

func TestScaling(t *testing.T) {
	list := append(others(), Extremal(3))
	for i, u := range list {
		q := RadialQuotient(u, 3, 2, 16, 160)
		for _, s := range []float64{0.1, 0.7, 3, 20} {
			r := RadialQuotient(Scale(u, s), 3, 2, 16, 160)
			if math.Abs(q-r) > 1e-9 {
				t.Errorf("function %d, factor %g: %.12f and %.12f", i, s, r, q)
			}
		}
	}
}

// For w = 1 the domain is a rectangle with the sides 3 and 1.
func TestRectangle(t *testing.T) {
	lambda, _ := Dumbbell(1, 32).FirstNeumann(12)
	s := math.Sin(math.Pi / 192)
	close(t, "rectangle", lambda, 4*32*32*s*s, 1e-9)
	close(t, "rectangle", lambda, math.Pi*math.Pi/9, 1e-3)
}

func TestDumbbell(t *testing.T) {
	sizes := []int{32, 64}
	if !testing.Short() {
		sizes = append(sizes, 128)
	}
	for _, w := range []float64{0.5, 0.25, 0.125, 0.0625} {
		last := 0.0
		for _, m := range sizes {
			lambda, v := Dumbbell(w, m).FirstNeumann(6)
			t.Logf("width %.4f, m = %3d: lambda = %.5f, constant %.4f", w, m, lambda, 1/math.Sqrt(lambda))
			if last > 0 && math.Abs(lambda/last-1) > 0.05 {
				t.Errorf("width %g: %.5f after %.5f", w, lambda, last)
			}
			last = lambda
			// The piecewise linear function of the text gives an upper bound.
			if bound := 4 * w / (2 + w/3); lambda > bound {
				t.Errorf("width %g: %.5f is above %.5f", w, lambda, bound)
			}
			if v[0]*v[len(v)-1] >= 0 {
				t.Errorf("width %g: the same sign in both rooms", w)
			}
		}
	}
}

func TestBubbles(t *testing.T) {
	close(t, "omega_3", BallVolume(3), 4*math.Pi/3, 1e-12)
	close(t, "closed form", BestConstant(3), math.Cbrt(4)/(math.Sqrt(3)*math.Pow(math.Pi, 2.0/3)), 1e-12)
}
