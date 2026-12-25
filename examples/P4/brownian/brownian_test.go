package brownian

import (
	"math"
	"math/rand/v2"
	"testing"
)

func rng(seed uint64) *rand.Rand { return rand.New(rand.NewPCG(seed, 2026)) }

func near(t *testing.T, what string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol {
		t.Errorf("%s = %.6g, want %.6g within %g", what, got, want, tol)
	}
}

// The mean squared step over 1/16 agrees with 1/16 within 1 percent for each
// construction, over 10^5 paths.
func TestThreeConstructions(t *testing.T) {
	const paths, steps = 100000, 16
	r := rng(1)
	build := map[string]func() []float64{
		"walk": func() []float64 { return WalkPath(r, steps) },
		"levy": func() []float64 { return LevyPath(r, 4) },
		"wiener": func() []float64 {
			return WienerPath(Normals(r, 1024), steps)
		},
	}
	for _, name := range []string{"walk", "levy", "wiener"} {
		var square, cross, end float64
		for range paths {
			b := build[name]()
			for k := 1; k <= steps; k++ {
				d := b[k] - b[k-1]
				square += d * d
				if k > 1 {
					cross += d * (b[k-1] - b[k-2])
				}
			}
			end += b[steps] * b[steps]
		}
		v := square / paths / steps * steps
		t.Logf("%s: variance of a step times 16 = %.4f, variance of B_1 = %.4f", name, v, end/paths)
		near(t, name+" step variance", v, 1, 0.01)
		near(t, name+" neighbour covariance", cross/paths/(steps-1)*steps, 0, 0.01)
		near(t, name+" variance at 1", end/paths, 1, 0.02)
	}
}

func TestWienerPathAgainstDirectSum(t *testing.T) {
	xi := Normals(rng(2), 100)
	for _, m := range []int{8, 128} {
		b := WienerPath(xi, m)
		for j := range b {
			s := float64(j) / float64(m)
			want := xi[0] * s
			for k := 1; k < len(xi); k++ {
				x := float64(k) * math.Pi
				want += math.Sqrt2 * xi[k] * math.Sin(x*s) / x
			}
			near(t, "partial sum", b[j], want, 1e-12)
		}
	}
}

func TestWienerVariance(t *testing.T) {
	odd := func(n int) float64 {
		s := 0.25
		for k := 1; k <= n; k += 2 {
			s += 2 / math.Pow(float64(k)*math.Pi, 2)
		}
		return s
	}
	for _, n := range []int{1, 4, 16, 256} {
		t.Logf("n=%d variance at 1/2 = %.4f", n, WienerVariance(n, 0.5))
		near(t, "variance at 1/2", WienerVariance(n, 0.5), odd(n), 1e-12)
	}
	near(t, "limit", WienerVariance(100000, 0.5), 0.5, 1e-5)
	for _, s := range []float64{0.1, 0.37, 0.9} {
		near(t, "limit variance", WienerVariance(100000, s), s, 1e-5)
	}
	// Over 10^5 paths the partial sum with 16 terms has this variance.
	r, sum := rng(3), 0.0
	for range 100000 {
		b := WienerPath(Normals(r, 17), 32)
		sum += b[16] * b[16]
	}
	t.Logf("simulated variance at 1/2, 16 terms = %.4f", sum/100000)
	near(t, "simulated variance, 16 terms", sum/100000, WienerVariance(16, 0.5), 0.01)
}

// The quotient for gamma = 0.4 stays bounded as the grid refines, and the one
// for gamma = 0.6 grows.
func TestHolderQuotient(t *testing.T) {
	for _, seed := range []uint64{4, 5, 6} {
		steps := MaxSteps(LevyPath(rng(seed), 20))
		for _, g := range []float64{0.3, 0.4, 0.5, 0.6, 0.7} {
			t.Logf("seed %d gamma %.1f: %.3f %.3f %.3f %.3f %.3f", seed, g,
				DyadicQuotient(steps[:5], g), DyadicQuotient(steps[:9], g), DyadicQuotient(steps[:13], g),
				DyadicQuotient(steps[:17], g), DyadicQuotient(steps, g))
		}
		low := DyadicQuotient(steps, 0.4)
		if low != DyadicQuotient(steps[:13], 0.4) {
			t.Errorf("the quotient for 0.4 still grows after the mesh 2^-12")
		}
		if DyadicQuotient(steps, 0.6) < 2*DyadicQuotient(steps[:13], 0.6) {
			t.Errorf("the quotient for 0.6 does not double from 2^-12 to 2^-20")
		}
	}
}

func TestSquaredSteps(t *testing.T) {
	q := SquaredSteps(WalkPath(rng(7), 1<<16))
	t.Logf("%.4f", q)
	near(t, "sum of squares on 2^16 steps", q[16], 1, 4*math.Sqrt(2.0/65536))
}
