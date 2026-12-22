package sobolev

import (
	"math"
	"math/rand"
	"testing"
)

func close(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol {
		t.Errorf("%s = %.10g, want %.10g", name, got, want)
	}
}

func TestTwoEnergiesAgree(t *testing.T) {
	rng := rand.New(rand.NewSource(11))
	for try := 0; try < 10; try++ {
		a, b := make([]float64, 6), make([]float64, 6)
		for i := range a {
			a[i], b[i] = rng.Float64()*2-1, rng.Float64()*2-1
		}
		u := func(r, theta float64) float64 { return Extension(a, b, r, theta) }
		want := SeriesEnergy(a, b)
		got := GridEnergy(u, 400, 800)
		close(t, "ratio of the energies", got/want, 1, 1e-3)
	}
}

// corner returns the coefficients of |theta| up to k.
func corner(k int) (a, b []float64) {
	a, b = make([]float64, k), make([]float64, k)
	for i := 1; i <= k; i += 2 {
		a[i-1] = -4 / (math.Pi * float64(i) * float64(i))
	}
	return a, b
}

func TestThreeData(t *testing.T) {
	close(t, "corner", SeriesEnergy(corner(100000)), 5.356772, 1e-6)
	a, b := corner(199)
	u := func(r, theta float64) float64 { return Extension(a, b, r, theta) }
	corners := []float64{5.362, 5.357, 5.357}
	jumps := []float64{11.43, 13.20, 14.96}
	for i, n := range []int{25, 50, 100} {
		e, f := GridEnergy(u, n, 4*n), GridEnergy(JumpExtension, n, 4*n)
		t.Logf("n = %3d: corner %.4f, jump %.4f", n, e, f)
		close(t, "corner on the grid", e, corners[i], 6e-4)
		close(t, "jump on the grid", f, jumps[i], 6e-3)
	}
}

func TestPowerEnergy(t *testing.T) {
	for _, a := range []float64{0.1, 0.25, 0.4, 0.45} {
		eps := math.Exp(-30 / (1 - 2*a))
		close(t, "limit", PowerEnergy(a, eps, 4000), 4*math.Pi*a*a/(1-2*a), 1e-8)
	}
	for _, a := range []float64{0.4, 0.45, 0.5, 0.55, 0.6} {
		close(t, "ratio", Ratio(a, 1e-3, 2000), math.Pow(2, 2*a-1), 1e-8)
		t.Logf("a = %.2f: %8.2f %8.2f %8.2f ratio %.3f", a,
			PowerEnergy(a, 1e-2, 2000), PowerEnergy(a, 1e-4, 2000), PowerEnergy(a, 1e-6, 2000), Ratio(a, 1e-3, 2000))
	}
	close(t, "finite", PowerEnergy(0.45, 1e-3, 2000), 12.69, 0.005)
	close(t, "infinite", PowerEnergy(0.55, 1e-3, 2000), 37.83, 0.005)
}
