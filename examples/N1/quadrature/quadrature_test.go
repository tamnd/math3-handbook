package quadrature

import (
	"fmt"
	"math"
	"testing"
)

func inv(x float64) float64 { return 1 / x }

// The bounds of the trapezoidal and Simpson theorems for 1/x on [1, 2], where
// the second derivative is at most 2 and the fourth at most 24 in absolute value.
func TestErrorBounds(t *testing.T) {
	for n := 2; n <= 256; n *= 2 {
		h := 1 / float64(n)
		if e := math.Abs(Trapezoid(inv, 1, 2, n) - math.Ln2); e > h*h*2/12 {
			t.Errorf("T_%d: error %g above the bound", n, e)
		}
		if e := math.Abs(Simpson(inv, 1, 2, n) - math.Ln2); e > h*h*h*h*24/180 {
			t.Errorf("S_%d: error %g above the bound", n, e)
		}
	}
}

// Halving h divides the error by about 4 for T_n and by about 16 for S_n.
func TestRates(t *testing.T) {
	for n := 8; n <= 64; n *= 2 {
		rt := (Trapezoid(inv, 1, 2, n) - math.Ln2) / (Trapezoid(inv, 1, 2, 2*n) - math.Ln2)
		rs := (Simpson(inv, 1, 2, n) - math.Ln2) / (Simpson(inv, 1, 2, 2*n) - math.Ln2)
		if math.Abs(rt-4) > 0.01 || math.Abs(rs-16) > 0.5 {
			t.Errorf("n = %d: ratios %v and %v", n, rt, rs)
		}
	}
}

// T_n is exact for linear functions and S_n for cubics.
func TestExact(t *testing.T) {
	lin := func(x float64) float64 { return 3*x - 1 }
	cub := func(x float64) float64 { return x*x*x - 2*x*x + 5 }
	if e := Trapezoid(lin, 0, 2, 3) - 4; math.Abs(e) > 1e-14 {
		t.Errorf("linear: error %g", e)
	}
	if e := Simpson(cub, 0, 2, 2) - (4 - 16.0/3 + 10); math.Abs(e) > 1e-14 {
		t.Errorf("cubic: error %g", e)
	}
}

// The first two columns of the table are the trapezoidal and Simpson values.
func TestRomberg(t *testing.T) {
	R := Romberg(inv, 1, 2, 5)
	for k := 0; k <= 5; k++ {
		if T := Trapezoid(inv, 1, 2, 1<<k); math.Abs(R[k][0]-T) > 1e-15 {
			t.Errorf("R[%d][0] = %v, T = %v", k, R[k][0], T)
		}
		if k >= 1 {
			if S := Simpson(inv, 1, 2, 1<<k); math.Abs(R[k][1]-S) > 1e-15 {
				t.Errorf("R[%d][1] = %v, S = %v", k, R[k][1], S)
			}
		}
	}
	if e := math.Abs(R[5][5] - math.Ln2); e > 1e-11 {
		t.Errorf("R[5][5] error %g", e)
	}
}

func ExampleTrapezoid() {
	for n := 2; n <= 32; n *= 2 {
		T, S := Trapezoid(inv, 1, 2, n), Simpson(inv, 1, 2, n)
		fmt.Printf("n=%d  %.10f  %.1e  %.10f  %.1e\n", n, T, T-math.Ln2, S, S-math.Ln2)
	}
	// Output:
	// n=2  0.7083333333  1.5e-02  0.6944444444  1.3e-03
	// n=4  0.6970238095  3.9e-03  0.6932539683  1.1e-04
	// n=8  0.6941218504  9.7e-04  0.6931545307  7.4e-06
	// n=16  0.6933912022  2.4e-04  0.6931476528  4.7e-07
	// n=32  0.6932082083  6.1e-05  0.6931472103  3.0e-08
}

func ExampleRomberg() {
	for k, row := range Romberg(inv, 1, 2, 4) {
		fmt.Print(k)
		for _, v := range row {
			fmt.Printf("  %.10f", v)
		}
		fmt.Println()
	}
	// Output:
	// 0  0.7500000000
	// 1  0.7083333333  0.6944444444
	// 2  0.6970238095  0.6932539683  0.6931746032
	// 3  0.6941218504  0.6931545307  0.6931479015  0.6931474776
	// 4  0.6933912022  0.6931476528  0.6931471943  0.6931471831  0.6931471819
}
