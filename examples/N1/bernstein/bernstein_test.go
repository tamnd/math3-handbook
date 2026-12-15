package bernstein

import (
	"math"
	"testing"
)

func abs(x float64) float64 { return math.Abs(x - 0.5) }

// binomial returns C(n, k) as a float64.
func binomial(n, k int) float64 {
	c := 1.0
	for i := 1; i <= k; i++ {
		c = c * float64(n-k+i) / float64(i)
	}
	return c
}

// direct sums f(k/n) C(n, k) x^k (1-x)^(n-k), the definition of B_n f.
func direct(f func(float64) float64, n int, x float64) float64 {
	s := 0.0
	for k := 0; k <= n; k++ {
		s += f(float64(k)/float64(n)) * binomial(n, k) * math.Pow(x, float64(k)) * math.Pow(1-x, float64(n-k))
	}
	return s
}

func TestEvalMatchesDefinition(t *testing.T) {
	f := func(x float64) float64 { return math.Abs(x-0.5) + x*x*x }
	for _, n := range []int{1, 2, 5, 20} {
		c := Values(f, n)
		for j := 0; j <= 50; j++ {
			x := float64(j) / 50
			if d := math.Abs(Eval(c, x) - direct(f, n, x)); d > 1e-13 {
				t.Errorf("n=%d x=%g: de Casteljau and the definition differ by %g", n, x, d)
			}
		}
	}
}

func TestLinearExact(t *testing.T) {
	// B_n 1 = 1 and B_n x = x, the first two identities of lem:fs-bernstein-moments
	f := func(x float64) float64 { return 2*x - 3 }
	for _, n := range []int{1, 3, 10, 100} {
		if e, _ := UniformError(f, n, 1000); e > 1e-13 {
			t.Errorf("n=%d: error %g for a linear function", n, e)
		}
	}
}

func TestSquareError(t *testing.T) {
	// B_n x^2 = x^2 + x(1-x)/n, so the uniform error is 1/(4n), at x = 1/2
	sq := func(x float64) float64 { return x * x }
	for _, n := range []int{5, 20, 80, 320} {
		c := Values(sq, n)
		for j := 0; j <= 200; j++ {
			x := float64(j) / 200
			want := x * (1 - x) / float64(n)
			if d := Eval(c, x) - x*x; math.Abs(d-want) > 1e-14 {
				t.Errorf("n=%d x=%g: B_n x^2 - x^2 = %g, want %g", n, x, d, want)
			}
		}
		e, at := UniformError(sq, n, 1000)
		if math.Abs(e-1/(4*float64(n))) > 1e-14 || at != 0.5 {
			t.Errorf("n=%d: error %g at %g, want %g at 0.5", n, e, at, 1/(4*float64(n)))
		}
	}
}

func TestAbsError(t *testing.T) {
	// For even n the error of |x - 1/2| is largest at 1/2, where it is C(n, n/2)/2^(n+1).
	// n = 5 is odd; its error 3/16 is also at 1/2.
	want := map[int]float64{5: 3.0 / 16, 20: binomial(20, 10) / math.Pow(2, 21), 80: binomial(80, 40) / math.Pow(2, 81),
		320: binomial(320, 160) / math.Pow(2, 321)}
	t.Logf("%5s %12s %12s %12s", "n", "error", "at x", "1/sqrt(2pi n)")
	for _, n := range []int{5, 20, 80, 320} {
		e, at := UniformError(abs, n, 2000)
		if math.Abs(e-want[n]) > 1e-12 || at != 0.5 {
			t.Errorf("n=%d: error %g at %g, want %g at 0.5", n, e, at, want[n])
		}
		t.Logf("%5d %12.7f %12.4f %12.7f", n, e, at, 1/math.Sqrt(2*math.Pi*float64(n)))
	}
}

func TestConvexCombination(t *testing.T) {
	// for x in [0, 1] each round takes means, so B_n f(x) lies between the smallest and the largest f(k/n)
	f := func(x float64) float64 { return math.Abs(x - 0.3) }
	c := Values(f, 40)
	for j := 0; j <= 100; j++ {
		v := Eval(c, float64(j)/100)
		if v < 0 || v > 0.7+1e-15 {
			t.Errorf("x=%g: value %g outside [0, 0.7]", float64(j)/100, v)
		}
	}
}
