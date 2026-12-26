package summability

import (
	"math"
	"testing"
)

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if !(math.Abs(got-want) <= tol) {
		t.Errorf("%s = %.16g, want %.16g within %.1e", name, got, want, tol)
	}
}

func sign(k int) float64 { return float64(1 - 2*(k%2)) }

// The sums of the first eleven terms of ln 2 and pi/4, and of their transforms.
func TestEulerSum(t *testing.T) {
	ln2, pi4 := make([]float64, 11), make([]float64, 11)
	plain := [2]float64{}
	for k := range ln2 {
		ln2[k], pi4[k] = sign(k)/float64(k+1), sign(k)/float64(2*k+1)
		plain[0] += ln2[k]
		plain[1] += pi4[k]
	}
	near(t, "partial sum of ln 2", plain[0], 0.7365, 5e-5)
	near(t, "partial error of pi/4", math.Abs(plain[1]-math.Pi/4), 0.0227, 5e-5)
	near(t, "error for ln 2", math.Abs(EulerSum(ln2)-math.Ln2), 3.79e-5, 5e-8)
	near(t, "error for pi/4", math.Abs(EulerSum(pi4)-math.Pi/4), 1.21658e-4, 5e-10)
	for n := 1; n <= 11; n++ {
		if e := math.Abs(EulerSum(ln2[:n]) - math.Ln2); e > math.Ldexp(1, -n) {
			t.Errorf("the error with %d terms is %g, more than 2^-%d", n, e, n)
		}
	}
	// the same number as the (E, 1) mean of 0, c_0, c_0 + c_1, ...
	s := append([]float64{0}, Partial(func(k int) float64 { return ln2[k] }, 11)...)
	near(t, "(E, 1) mean", Mean(Euler(1), s, 11), EulerSum(ln2), 1e-14)
}

// The means of 1 - 2 + 3 - 4 + ... with 999 and 1000 terms.
func TestCesaro(t *testing.T) {
	s := Partial(func(k int) float64 { return sign(k) * float64(k+1) }, 1000)
	near(t, "order 1, 999 terms", Mean(Cesaro(1), s, 998), 0.5005005, 5e-8)
	near(t, "order 1, 1000 terms", Mean(Cesaro(1), s, 999), 0, 1e-12)
	near(t, "order 2, 999 terms", Mean(Cesaro(2), s, 998), 0.25075075, 5e-9)
	near(t, "order 2, 1000 terms", Mean(Cesaro(2), s, 999), 0.25025025, 5e-9)
}

// The sum of (-2)^n is 1/3 by (E, 1): the factor of the error is -1/2.
func TestEulerGeometric(t *testing.T) {
	s := Partial(func(k int) float64 { return math.Pow(-2, float64(k)) }, 31)
	near(t, "(E, 1) mean of (-2)^n", Mean(Euler(1), s, 30), 1.0/3, 1e-7)
}

// Cesaro's means of order 1 are the means of Norlund with equal weights.
func TestNorlund(t *testing.T) {
	s := Partial(sign, 21)
	one := Norlund(func(int) float64 { return 1 })
	for n := 0; n <= 20; n++ {
		near(t, "Norlund", Mean(one, s, n), Mean(Cesaro(1), s, n), 1e-15)
	}
}

var etas = [3]func(x float64) float64{
	func(x float64) float64 { return math.Pow(1-x, 5) },
	func(x float64) float64 { return math.Pow(1-x*x, 5) },
	func(x float64) float64 {
		if x >= 1 {
			return 0
		}
		return math.Exp(1 - 1/(1-x*x))
	},
}

// The table of the sums of n eta(n/N) minus C N^2.
func TestSmoothSum(t *testing.T) {
	c := [3]float64{1.0 / 42, 1.0 / 12, 0.201826318838}
	id := func(x float64) float64 { return x }
	for N, row := range map[int][3]float64{
		10:  {-0.0825024, -0.0837660, -0.0922356},
		20:  {-0.0831251, -0.0834385, -0.0824962},
		100: {-0.0833250, -0.0833375, -0.0833342},
	} {
		x := float64(N)
		for i, want := range row {
			got := SmoothSum(id, etas[i], x, N) - c[i]*x*x
			near(t, "sum minus C N^2", got, want, 6e-8)
			if N == 100 {
				near(t, "the constant", got, -1.0/12, 1e-5)
			}
		}
	}
	exp := func(x float64) float64 { return math.Exp(-x) }
	near(t, "exponential, N = 10", SmoothSum(id, exp, 10, 600)-100, -0.0832916832, 5e-10)
	near(t, "exponential, N = 100", SmoothSum(id, exp, 100, 6000)-10000, -0.0833329167, 5e-10)
}

// The constant 1/120 of the sums of n^3, for eta(x) = (1 - x^2)^7.
func TestZetaMinus3(t *testing.T) {
	cube := func(x float64) float64 { return x * x * x }
	eta := func(x float64) float64 { return math.Pow(1-x*x, 7) }
	r := map[int]float64{}
	for N, want := range map[int]float64{10: 0.0086562, 20: 0.0084064, 40: 0.0083509} {
		x := float64(N)
		r[N] = SmoothSum(cube, eta, x, N) - x*x*x*x/144
		near(t, "sum minus N^4/144", r[N], want, 6e-8)
	}
	near(t, "from 20 and 40", (4*r[40]-r[20])/3, 0.0083324, 6e-8)
}
