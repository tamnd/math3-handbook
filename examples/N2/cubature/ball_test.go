package cubature

import (
	"fmt"
	"math"
	"math/rand/v2"
	"testing"
)

// ballVolume returns the volume of the unit ball in R^n from the recursion
// omega_n = (2 pi / n) omega_(n-2), with omega_0 = 1 and omega_1 = 2.
func ballVolume(n int) float64 {
	// region ballvolume
	w := 1.0 // omega_0
	if n%2 == 1 {
		w = 2 // omega_1
	}
	for k := 2 + n%2; k <= n; k += 2 {
		w *= 2 * math.Pi / float64(k)
	}
	return w
	// endregion
}

func TestBallVolume(t *testing.T) {
	for n := 0; n <= 30; n++ {
		g := math.Pow(math.Pi, float64(n)/2) / math.Gamma(float64(n)/2+1)
		if w := ballVolume(n); math.Abs(w-g) > 1e-13*g {
			t.Errorf("n=%d: recursion %v, gamma formula %v", n, w, g)
		}
	}
}

// The solution of exr:cov-ball-monte-carlo: Monte Carlo estimates of the
// volume of the unit ball in R^n from points in the cube [-1, 1]^n.
func Example_ballMonteCarlo() {
	// region ballmc
	ball := func(x []float64) float64 {
		s := 0.0
		for _, xi := range x {
			s += xi * xi
		}
		if s <= 1 {
			return 1
		}
		return 0
	}
	r := rand.New(rand.NewPCG(5, 6))
	const N = 1_000_000
	for _, n := range []int{2, 4, 6, 8, 10, 12, 20} {
		a, b := make([]float64, n), make([]float64, n)
		for i := range n {
			a[i], b[i] = -1, 1
		}
		est, se := MonteCarlo(ball, a, b, N, r)
		w := ballVolume(n)
		fmt.Printf("n=%-2d  %.4f +- %.4f  exact %.4f  error %+5.1f%%  se/exact %4.1f%%\n",
			n, est, se, w, 100*(est-w)/w, 100*se/w)
	}
	// endregion

	// Output:
	// n=2   3.1413 +- 0.0016  exact 3.1416  error  -0.0%  se/exact  0.1%
	// n=4   4.9395 +- 0.0074  exact 4.9348  error  +0.1%  se/exact  0.1%
	// n=6   5.1301 +- 0.0174  exact 5.1677  error  -0.7%  se/exact  0.3%
	// n=8   4.0438 +- 0.0319  exact 4.0587  error  -0.4%  se/exact  0.8%
	// n=10  2.5887 +- 0.0514  exact 2.5502  error  +1.5%  se/exact  2.0%
	// n=12  1.3189 +- 0.0735  exact 1.3353  error  -1.2%  se/exact  5.5%
	// n=20  0.0000 +- 0.0000  exact 0.0258  error -100.0%  se/exact  0.0%
}
