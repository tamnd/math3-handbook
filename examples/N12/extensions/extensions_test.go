package extensions

import (
	"math"
	"testing"
)

// round returns x rounded to d decimals.
func round(x float64, d int) float64 {
	p := math.Pow(10, float64(d))
	return math.Round(x*p) / p
}

// want fails unless x rounds to w at d decimals.
func want(t *testing.T, name string, x float64, d int, w float64) {
	t.Helper()
	if round(x, d) != w {
		t.Errorf("%s = %.*f, want %.*f", name, d+3, x, d, w)
	}
}

// Section 2.6: the parameter 0 gives the Neumann eigenvalues 0, pi^2, 4 pi^2.
func TestRobinNeumann(t *testing.T) {
	l := RobinEigenvalues(0, 3, 0.01)
	for k := 0; k < 3; k++ {
		want(t, "Neumann", l[k], 6, round(float64(k*k)*math.Pi*math.Pi, 6))
	}
}

// Section 2.6: the table of the first three Robin eigenvalues.
func TestRobinTable(t *testing.T) {
	table := map[float64][3]float64{
		-10: {-100.0181, -99.9818, 15.0716},
		-3:  {-10.5212, -6.6341, 27.4984},
		-1:  {-2.3821, 5.4341, 35.4046},
		0:   {0, 9.8696, 39.4784},
		1:   {1.7071, 13.4924, 43.3572},
		10:  {6.9047, 28.1677, 65.0787},
		100: {9.4865, 37.9473, 85.3867},
	}
	for h, w := range table {
		l := RobinEigenvalues(h, 3, 0.01)
		for k := 0; k < 3; k++ {
			want(t, "lambda", l[k], 4, w[k])
		}
	}
}

// Section 2.6: lambda_2 crosses 0 at h = -2, and the eigenvalues increase
// with h on the 41 values of exr:sadj-robin-compute.
func TestRobinMonotone(t *testing.T) {
	want(t, "lambda_2(-2)", RobinEigenvalues(-2, 3, 0.01)[1], 8, 0)
	prev := RobinEigenvalues(-10, 3, 0.01)
	for i := 1; i <= 40; i++ {
		cur := RobinEigenvalues(-10+0.5*float64(i), 3, 0.01)
		for k := 0; k < 3; k++ {
			if cur[k] <= prev[k] {
				t.Errorf("lambda_%d does not increase at h = %g", k+1, -10+0.5*float64(i))
			}
		}
		prev = cur
	}
}

// exr:sadj-robin-compute: large parameters approach the Dirichlet values
// (k pi)^2, with h (1 - lambda_k / (k pi)^2) near 4; for negative h the
// first two eigenvalues are near -h^2 and the third tends to pi^2.
func TestRobinLimits(t *testing.T) {
	for _, c := range []struct {
		h float64
		w [3]float64
	}{
		{1000, [3]float64{9.8302, 39.3210, 88.4722}},
		{10000, [3]float64{9.8657, 39.4626, 88.7909}},
		{-20, [3]float64{-400.0000, -400.0000, 12.1578}},
		{-40, [3]float64{-1600.0000, -1600.0000, 10.9332}},
	} {
		l := RobinEigenvalues(c.h, 3, 0.01)
		for k := 0; k < 3; k++ {
			want(t, "lambda", l[k], 4, c.w[k])
		}
	}
	l := RobinEigenvalues(10000, 3, 0.01)
	for k := 0; k < 3; k++ {
		d := float64((k+1)*(k+1)) * math.Pi * math.Pi
		want(t, "h (1 - lambda/(k pi)^2)", 10000*(1-l[k]/d), 3, 3.999)
	}
}

// Section 2.8: the table of Weyl's circles for z = i, alpha = 0 and
// N = 4000 b, and the limit point -omega = (-1 + i)/sqrt 2 for q = 0.
func TestWeylCircles(t *testing.T) {
	zero := func(x float64) float64 { return 0 }
	quartic := func(x float64) float64 { return -x * x * x * x }
	for _, c := range []struct {
		b              float64
		c0re, c0im, r0 float64
		c4re, c4im, r4 float64
	}{
		{1, -1.5095, 1.7423, 1.4929, -1.5119, 1.7661, 1.5167},
		{2, -0.8219, 0.6562, 0.1741, -0.9349, 0.8318, 0.3761},
		{3, -0.6987, 0.6807, 0.0396, -0.9059, 0.7899, 0.3010},
		{6, -0.7075, 0.7072, 0.0006, -0.8825, 0.7635, 0.2437},
	} {
		n := int(4000 * c.b)
		m, r := WeylCircle(zero, 1i, 0, c.b, n)
		want(t, "Re c, q = 0", real(m), 4, c.c0re)
		want(t, "Im c, q = 0", imag(m), 4, c.c0im)
		want(t, "r, q = 0", r, 4, c.r0)
		m, r = WeylCircle(quartic, 1i, 0, c.b, n)
		want(t, "Re c, q = -x^4", real(m), 4, c.c4re)
		want(t, "Im c, q = -x^4", imag(m), 4, c.c4im)
		want(t, "r, q = -x^4", r, 4, c.r4)
	}
	m, r := WeylCircle(func(x float64) float64 { return 0 }, 1i, 0, 12, 48000)
	if r > 1e-6 {
		t.Errorf("radius at b = 12 is %g, want < 1e-6", r)
	}
	want(t, "Re m, q = 0", real(m), 6, round(-1/math.Sqrt2, 6))
	want(t, "Im m, q = 0", imag(m), 6, round(1/math.Sqrt2, 6))
}
