package invariance

import (
	"math"
	"math/big"
	"math/rand/v2"
	"testing"
)

func want(t *testing.T, name string, got, w *big.Rat) {
	t.Helper()
	if got.Cmp(w) != 0 {
		t.Errorf("%s = %v, want %v", name, got, w)
	}
}

func near(t *testing.T, name string, got, w, tol float64) {
	t.Helper()
	if math.Abs(got-w) > tol {
		t.Errorf("%s = %.9f, want %.9f", name, got, w)
	}
}

func atMost(t *testing.T, name string, a, b float64) {
	t.Helper()
	if a > b*(1+1e-12)+1e-12 {
		t.Errorf("%s: %.12g > %.12g", name, a, b)
	}
}

func ints(c []*big.Int) []int64 {
	v := make([]int64, len(c))
	for i, x := range c {
		v[i] = x.Int64()
	}
	return v
}

// Section 9.3: the first Hermite polynomials, their orthogonality and the generating function.
func TestHermite(t *testing.T) {
	wants := [][]int64{{1}, {0, 1}, {-1, 0, 1}, {0, -3, 0, 1}, {3, 0, -6, 0, 1}, {0, 15, 0, -10, 0, 1}}
	for j, w := range wants {
		got := ints(Hermite(j))
		for i := range w {
			if got[i] != w[i] {
				t.Errorf("H_%d = %v, want %v", j, got, w)
			}
		}
	}
	for i := 0; i <= 8; i++ {
		for j := 0; j <= 8; j++ {
			w := new(big.Int)
			if i == j {
				w.MulRange(1, int64(i))
				if i == 0 {
					w.SetInt64(1)
				}
			}
			if HermiteInner(i, j).Cmp(w) != 0 {
				t.Errorf("E[H_%d H_%d] = %v, want %v", i, j, HermiteInner(i, j), w)
			}
		}
	}
	// h_2 = (z^2 - 1)/sqrt 2, h_3 = (z^3 - 3z)/sqrt 6, h_4 = (z^4 - 6z^2 + 3)/sqrt 24
	for _, z := range []float64{-2.3, -0.4, 0, 0.7, 1.9} {
		near(t, "h2", H(2, z), (z*z-1)/math.Sqrt2, 1e-13)
		near(t, "h3", H(3, z), (z*z*z-3*z)/math.Sqrt(6), 1e-13)
		near(t, "h4", H(4, z), (z*z*z*z-6*z*z+3)/math.Sqrt(24), 1e-12)
		// exp(tz - t^2/2) = sum_j H_j t^j/j! = sum_j h_j t^j/sqrt(j!)
		tt, s, f := 0.6, 0.0, 1.0
		for j := 0; j < 40; j++ {
			if j > 0 {
				f *= math.Sqrt(float64(j))
			}
			s += H(j, z) * math.Pow(tt, float64(j)) / f
		}
		near(t, "generating function", s, math.Exp(tt*z-tt*tt/2), 1e-12)
		// h_j' = sqrt(j) h_{j-1}
		for j := 1; j <= 6; j++ {
			d := (H(j, z+1e-5) - H(j, z-1e-5)) / 2e-5
			near(t, "derivative", d, math.Sqrt(float64(j))*H(j-1, z), 1e-6)
		}
	}
	// z^3 = sqrt 6 h_3 + 3 h_1
	for _, z := range []float64{-1.1, 0.3, 2.2} {
		near(t, "z^3", z*z*z, math.Sqrt(6)*H(3, z)+3*H(1, z), 1e-12)
	}
	// E[h_2 h_3] = 0 and E[h_2 h_0] = 0
	near(t, "E h2 h3", Integrate(func(z float64) float64 { return H(2, z) * H(3, z) * Dens(z) }, -12, 12, 6000), 0, 1e-12)
	near(t, "E h2", Integrate(func(z float64) float64 { return H(2, z) * Dens(z) }, -12, 12, 6000), 0, 1e-12)
}

// Section 9.3: the sign and the step in the Hermite basis.
func TestSignStep(t *testing.T) {
	near(t, "hat sgn(1)", SignCoeff(1), math.Sqrt(2/math.Pi), 1e-15)
	near(t, "hat sgn(1)", SignCoeff(1), 0.7978845608, 1e-10)
	near(t, "hat sgn(3)", SignCoeff(3), -math.Sqrt(2/math.Pi)/math.Sqrt(6), 1e-15)
	for j := 1; j <= 15; j++ {
		q := 2 * Integrate(func(z float64) float64 { return H(j, z) * Dens(z) }, 0, 14, 20000)
		near(t, "sign by quadrature", SignCoeff(j), q, 1e-10)
		r, _ := SignRatio(j).Float64()
		near(t, "sign ratio", SignCoeff(j)*SignCoeff(j), 2/math.Pi*r, 1e-14)
		if j%2 == 1 {
			// the limits c_k of the weights of majority (Chapter 4): binom(k-1, (k-1)/2)/(k 2^(k-1))
			c := new(big.Rat).SetFrac(binom(j-1, (j-1)/2), new(big.Int).Lsh(big.NewInt(int64(j)), uint(j-1)))
			want(t, "c_k", SignRatio(j), c)
		}
	}
	// sum_k rho^k (2/pi) r_k = (2/pi) arcsin rho
	for _, rho := range []float64{-0.7, 0.3, 0.5, 0.9} {
		s := 0.0
		for j := 1; j < 400; j += 2 {
			r, _ := SignRatio(j).Float64()
			s += math.Pow(rho, float64(j)) * 2 / math.Pi * r
		}
		near(t, "Sheppard", s, 2/math.Pi*math.Asin(rho), 1e-12)
	}
	for _, th := range []float64{-1, 0, 0.5, 2} {
		for j := 0; j <= 8; j++ {
			q := Integrate(func(z float64) float64 { return H(j, z) * Dens(z) }, -14, th, 20000)
			near(t, "step by quadrature", StepCoeff(th, j), q, 1e-10)
		}
	}
	near(t, "step at 0, degree 1", StepCoeff(0, 1), -1/math.Sqrt(2*math.Pi), 1e-15)
}

// Section 9.2: U_rho of a step and of an exponential.
func TestNoise(t *testing.T) {
	for _, rho := range []float64{0.5, 0.8, 0.95, -0.6} {
		for _, z := range []float64{-1.5, 0, 0.4, 2} {
			near(t, "U step", UStep(rho, 0.3, z), UStepQuad(rho, 0.3, z), 1e-10)
			// U_rho e^{az} = e^{rho a z + (1 - rho^2) a^2/2}
			a, s := 0.7, math.Sqrt(1-rho*rho)
			q := Integrate(func(g float64) float64 { return math.Exp(a*(rho*z+s*g)) * Dens(g) }, -14, 14, 8000)
			near(t, "U exp", q, math.Exp(rho*a*z+(1-rho*rho)*a*a/2), 1e-10)
		}
	}
	// the semigroup on a step: U_rho U_sigma 1{z <= 0} = U_{rho sigma} 1{z <= 0}
	rho, sig, s := 0.6, 0.7, math.Sqrt(1-0.36)
	for _, z := range []float64{-1, 0.2, 1.3} {
		q := Integrate(func(g float64) float64 { return UStep(sig, 0, rho*z+s*g) * Dens(g) }, -14, 14, 8000)
		near(t, "semigroup", q, UStep(rho*sig, 0, z), 1e-10)
	}
}

// Sections 9.1 and 9.6: the moments of the cyclic sum on both sides.
func TestCyclic(t *testing.T) {
	for n := 5; n <= 9; n++ {
		want(t, "cube E f^2", CubeMoment(n, 2), big.NewRat(1, 1))
		want(t, "cube E f^4", CubeMoment(n, 4), CubeFourth(n))
		want(t, "Gauss E f^4", GaussMoment4(n), GaussFourth(n))
	}
	want(t, "n = 200 cube", CubeFourth(200), big.NewRat(299, 100))
	want(t, "n = 200 Gauss", GaussFourth(200), big.NewRat(309, 100))
	// the bound (1/12) 24 81 n (2/n)^2 = 648/n against the true difference 20/n
	for _, n := range []int{5, 50, 200} {
		d, _ := new(big.Rat).Sub(GaussFourth(n), CubeFourth(n)).Float64()
		near(t, "difference", d, 20/float64(n), 1e-15)
		atMost(t, "invariance bound", d, 24.0/12*81*float64(n)*4/float64(n*n))
	}
	// the law on the cube: probabilities sum to 1, mean 0, variance 1, fourth moment 3 - 2/n
	for _, n := range []int{5, 20, 200} {
		v, p := CubeLaw(n)
		var s0, s1, s2, s4 float64
		for i := range v {
			s0 += p[i]
			s1 += p[i] * v[i]
			s2 += p[i] * v[i] * v[i]
			s4 += p[i] * math.Pow(v[i], 4)
		}
		near(t, "mass", s0, 1, 1e-12)
		near(t, "mean", s1, 0, 1e-12)
		near(t, "var", s2, 1, 1e-12)
		near(t, "fourth", s4, 3-2/float64(n), 1e-10)
	}
	// Gaussian side: the Gil-Pelaez cdf against samples with a fixed seed
	x := SampleCyclic(20, 200000, 7)
	for _, u := range []float64{-1, 0, 0.5, 1.5} {
		c := 0
		for _, v := range x {
			if v <= u {
				c++
			}
		}
		near(t, "cdf against samples", GaussCDF(20, u), float64(c)/float64(len(x)), 0.004)
	}
	// the sample fourth moment is near 3 + 18/n
	m4 := 0.0
	for _, v := range x {
		m4 += v * v * v * v
	}
	near(t, "sample fourth moment", m4/float64(len(x)), 3.9, 0.08)
}

// Exercise exr:gsip-cyclic-cdf: the largest difference of the distribution functions.
func TestCDFGap(t *testing.T) {
	type row struct {
		n   int
		gap float64
	}
	rows := []row{{5, 0.4239}, {10, 0.2736}, {20, 0.1762}, {50, 0.1163}, {100, 0.0796}}
	for _, r := range rows {
		g, _ := CDFGap(r.n)
		near(t, "gap", g, r.gap, 6e-5)
	}
	for n := 5; n <= 100; n++ {
		g, _ := CDFGap(n)
		// between 0.75 and 0.95 times 1/sqrt(n), near 2 Dens(0)/sqrt(n) = 0.798/sqrt(n) for large n
		s := g * math.Sqrt(float64(n))
		if s < 0.75 || s > 0.95 {
			t.Errorf("n = %d: gap sqrt(n) = %.4f", n, s)
		}
	}
	g, _ := CDFGap(100)
	near(t, "gap 100 against 2 Dens(0)/10", g, 2*Dens(0)/10, 0.0003)
}

// Sections 9.5, 9.7 and 9.8: the constants.
func TestConstants(t *testing.T) {
	near(t, "max |q'''|", MaxAbs(Deriv(Deriv(Deriv(Step5))), 100000), 60, 1e-9)
	near(t, "max |r''''|", MaxAbs(Deriv(Deriv(Deriv(Deriv(Step7)))), 100000), 840, 1e-9)
	for _, c := range [][]float64{Step5, Step7} {
		// a step from 1 to 0: value 1 at 0 and 0 at 1, the first derivatives 0 at both ends
		near(t, "step at 0", MaxAbs(c, 1)-1, 0, 1e-12)
		d := c
		for k := 1; k < len(c)/2; k++ {
			d = Deriv(d)
			near(t, "derivative at 0", d[0], 0, 0)
			s := 0.0
			for _, x := range d {
				s += x
			}
			near(t, "derivative at 1", s, 0, 1e-9)
		}
		s := 0.0
		for _, x := range c {
			s += x
		}
		near(t, "step at 1", s, 0, 1e-12)
	}
	near(t, "E|Z|^3", Integrate(func(z float64) float64 { return math.Abs(z*z*z) * Dens(z) }, -14, 14, 8000), 2*math.Sqrt(2/math.Pi), 1e-10)
	near(t, "sums constant", SumsConst(), 0.43263, 1e-5)
	near(t, "sums cdf", SumsCDF(), 1.9882, 1e-4)
	atMost(t, "sums cdf below 2", SumsCDF(), 2)
	q := 2 * (Integrate(func(z float64) float64 { return math.Abs(z*z*z-3*z) * Dens(z) }, 0, math.Sqrt(3), 4000) +
		Integrate(func(z float64) float64 { return math.Abs(z*z*z-3*z) * Dens(z) }, math.Sqrt(3), 14, 8000))
	near(t, "E|H_3|", AbsH3(), q, 1e-10)
	near(t, "E|H_3|", AbsH3(), 1.51001, 1e-5)
	near(t, "Lipschitz constant", LipConst(), 1.48387, 1e-5)
	atMost(t, "Lipschitz below 1.49", LipConst(), 1.49)
	near(t, "degree one cdf", DegreeOneCDF(), 2.8702, 1e-4)
	atMost(t, "degree one below 2.88", DegreeOneCDF(), 2.88)
	// the optima: check by a grid
	for _, ab := range [][2]float64{{1, 2}, {0.3, 0.01}} {
		best := math.Inf(1)
		for e := 0.001; e < 20; e += 0.0001 {
			best = math.Min(best, ab[0]*e+ab[1]/(e*e*e))
		}
		near(t, "Opt34", Opt34(ab[0], ab[1]), best, 1e-6)
		best = math.Inf(1)
		for e := 0.001; e < 20; e += 0.0001 {
			best = math.Min(best, ab[0]*e+ab[1]/(e*e*e*e))
		}
		near(t, "Opt45", Opt45(ab[0], ab[1]), best, 1e-6)
	}
	c1, c2, c3, pk := BoundedConsts()
	near(t, "Dens(1)", Dens(1), 0.24197, 1e-5)
	near(t, "c1", c1, 0.56800, 1e-5)
	near(t, "c2", c2, 1.13601, 1e-5)
	atMost(t, "c2 below 1.137", c2, 1.137)
	near(t, "c3", c3, 0.54191, 1e-5)
	near(t, "peak", pk, 1.48569, 1e-5)
	atMost(t, "c3 peak below 0.806", c3*pk, 0.806)
	best := 0.0
	for x := 0.0; x < 200; x += 0.0001 {
		best = math.Max(best, math.Exp(-x/12)*math.Sqrt(x))
	}
	near(t, "peak by grid", best, pk, 1e-8)
	// 1/(2 ln 3) > 1/3
	atMost(t, "exponent", 1.0/3, 1/(2*math.Log(3)))
	// the bound of the proof against 5 eps^(gamma/3) on a grid of eps and gamma
	for le := 0.01; le < 400; le *= 1.05 {
		eps := math.Exp(-le)
		for gm := 0.01; gm <= 0.5; gm += 0.01 {
			_, b := BoundedBound(eps, gm)
			atMost(t, "bounded", b, 4.806*math.Pow(eps, gm/3))
		}
	}
}

// Section 9.8: the majority of 101 bits.
func TestMajority(t *testing.T) {
	n := 101
	sum, inf := new(big.Rat), new(big.Rat)
	for k := 0; k <= n; k++ {
		c := MajCoeff(n, k)
		c2 := new(big.Rat).Mul(c, c)
		sum.Add(sum, new(big.Rat).Mul(c2, new(big.Rat).SetInt(binom(n, k))))
		if k >= 1 {
			inf.Add(inf, new(big.Rat).Mul(c2, new(big.Rat).SetInt(binom(n-1, k-1))))
		}
		if k%2 == 0 && c.Sign() != 0 {
			t.Errorf("even coefficient %d is %v", k, c)
		}
	}
	want(t, "Parseval", sum, big.NewRat(1, 1))
	want(t, "influence", inf, MajInf(n))
	near(t, "influence", f(MajInf(n)), 0.0795892374, 1e-10)
	// the weight at level 1 is near 2/pi
	c1 := MajCoeff(n, 1)
	near(t, "W^1", f(new(big.Rat).Mul(new(big.Rat).Mul(c1, c1), big.NewRat(int64(n), 1))), 0.6398, 1e-4)
	// the elementary symmetric functions in float64 against big.Float
	r := rand.New(rand.NewPCG(3, 5))
	g := make([]float64, n)
	for trial := 0; trial < 20; trial++ {
		for i := range g {
			g[i] = r.NormFloat64()
		}
		e, eb := ElemSym(g), ElemSymBig(g, 256)
		w := MajNoisy(n, 0)
		s, sb := 0.0, new(big.Float).SetPrec(256)
		for k := range e {
			s += w[k] * e[k]
			sb.Add(sb, new(big.Float).SetPrec(256).Mul(new(big.Float).SetFloat64(w[k]), eb[k]))
		}
		x, _ := sb.Float64()
		near(t, "float64 against big.Float", s, x, 1e-9)
	}
	// samples with a fixed seed
	for _, c := range []struct{ gamma, d2, frac, tol2 float64 }{{0.1, 0.0012, 0.234, 0.0002}, {0.2, 0.000018, 0.064, 0.000004}} {
		d2, _, frac, v := Outside(n, c.gamma, 100000, 1)
		near(t, "E dist^2", d2, c.d2, c.tol2)
		near(t, "fraction outside", frac, c.frac, 0.006)
		// the second moment of F(G) is sum_k (1 - gamma)^(2k) W^k
		w := MajNoisy(n, c.gamma)
		m2 := 0.0
		for k := range w {
			m2 += w[k] * w[k] * f(new(big.Rat).SetInt(binom(n, k)))
		}
		s := 0.0
		for _, x := range v {
			s += x * x
		}
		near(t, "second moment", s/float64(len(v)), m2, 0.01)
		t.Logf("gamma %.2f: E dist^2 %.5f, outside %.4f, E F^2 %.4f", c.gamma, d2, frac, m2)
	}
	k, b := BoundedBound(f(MajInf(n)), 0.1)
	if k != 0 {
		t.Errorf("k = %d", k)
	}
	near(t, "bound for majority", b, 4*0.81, 1e-12)
	near(t, "5 eps^(gamma/3)", 5*math.Pow(f(MajInf(n)), 0.1/3), 4.5955, 1e-4)
}

func f(r *big.Rat) float64 {
	x, _ := r.Float64()
	return x
}
