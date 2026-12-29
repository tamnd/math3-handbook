package separation

import (
	"fmt"
	"math"
	"testing"
)

func TestOpeningGrowth(t *testing.T) {
	for n := 1; n <= 12; n++ {
		r := Opening(n)
		want := math.Sqrt(1 + math.Ldexp(1, 2*n)) // sqrt(1 + 4^N)
		if math.Abs(r.Norm-want) > 1e-9*want {
			t.Errorf("N=%d: norm %v, want %v", n, r.Norm, want)
		}
		if r.Ratio < 1 || r.Ratio > math.Sqrt(1.25)+1e-12 {
			t.Errorf("N=%d: norm/2^N = %v is outside [1, sqrt(5)/2]", n, r.Ratio)
		}
		if a := math.Atan(math.Ldexp(1, -n)); math.Abs(r.Angle-a) > 1e-9*a {
			t.Errorf("N=%d: angle %v, want arctan 2^-N = %v", n, r.Angle, a)
		}
		if math.Abs(math.Sin(r.Angle)*r.Norm-1) > 1e-9 {
			t.Errorf("N=%d: sin(angle) * norm = %v, want 1", n, math.Sin(r.Angle)*r.Norm)
		}
		if n > 1 {
			q := r.Norm / Opening(n-1).Norm
			if q < 1.8 || q > 2 {
				t.Errorf("N=%d: norm ratio %v is outside [1.8, 2]", n, q)
			}
		}
	}
}

func TestMinEigen(t *testing.T) {
	a := [][]float64{{2, 1, 0}, {1, 2, 1}, {0, 1, 2}}
	if got, want := minEigen(a), 2-math.Sqrt2; math.Abs(got-want) > 1e-12 {
		t.Errorf("minEigen = %v, want %v", got, want)
	}
}

func TestGap(t *testing.T) {
	for n := 0; n <= 20; n++ {
		want := math.Ldexp(1, -n) / math.Sqrt(3)
		if got := Gap(n, 200); math.Abs(got-want) > 1e-12*want {
			t.Errorf("Gap(%d) = %v, want %v", n, got, want)
		}
	}
}

func ExampleOpening() {
	for _, n := range []int{1, 2, 3, 6, 9, 12} {
		r := Opening(n)
		fmt.Printf("%2d %.6e %.6e %.6f\n", r.N, r.Angle, r.Norm, r.Ratio)
	}
	// Output:
	//  1 4.636476e-01 2.236068e+00 1.118034
	//  2 2.449787e-01 4.123106e+00 1.030776
	//  3 1.243550e-01 8.062258e+00 1.007782
	//  6 1.562373e-02 6.400781e+01 1.000122
	//  9 1.953123e-03 5.120010e+02 1.000002
	// 12 2.441406e-04 4.096000e+03 1.000000
}

func ExampleGap() {
	for _, n := range []int{1, 5, 10} {
		fmt.Printf("%2d %.6e\n", n, Gap(n, 200))
	}
	// Output:
	//  1 2.886751e-01
	//  5 1.804220e-02
	// 10 5.638186e-04
}
