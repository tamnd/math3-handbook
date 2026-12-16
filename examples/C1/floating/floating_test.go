package floating

import (
	"fmt"
	"math"
	"math/big"
	"math/rand"
	"testing"
)

// exactSum adds the terms in big.Float with enough bits to be exact for
// terms in [-1, 1] and n below 2^20, and rounds the result once.
func exactSum(x []float64) float64 {
	s := new(big.Float).SetPrec(2200)
	for _, xi := range x {
		s.Add(s, new(big.Float).SetPrec(2200).SetFloat64(xi))
	}
	f, _ := s.Float64()
	return f
}

func absSum(x []float64) float64 {
	s := 0.0
	for _, xi := range x {
		s += math.Abs(xi)
	}
	return s
}

func TestUlp(t *testing.T) {
	cases := []struct{ x, want float64 }{
		{1, 0x1p-52}, {1.5, 0x1p-52}, {2, 0x1p-51}, {0.75, 0x1p-53},
		{0, 0x1p-1074}, {0x1p-1030, 0x1p-1074}, {1e300, 0x1p944},
		{math.MaxFloat64, 0x1p971},
	}
	for _, c := range cases {
		if got := Ulp(c.x); got != c.want {
			t.Errorf("Ulp(%g) = %g, want %g", c.x, got, c.want)
		}
	}
}

func TestSumsAgainstBounds(t *testing.T) {
	rng := rand.New(rand.NewSource(7))
	for _, n := range []int{10, 1000, 1000000} {
		x := make([]float64, n)
		for i := range x {
			x[i] = rng.Float64()
			if i%3 == 0 {
				x[i] = -x[i]
			}
		}
		s, a := exactSum(x), absSum(x)
		if e := math.Abs(SumRecursive(x) - s); e > Gamma(n-1)*a {
			t.Errorf("n=%d: recursive error %g above gamma_(n-1) sum|x| = %g", n, e, Gamma(n-1)*a)
		}
		k := int(math.Ceil(math.Log2(float64(n)))) + 8
		if e := math.Abs(SumPairwise(x) - s); e > Gamma(k)*a {
			t.Errorf("n=%d: pairwise error %g above its bound %g", n, e, Gamma(k)*a)
		}
		if e := math.Abs(SumKahan(x) - s); e > (2*U+float64(n)*U*U*4)*a+U*math.Abs(s) {
			t.Errorf("n=%d: Kahan error %g above 2u sum|x|", n, e)
		}
	}
}

func TestKahanIsExactOnHardSum(t *testing.T) {
	// 1 followed by many terms of size u: recursive summation loses all of
	// them, Kahan keeps them.
	x := []float64{1}
	for i := 0; i < 1000; i++ {
		x = append(x, U)
	}
	if SumRecursive(x) != 1 {
		t.Errorf("recursive summation kept the small terms")
	}
	want := exactSum(x)
	if got := SumKahan(x); got != want {
		t.Errorf("Kahan sum %v, want %v", got, want)
	}
}

// smallRoot returns the root of smaller size of x^2 + b x + 1 to full
// precision.
func smallRoot(b float64) float64 {
	const prec = 400
	bb := new(big.Float).SetPrec(prec).SetFloat64(b)
	d := new(big.Float).SetPrec(prec).Mul(bb, bb)
	d.Sub(d, new(big.Float).SetPrec(prec).SetInt64(4))
	d.Sqrt(d)
	r := new(big.Float).SetPrec(prec).Neg(bb)
	r.Add(r, d)
	r.Quo(r, new(big.Float).SetPrec(prec).SetInt64(2))
	f, _ := r.Float64()
	return f
}

func TestQuadratic(t *testing.T) {
	for _, b := range []float64{3, 1e2, 1e4, 1e6, 1e8, 1e12} {
		_, r := Quadratic(1, b, 1)
		want := smallRoot(b)
		if e := math.Abs((r - want) / want); e > 4*U {
			t.Errorf("b=%g: stable root %v, want %v", b, r, want)
		}
	}
	_, r := QuadraticNaive(1, 1e8, 1)
	if e := math.Abs((r - smallRoot(1e8)) / smallRoot(1e8)); e < 0.1 {
		t.Errorf("the school formula should lose the small root for b = 1e8")
	}
}

func TestRecurrences(t *testing.T) {
	b := Backward(20, 60)
	f := Forward(20)
	// 1/(n+2) < I_n < 1/(n+1) for n >= 1.
	for n := 1; n <= 20; n++ {
		if !(b[n] > 1/float64(n+2) && b[n] < 1/float64(n+1)) {
			t.Errorf("backward I_%d = %g out of (1/(n+2), 1/(n+1))", n, b[n])
		}
	}
	if math.Abs(f[20]) < 1 {
		t.Errorf("forward I_20 = %g should be far off", f[20])
	}
	if math.Abs(b[0]-(1-math.Exp(-1))) > 2*U {
		t.Errorf("backward I_0 = %v", b[0])
	}
}

// binom9 returns the coefficients of (x - 2)^9, lowest first.
func binom9() []float64 {
	a := make([]float64, 10)
	c := 1.0
	for k := 0; k <= 9; k++ {
		a[k] = c * math.Pow(-2, float64(9-k))
		c = c * float64(9-k) / float64(k+1)
	}
	return a
}

func TestHornerBound(t *testing.T) {
	a := binom9()
	for i := 0; i <= 400; i++ {
		x := 1.92 + 0.16*float64(i)/400
		p, bound := Horner(a, x)
		exact := math.Pow(x-2, 9) // x - 2 is exact by Sterbenz's lemma
		if math.Abs(p-exact) > bound {
			t.Fatalf("x=%v: error %g above the running bound %g", x, math.Abs(p-exact), bound)
		}
		var sum float64
		for k, ak := range a {
			sum += math.Abs(ak) * math.Pow(math.Abs(x), float64(k))
		}
		if bound > Gamma(18)*sum {
			t.Fatalf("x=%v: running bound %g above the a priori bound %g", x, bound, Gamma(18)*sum)
		}
	}
}

func Example() {
	a, b := 0.1, 0.2 // variables: Go adds constants exactly
	fmt.Println(a+b == 0.3, a+b)
	fmt.Println(Ulp(1), Ulp(1e16), Ulp(0))
	x := []float64{1}
	for i := 0; i < 1000; i++ {
		x = append(x, U)
	}
	fmt.Printf("%.17g %.17g %.17g\n", SumRecursive(x), SumPairwise(x), SumKahan(x))
	_, naive := QuadraticNaive(1, 1e8, 1)
	_, stable := Quadratic(1, 1e8, 1)
	fmt.Println(naive, stable)
	p, bound := Horner(binom9(), 2.01)
	fmt.Printf("%.3e %.3e %.3e\n", p, bound, math.Pow(0.01, 9))
	// Output:
	// false 0.30000000000000004
	// 2.220446049250313e-16 2 5e-324
	// 1 1.0000000000001106 1.000000000000111
	// -7.450580596923828e-09 -1e-08
	// -3.752e-12 2.971e-11 1.000e-18
}

func ExampleForward() {
	f, b := Forward(25), Backward(25, 60)
	for _, n := range []int{0, 5, 10, 15, 17, 18, 19, 20, 25} {
		fmt.Printf("%2d  %14.6e  %.16f\n", n, f[n], b[n])
	}
	// Output:
	//  0    6.321206e-01  0.6321205588285577
	//  5    1.455329e-01  0.1455329405730786
	// 10    8.387707e-02  0.0838770701033942
	// 15    5.903379e-02  0.0590175408792978
	// 17    5.719187e-02  0.0527711191689948
	// 18   -2.945367e-02  0.0501198549580943
	// 19    1.559620e+00  0.0477227557962091
	// 20   -3.019239e+01  0.0455448840758181
	// 25    1.927850e+08  0.0370862144237392
}

func ExampleVarianceOnePass() {
	for _, c := range []float64{1e8, 1e9} {
		x := []float64{c + 4, c + 7, c + 13, c + 16}
		fmt.Println(VarianceOnePass(x), VarianceTwoPass(x))
	}
	// Output:
	// 29.333333333333332 30
	// -170.66666666666666 30
}
