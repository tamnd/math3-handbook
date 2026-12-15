package supnorm

import (
	"math"
	"testing"
)

// The function x^n(1 - x) on [0, 1] has the maximum n^n/(n + 1)^(n+1) at
// n/(n + 1). Its derivative is n x^(n-1) - (n + 1) x^n, so 2n + 1 is a
// Lipschitz constant.
func peak(n int) (func(float64) float64, float64, float64) {
	f := func(x float64) float64 { return math.Pow(x, float64(n)) * (1 - x) }
	exact := math.Pow(float64(n), float64(n)) / math.Pow(float64(n+1), float64(n+1))
	return f, exact, float64(2*n + 1)
}

func TestGridPeak(t *testing.T) {
	for _, n := range []int{1, 2, 5, 20} {
		f, exact, lip := peak(n)
		for _, m := range []int{10, 100, 1000} {
			r := Grid(f, 0, 1, lip, m)
			if r.Lower > exact+1e-15 || r.Upper < exact-1e-15 {
				t.Errorf("n=%d m=%d: %v does not hold %v", n, m, r, exact)
			}
			if gap := r.Upper - r.Lower; gap > lip/float64(m)/2+1e-15 {
				t.Errorf("n=%d m=%d: gap %v > Lh/2", n, m, gap)
			}
			if r.Evals != m+1 {
				t.Errorf("n=%d m=%d: %d evaluations", n, m, r.Evals)
			}
		}
	}
}

// The sup norm of sin on [0, 3] is 1, at pi/2, and 1 is a Lipschitz constant.
func TestGridSine(t *testing.T) {
	r := Grid(math.Sin, 0, 3, 1, 300)
	if r.Lower > 1 || r.Upper < 1 || r.Upper-r.Lower > 0.005 {
		t.Errorf("%v", r)
	}
	if math.Abs(r.Arg-math.Pi/2) > 0.01 {
		t.Errorf("arg %v", r.Arg)
	}
}

// The adaptive method meets its tolerance with fewer values than a grid with
// the same gap, and with a hundred times fewer for tol = 1e-6.
func TestAdaptive(t *testing.T) {
	for _, n := range []int{1, 5, 20} {
		f, exact, lip := peak(n)
		for _, tol := range []float64{1e-3, 1e-6} {
			r := Adaptive(f, 0, 1, lip, tol)
			if r.Lower > exact+1e-15 || r.Upper < exact-1e-15 || r.Upper-r.Lower > tol {
				t.Errorf("n=%d tol=%g: %v, exact %v", n, tol, r, exact)
			}
			grid := int(math.Ceil(lip / (2 * tol)))
			if r.Evals > grid || (tol < 1e-5 && r.Evals*100 > grid) {
				t.Errorf("n=%d tol=%g: %d values against %d", n, tol, r.Evals, grid)
			}
			t.Logf("n=%d tol=%g: %d values, grid %d, [%.9f, %.9f]", n, tol, r.Evals, grid, r.Lower, r.Upper)
		}
	}
}

// A uniform distance: the partial sums s_n of sum cos(kx)/k^2 on [0, 2pi]
// against the closed form pi^2/6 - pi x/2 + x^2/4. The M-test bounds the
// distance by sum_{k>n} 1/k^2 < 1/n, and the distance is equal to this tail,
// at x = 0.
func TestSeriesDistance(t *testing.T) {
	limit := func(x float64) float64 { return math.Pi*math.Pi/6 - math.Pi*x/2 + x*x/4 }
	for _, n := range []int{2, 5, 10} {
		diff := func(x float64) float64 {
			s := 0.0
			for k := 1; k <= n; k++ {
				s += math.Cos(float64(k)*x) / float64(k*k)
			}
			return s - limit(x)
		}
		// |d/dx| <= sum_{k<=n} 1/k + |x/2 - pi/2| <= H_n + pi/2.
		lip := math.Pi / 2
		for k := 1; k <= n; k++ {
			lip += 1 / float64(k)
		}
		r := Adaptive(diff, 0, 2*math.Pi, lip, 1e-6)
		tail := math.Pi * math.Pi / 6
		for k := 1; k <= n; k++ {
			tail -= 1 / float64(k*k)
		}
		if math.Abs(r.Lower-tail) > 1e-6 || r.Upper < tail-1e-12 {
			t.Errorf("n=%d: %v, tail %v", n, r, tail)
		}
		t.Logf("n=%d: [%.7f, %.7f], tail %.7f, %d values", n, r.Lower, r.Upper, tail, r.Evals)
	}
}
