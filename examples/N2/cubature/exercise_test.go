package cubature

import (
	"fmt"
	"math"
	"math/rand/v2"
)

// The solution of exr:mult-cubature-compute, part 1: the Gaussian bump on the
// unit disc, extended by 0 to the square [-1, 1]^2.
func Example_gaussDisc() {
	bump := func(x []float64) float64 {
		r2 := x[0]*x[0] + x[1]*x[1]
		if r2 > 1 {
			return 0
		}
		return math.Exp(-r2)
	}
	exact := math.Pi * (1 - math.Exp(-1))
	a, b := []float64{-1, -1}, []float64{1, 1}
	r := rand.New(rand.NewPCG(3, 4))
	for _, k := range []int{10, 30, 100, 300, 1000} {
		N := k * k
		t, w := MidpointRule(k)
		M := Product(bump, a, b, t, w)
		est, se := MonteCarlo(bump, a, b, N, r)
		fmt.Printf("N=%-7d  %+.5f  %+.5f  %.5f\n", N, M-exact, est-exact, se)
	}
	// Output:
	// N=100      +0.02273  +0.04705  0.12548
	// N=900      +0.01498  +0.06236  0.04192
	// N=10000    +0.00089  +0.00793  0.01217
	// N=90000    +0.00004  -0.00251  0.00407
	// N=1000000  +0.00009  +0.00084  0.00122
}

// The solution of exr:mult-cubature-compute, part 2: e^(x1+...+x6) on the
// cube [0, 1]^6, with relative errors.
func Example_sixDimensions() {
	f := func(x []float64) float64 {
		s := 0.0
		for _, v := range x {
			s += v
		}
		return math.Exp(s)
	}
	exact := math.Pow(math.E-1, 6)
	a := make([]float64, 6)
	b := []float64{1, 1, 1, 1, 1, 1}
	r := rand.New(rand.NewPCG(5, 6))
	for k := 2; k <= 6; k++ {
		N := k * k * k * k * k * k
		t, w := MidpointRule(k)
		M := Product(f, a, b, t, w)
		est, se := MonteCarlo(f, a, b, N, r)
		fmt.Printf("k=%d  N=%-6d  %+.4f  %+.4f  %.4f\n", k, N, (M-exact)/exact, (est-exact)/exact, se/exact)
	}
	// Output:
	// k=2  N=64      -0.0605  -0.0735  0.0820
	// k=3  N=729     -0.0274  +0.0181  0.0291
	// k=4  N=4096    -0.0155  +0.0000  0.0119
	// k=5  N=15625   -0.0099  -0.0013  0.0061
	// k=6  N=46656   -0.0069  +0.0024  0.0036
}
