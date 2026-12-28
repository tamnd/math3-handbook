package extension

import (
	"math"
	"math/cmplx"
	"math/rand"
	"testing"
)

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol {
		t.Errorf("%s is %v, want %v", name, got, want)
	}
}

func TestFunctions(t *testing.T) {
	near(t, "h(1)", H(1), 1, 1e-14)
	near(t, "g(1)", G(1), 0.5413, 5e-5)
	near(t, "h(2)", H(2), -0.1269, 5e-5)
	near(t, "g(2)", G(2), -0.2723, 5e-5)
	near(t, "h(4)", H(4), -1.1047, 5e-5)
	near(t, "g(4)", G(4), -1.1232, 5e-5)
	near(t, "h(10)", H(10), -2.19723, 5e-6)
	near(t, "g(10)", G(10), -2.19728, 5e-6)
	for _, x := range []float64{0.5, 1, 2, 4, 8} {
		near(t, "the product", Identity(x, 1e-3), 1, 1e-4)
	}
}

func TestAnnulus(t *testing.T) {
	for _, c := range []struct{ r, c2, k, quot float64 }{
		{0.2, 4.76261, 4.76297, 0.99992},
		{0.1, 4.64677, 4.66085, 0.99698},
		{0.01, 10.40608, 12.89817, 0.80679},
	} {
		a := math.Sqrt(c.r)
		c2, k := Capacity2(c.r, a), PiKernel(c.r, a)
		near(t, "the capacity squared", c2, c.c2, 5e-6)
		near(t, "the kernel", k, c.k, 5e-6)
		near(t, "the quotient", c2/k, c.quot, 5e-6)
	}
	// Suita's inequality, and the symmetry of the annulus under z -> r/z.
	for r := 0.02; r < 0.9; r += 0.07 {
		for i := 1; i < 20; i++ {
			x := math.Pow(r, float64(i)/20)
			c2 := Capacity2(r, x)
			if c2 > PiKernel(r, x)*(1+1e-12) {
				t.Errorf("Suita's inequality fails for r = %v, |a| = %v", r, x)
			}
			if d := Capacity2(r, r/x) * r * r / (x * x * x * x) / c2; math.Abs(d-1) > 1e-11 {
				t.Errorf("no symmetry for r = %v, |a| = %v", r, x)
			}
		}
	}
	// For small r the quotient is close to 2 sqrt(r) log(1/r).
	for _, r := range []float64{1e-6, 1e-8} {
		a := math.Sqrt(r)
		q := Capacity2(r, a) / PiKernel(r, a)
		near(t, "the quotient for small r", q/(2*a*math.Log(1/r)), 1, 50*a)
	}
}

func TestCusp(t *testing.T) {
	volume := math.Pi * math.Pi * (1 - 1.0/1024)
	near(t, "the volume of the shell", Shell(1e-9), volume, 1e-5)
	// The first shell against a mean over random points.
	rnd := rand.New(rand.NewSource(12))
	point := func(r float64) complex128 {
		return cmplx.Rect(r*math.Sqrt(rnd.Float64()), 2*math.Pi*rnd.Float64())
	}
	const n = 1 << 21
	var sum float64
	for range n {
		z, w := point(1), point(1)
		if cmplx.Abs(z) >= 1.0/8 || cmplx.Abs(w) >= 1.0/4 {
			sum += 1 / math.Sqrt(cmplx.Abs(z*z-w*w*w))
		}
	}
	near(t, "the shell for c = 1/2", Shell(0.5)/(math.Pi*math.Pi*sum/n), 1, 3e-3)
	// Bounded, linear and exponential growth.
	near(t, "the limit for c = 1.2", Cusp(1.2, 60)/Shell(1.2), 1/(1-math.Exp2(-2.8)), 1e-12)
	near(t, "50 shells for c = 5/3", Cusp(5.0/3, 50)/Shell(5.0/3), 50, 1e-9)
	near(t, "the growth for c = 1.8", Cusp(1.8, 50)/Cusp(1.8, 49), math.Exp2(0.8), 1e-9)
}
