package charfn

import (
	"math"
	"math/cmplx"
	"math/rand/v2"
	"testing"
)

func newRNG(seed uint64) *rand.Rand { return rand.New(rand.NewPCG(seed, 2026)) }

// The Cauchy law: the sample mean does not settle, but the empirical
// characteristic function is close to exp(-|t|).
func TestCauchy(t *testing.T) {
	rng := newRNG(1)
	xs := make([]float64, 10000)
	for i := range xs {
		xs[i] = Cauchy(rng)
	}
	for _, n := range []int{100, 1000, 10000} {
		m := 0.0
		for _, x := range xs[:n] {
			m += x
		}
		t.Logf("n=%5d: sample mean %.4f", n, m/float64(n))
	}
	for _, s := range []float64{0, 0.5, 1, 2, 3} {
		e := Empirical(xs, s)
		t.Logf("t=%.1f: empirical %.4f %+.4fi  exact %.4f", s, real(e), imag(e), math.Exp(-s))
	}
	e := MaxError(xs, func(s float64) complex128 { return complex(math.Exp(-math.Abs(s)), 0) }, 5, 1000)
	t.Logf("max error on [-5, 5]: %.4f", e)
	if e > 0.05 {
		t.Fatal("empirical cf of the Cauchy sample is far from exp(-|t|)")
	}
}

// The points exp(i t x) on the unit circle and their mean, for three t.
func TestCircle(t *testing.T) {
	rng := newRNG(2)
	xs := make([]float64, 200)
	for i := range xs {
		xs[i] = rng.ExpFloat64()
	}
	for _, s := range []float64{0.5, 1, 3} {
		e := Empirical(xs, s)
		ex := 1 / complex(1, -s)
		t.Logf("t=%.1f: mean %.4f %+.4fi (modulus %.4f)  exact %.4f %+.4fi", s, real(e), imag(e), cmplx.Abs(e), real(ex), imag(ex))
	}
}

// The table of seven laws: the empirical cf of 10^5 values against the exact
// one on [-5, 5].
func TestTable(t *testing.T) {
	for i, l := range Laws() {
		xs := Draw(newRNG(uint64(10+i)), l, 100000)
		e := MaxError(xs, l.Phi, 5, 500)
		t.Logf("%-18s max |empirical - exact| on [-5, 5]: %.4f   phi(1) = %.4f %+.4fi", l.Name, e, real(l.Phi(1)), imag(l.Phi(1)))
		if e > 0.02 {
			t.Fatal("empirical cf far from the exact one")
		}
		if cmplx.Abs(l.Phi(0)-1) > 1e-12 {
			t.Fatal("phi(0) is not 1")
		}
	}
}

// Inversion of the characteristic function of a sum of uniforms.
func TestInversion(t *testing.T) {
	for _, k := range []int{2, 3} {
		phi := UniformSumCF(k)
		for _, T := range []float64{5, 20, 100} {
			worst := 0.0
			for j := 0; j <= 60; j++ {
				x := -0.5 + float64(j)*(float64(k)+1)/60
				worst = math.Max(worst, math.Abs(Invert(phi, x, T, 20000)-IrwinHall(k, x)))
			}
			t.Logf("k=%d T=%5.0f: max error on [-0.5, %.1f] %.5f", k, T, float64(k)+0.5, worst)
		}
		for _, x := range []float64{0.5, 1, 1.5} {
			t.Logf("k=%d x=%.1f: inverted (T=100) %.5f exact %.5f", k, x, Invert(phi, x, 100, 20000), IrwinHall(k, x))
		}
	}
	// the normal law
	phi := func(s float64) complex128 { return complex(math.Exp(-s*s/2), 0) }
	for _, x := range []float64{0, 1, 2} {
		v := Invert(phi, x, 10, 2000)
		w := math.Exp(-x*x/2) / math.Sqrt(2*math.Pi)
		t.Logf("normal x=%.0f: inverted %.6f exact %.6f", x, v, w)
		if math.Abs(v-w) > 1e-6 {
			t.Fatal("normal inversion")
		}
	}
}

// The two Taylor bounds for exp(ix).
func TestTaylor(t *testing.T) {
	for _, n := range []int{1, 2} {
		for _, x := range []float64{0.1, 0.5, 1, 2, 4, 8} {
			e, b := TaylorError(n, x), TaylorBound(n, x)
			t.Logf("n=%d x=%.1f: error %.5f  bound %.5f", n, x, e, b)
			if e > b+1e-12 {
				t.Fatal("Taylor bound fails")
			}
		}
	}
}

// Levy's tail bound P(|X| > 2/u) <= (1/u) int_{-u}^{u} (1 - phi).
func TestTailBound(t *testing.T) {
	cauchy := func(s float64) complex128 { return complex(math.Exp(-math.Abs(s)), 0) }
	normal := func(s float64) complex128 { return complex(math.Exp(-s*s/2), 0) }
	for _, u := range []float64{0.1, 0.5, 1, 2} {
		c := TailBound(cauchy, u, 2000)
		tc := 1 - 2/math.Pi*math.Atan(2/u)
		nb := TailBound(normal, u, 2000)
		tn := math.Erfc(2 / u / math.Sqrt2)
		t.Logf("u=%.1f: Cauchy tail %.4f bound %.4f   normal tail %.4f bound %.4f", u, tc, c, tn, nb)
		if tc > c || tn > nb {
			t.Fatal("tail bound fails")
		}
	}
}

// The characteristic functions exp(-n t^2 / 2) of N(0, n) tend to the
// indicator of {0}.
func TestNotContinuous(t *testing.T) {
	for _, n := range []float64{1, 10, 100} {
		t.Logf("n=%3.0f: phi(0.1) %.4f  phi(0.3) %.4f  phi(1) %.4f", n, math.Exp(-n*0.01/2), math.Exp(-n*0.09/2), math.Exp(-n/2))
	}
}

// The lognormal law and its twin with the same moments.
func TestLognormal(t *testing.T) {
	for k := 0; k <= 4; k++ {
		a := LognormalMoment(k)
		b := PerturbedMoment(k, 0.5, 30, 200000)
		t.Logf("k=%d: lognormal %.6f  twin %.6f", k, a, b)
		if math.Abs(a-b) > 1e-6*a {
			t.Fatal("the twin has another moment")
		}
	}
}

// The central limit theorem: phi(t / sqrt n)^n for uniform steps.
func TestCLT(t *testing.T) {
	for _, n := range []int{1, 2, 5, 20, 100} {
		worst := 0.0
		for j := 0; j <= 400; j++ {
			s := float64(j) * 4 / 400
			worst = math.Max(worst, math.Abs(CLTPower(n, s)-math.Exp(-s*s/2)))
		}
		t.Logf("n=%3d: phi_n(1) %.5f  phi_n(2) %.5f  max error on [0, 4] %.5f", n, CLTPower(n, 1), CLTPower(n, 2), worst)
	}
	t.Logf("limit: %.5f %.5f", math.Exp(-0.5), math.Exp(-2))
}

// The Poisson limit: binomial(n, 2/n) against Poisson(2), by the cf and by the
// masses, with the Poisson tail above n in the sum.
func TestPoissonLimit(t *testing.T) {
	for _, n := range []int{10, 100, 1000} {
		p := 2 / float64(n)
		worst := 0.0
		for j := 0; j <= 300; j++ {
			s := -math.Pi + 2*math.Pi*float64(j)/300
			b := cmplx.Pow(complex(1-p, 0)+complex(p, 0)*cmplx.Exp(complex(0, s)), complex(float64(n), 0))
			q := cmplx.Exp(2 * (cmplx.Exp(complex(0, s)) - 1))
			worst = math.Max(worst, cmplx.Abs(b-q))
		}
		tv, qsum := 0.0, 0.0
		for k := 0; k <= n; k++ {
			lg, _ := math.Lgamma(float64(n + 1))
			l1, _ := math.Lgamma(float64(k + 1))
			l2, _ := math.Lgamma(float64(n - k + 1))
			bk := math.Exp(lg - l1 - l2 + float64(k)*math.Log(p) + float64(n-k)*math.Log1p(-p))
			pk := math.Exp(-2 + float64(k)*math.Log(2) - l1)
			tv += math.Abs(bk - pk)
			qsum += pk
		}
		// The Poisson masses above n, where the binomial masses are 0.
		tv += math.Max(0, 1-qsum)
		t.Logf("n=%4d: max |phi_bin - phi_Poi| %.5f  sum |b_k - p_k| %.5f", n, worst, tv)
	}
}
