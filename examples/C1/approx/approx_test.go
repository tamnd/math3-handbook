package approx

import (
	"fmt"
	"math"
	"testing"
)

func TestChebyshevCos(t *testing.T) {
	for _, th := range []float64{0, 0.3, 1, 2.5, math.Pi} {
		T := ChebyshevT(20, math.Cos(th))
		for n, v := range T {
			if math.Abs(v-math.Cos(float64(n)*th)) > 1e-13 {
				t.Errorf("T_%d(cos %g) = %g, want %g", n, th, v, math.Cos(float64(n)*th))
			}
		}
	}
}

func TestLegendre(t *testing.T) {
	for _, x := range []float64{-0.7, 0.2, 1} {
		P := Legendre(5, x)
		if math.Abs(P[2]-(3*x*x-1)/2) > 1e-15 || math.Abs(P[3]-(5*x*x*x-3*x)/2) > 1e-15 {
			t.Errorf("P_2, P_3 at %g: %g %g", x, P[2], P[3])
		}
	}
	if P := Legendre(30, 1); math.Abs(P[30]-1) > 1e-14 {
		t.Errorf("P_30(1) = %g", P[30])
	}
}

func TestCoeffsExact(t *testing.T) {
	// 0.5 T_1 + T_3 - 2 T_5 is a polynomial of degree 5, so its interpolant of degree 8 is itself
	f := func(x float64) float64 {
		T := ChebyshevT(5, x)
		return 0.5*T[1] + T[3] - 2*T[5]
	}
	c := Coeffs(f, 8)
	want := []float64{0, 0.5, 0, 1, 0, -2, 0, 0, 0}
	for k := range c {
		if math.Abs(c[k]-want[k]) > 1e-14 {
			t.Errorf("c_%d = %g, want %g", k, c[k], want[k])
		}
	}
	for _, x := range []float64{-1, -0.3, 0.6} {
		if math.Abs(Clenshaw(c, x)-f(x)) > 1e-14 {
			t.Errorf("Clenshaw at %g: %g, want %g", x, Clenshaw(c, x), f(x))
		}
	}
}

func TestRemezCubic(t *testing.T) {
	// the best line for x^3 on [0, 1] is x - 1/(3 sqrt 3), with error 1/(3 sqrt 3)
	c, lev, maxErr := Remez(func(x float64) float64 { return x * x * x }, 1, 0, 1, 30, 1e-12)
	E := 1 / (3 * math.Sqrt(3))
	if math.Abs(math.Abs(lev)-E) > 1e-10 || math.Abs(maxErr-E) > 1e-10 {
		t.Errorf("errors %g %g, want %g", lev, maxErr, E)
	}
	for _, x := range []float64{0, 0.5, 1} {
		if p := EvalOn(c, 0, 1, x); math.Abs(p-(x-E)) > 1e-9 {
			t.Errorf("p(%g) = %g, want %g", x, p, x-E)
		}
	}
}

func TestRemezExp(t *testing.T) {
	// the best line for e^x on [0, 1] has slope e - 1 and touches the error E at 0, log(e - 1) and 1
	m := math.E - 1
	E := 1 - (math.E-m*math.Log(m))/2
	_, lev, maxErr := Remez(math.Exp, 1, 0, 1, 30, 1e-12)
	if math.Abs(math.Abs(lev)-E) > 1e-10 || math.Abs(maxErr-E) > 1e-10 {
		t.Errorf("errors %g %g, want %g", lev, maxErr, E)
	}
}

// The error E_n of the best approximation of e^x on [-1, 1], the largest error of the interpolant at the n+1
// Chebyshev points, and their ratio, for n = 1, ..., 8.
func Example() {
	for n := 1; n <= 8; n++ {
		_, _, en := Remez(math.Exp, n, -1, 1, 50, 1e-13)
		c := Coeffs(math.Exp, n)
		ip := 0.0
		for k := 0; k <= 4000; k++ {
			x := -1 + float64(k)/2000
			ip = math.Max(ip, math.Abs(math.Exp(x)-Clenshaw(c, x)))
		}
		fmt.Printf("%d  %.4e  %.4e  %.3f\n", n, en, ip, ip/en)
	}
	// Output:
	// 1  2.7880e-01  5.5760e-01  2.000
	// 2  4.5017e-02  7.8526e-02  1.744
	// 3  5.5284e-03  1.0880e-02  1.968
	// 4  5.4667e-04  1.0660e-03  1.950
	// 5  4.5206e-05  8.9592e-05  1.982
	// 6  3.2109e-06  6.3634e-06  1.982
	// 7  1.9983e-07  3.9737e-07  1.989
	// 8  1.1064e-08  2.2030e-08  1.991
}
