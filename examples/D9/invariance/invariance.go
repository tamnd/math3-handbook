// Package invariance has the programs of D9 Chapter 9. It computes the Hermite polynomials and the Hermite
// coefficients of the sign and of a step, the exact fourth moments of the cyclic sum on the cube and in Gaussian
// space, the law of the cyclic sum on both sides, the constants of the smoothing arguments, and the Gaussian
// version of the noisy majority of 101 bits.
package invariance

import (
	"math"
	"math/big"
	"math/cmplx"
	"math/rand/v2"
)

// Hermite returns the integer coefficients of the Hermite polynomial H_j(z) = sum_m j!/(m!(j-2m)!) (-1/2)^m
// z^(j-2m) times 1, as a slice indexed by the power of z. The coefficients are integers, since j!/(m!(j-2m)! 2^m)
// counts the matchings of m pairs in j points.
func Hermite(j int) []*big.Int {
	c := make([]*big.Int, j+1)
	for i := range c {
		c[i] = new(big.Int)
	}
	for m := 0; 2*m <= j; m++ {
		v := new(big.Int).MulRange(int64(j-2*m+1), int64(j)) // j!/(j-2m)!
		if m == 0 {
			v.SetInt64(1)
		}
		v.Quo(v, new(big.Int).MulRange(1, int64(m)))
		v.Quo(v, new(big.Int).Lsh(big.NewInt(1), uint(m)))
		if m%2 == 1 {
			v.Neg(v)
		}
		c[j-2*m] = v
	}
	return c
}

// GaussMoment returns E[Z^m] for a standard Gaussian Z: 0 for odd m and (m-1)!! for even m.
func GaussMoment(m int) *big.Int {
	if m%2 == 1 {
		return new(big.Int)
	}
	v := big.NewInt(1)
	for i := m - 1; i > 1; i -= 2 {
		v.Mul(v, big.NewInt(int64(i)))
	}
	return v
}

// HermiteInner returns E[H_i(Z) H_j(Z)] exactly, from the coefficients and the moments.
func HermiteInner(i, j int) *big.Int {
	a, b := Hermite(i), Hermite(j)
	s := new(big.Int)
	for p, x := range a {
		for q, y := range b {
			t := new(big.Int).Mul(x, y)
			s.Add(s, t.Mul(t, GaussMoment(p+q)))
		}
	}
	return s
}

// H returns the normalized Hermite polynomial h_j(z) = H_j(z)/sqrt(j!), by the recurrence
// h_{j+1} = (z h_j - sqrt(j) h_{j-1})/sqrt(j+1).
func H(j int, z float64) float64 {
	a, b := 0.0, 1.0 // h_{-1}, h_0
	for i := 0; i < j; i++ {
		a, b = b, (z*b-math.Sqrt(float64(i))*a)/math.Sqrt(float64(i+1))
	}
	return b
}

// Phi is the cdf of N(0,1), and Dens its density Phi'.
func Phi(x float64) float64 { return 0.5 * math.Erfc(-x/math.Sqrt2) }

// Dens is the density of N(0,1).
func Dens(x float64) float64 { return math.Exp(-x*x/2) / math.Sqrt(2*math.Pi) }

// SignRatio returns the rational number r_j with (hat sgn(j))^2 = (2/pi) r_j, where hat sgn(j) = E[sgn(Z) h_j(Z)]:
// r_j = ((j-2)!!)^2 / j! for odd j, and 0 for even j.
func SignRatio(j int) *big.Rat {
	if j%2 == 0 {
		return new(big.Rat)
	}
	d := GaussMoment(j - 1) // (j-2)!!
	num := new(big.Int).Mul(d, d)
	return new(big.Rat).SetFrac(num, new(big.Int).MulRange(1, int64(j)))
}

// SignCoeff returns E[sgn(Z) h_j(Z)] = sqrt(2/pi) H_{j-1}(0)/sqrt(j!), with sgn(0) = 1.
func SignCoeff(j int) float64 {
	if j%2 == 0 {
		return 0
	}
	return math.Sqrt(2/math.Pi) * H(j-1, 0) / math.Sqrt(float64(j))
}

// StepCoeff returns E[1{Z <= theta} h_j(Z)]: Phi(theta) for j = 0 and -Dens(theta) h_{j-1}(theta)/sqrt(j) for
// j >= 1.
func StepCoeff(theta float64, j int) float64 {
	if j == 0 {
		return Phi(theta)
	}
	return -Dens(theta) * H(j-1, theta) / math.Sqrt(float64(j))
}

// UStep returns U_rho 1{z <= theta} at the point z: Phi((theta - rho z)/sqrt(1 - rho^2)) for |rho| < 1.
func UStep(rho, theta, z float64) float64 {
	return Phi((theta - rho*z) / math.Sqrt(1-rho*rho))
}

// Integrate returns the composite Simpson rule for f on [a, b] with 2m panels.
func Integrate(f func(float64) float64, a, b float64, m int) float64 {
	h := (b - a) / float64(2*m)
	s := f(a) + f(b)
	for i := 1; i < 2*m; i++ {
		w := 2.0
		if i%2 == 1 {
			w = 4
		}
		s += w * f(a+float64(i)*h)
	}
	return s * h / 3
}

// UStepQuad returns U_rho 1{z <= theta} at z as E[1{rho z + s G <= theta}] by quadrature over G, as a check.
func UStepQuad(rho, theta, z float64) float64 {
	s := math.Sqrt(1 - rho*rho)
	c := (theta - rho*z) / s
	lo := math.Max(-12, math.Min(c, 12))
	return Integrate(Dens, -12, lo, 4000)
}

// ---- The cyclic sum f = (x_1 x_2 + x_2 x_3 + ... + x_n x_1)/sqrt(n).

// cyclicSum returns the sum x_1x_2 + ... + x_nx_1 at the point coded by s, with bit i of s equal to 1 when
// x_{i+1} = -1.
func cyclicSum(n int, s int) int64 {
	var t int64
	for i := 0; i < n; i++ {
		j := (i + 1) % n
		if (s>>i)&1 == (s>>j)&1 {
			t++
		} else {
			t--
		}
	}
	return t
}

// CubeMoment returns E[f^m] on the cube, by summing over all 2^n points, for small n.
func CubeMoment(n, m int) *big.Rat {
	s := new(big.Int)
	for x := 0; x < 1<<n; x++ {
		v := big.NewInt(cyclicSum(n, x))
		s.Add(s, v.Exp(v, big.NewInt(int64(m)), nil))
	}
	d := new(big.Int).Lsh(big.NewInt(1), uint(n))
	d.Mul(d, new(big.Int).Exp(big.NewInt(int64(n)), big.NewInt(int64(m/2)), nil))
	return new(big.Rat).SetFrac(s, d) // m even: n^{m/2} is the scale
}

// GaussMoment4 returns E[f(g)^4] for independent standard Gaussians, by summing over all 4-tuples of edges of the
// cycle and multiplying the Gaussian moments of the exponents.
func GaussMoment4(n int) *big.Rat {
	s := new(big.Int)
	e := make([]int, n)
	for a := 0; a < n; a++ {
		for b := 0; b < n; b++ {
			for c := 0; c < n; c++ {
				for d := 0; d < n; d++ {
					for i := range e {
						e[i] = 0
					}
					for _, t := range []int{a, b, c, d} {
						e[t]++
						e[(t+1)%n]++
					}
					p := big.NewInt(1)
					for _, k := range e {
						p.Mul(p, GaussMoment(k))
					}
					s.Add(s, p)
				}
			}
		}
	}
	return new(big.Rat).SetFrac(s, big.NewInt(int64(n*n)))
}

// CubeFourth is the closed form 3 - 2/n of E[f^4] on the cube, for n >= 5.
func CubeFourth(n int) *big.Rat { return new(big.Rat).SetFrac64(int64(3*n-2), int64(n)) }

// GaussFourth is the closed form 3 + 18/n of E[f(g)^4], for n >= 5.
func GaussFourth(n int) *big.Rat { return new(big.Rat).SetFrac64(int64(3*n+18), int64(n)) }

// CubeLaw returns the law of f on the cube: the values (n - 2m)/sqrt(n) for even m, with the probabilities
// C(n, m)/2^(n-1). The products y_i = x_i x_{i+1} are uniform on the set of sign vectors with product 1.
func CubeLaw(n int) (vals, probs []float64) {
	lc := func(k int) float64 { // ln C(n, k)
		a, _ := math.Lgamma(float64(n + 1))
		b, _ := math.Lgamma(float64(k + 1))
		c, _ := math.Lgamma(float64(n - k + 1))
		return a - b - c
	}
	for m := n; m >= 0; m-- { // increasing values
		if m%2 == 1 {
			continue
		}
		vals = append(vals, float64(n-2*m)/math.Sqrt(float64(n)))
		probs = append(probs, math.Exp(lc(m)-float64(n-1)*math.Ln2))
	}
	return
}

// Eigen returns the eigenvalues cos(2 pi j/n)/sqrt(n) of the matrix of the quadratic form f(g) = g^T M g.
func Eigen(n int) []float64 {
	l := make([]float64, n)
	for j := range l {
		l[j] = math.Cos(2*math.Pi*float64(j)/float64(n)) / math.Sqrt(float64(n))
	}
	return l
}

// chf returns E[exp(i t f(g))] = prod_j (1 - 2 i lambda_j t)^(-1/2).
func chf(l []float64, t float64) complex128 {
	p := complex(1, 0)
	for _, x := range l {
		p /= cmplx.Sqrt(complex(1, -2*x*t))
	}
	return p
}

// tail returns a T with |chf(t)|/t < tol for t >= T.
func tail(l []float64, tol float64) float64 {
	t := 1.0
	for {
		if cmplx.Abs(chf(l, t))/t < tol {
			lt := math.Log(cmplx.Abs(chf(l, t)) / t)
			lt2 := math.Log(cmplx.Abs(chf(l, 2*t)) / (2 * t))
			if lt2 < lt { // decreasing from here on: |chf| is decreasing in t
				return t
			}
		}
		t *= 1.25
	}
}

// GaussCDF returns Pr[f(g) <= u] by the inversion formula of Gil-Pelaez,
// F(u) = 1/2 - (1/pi) int_0^infinity Im(e^{-itu} chf(t))/t dt.
func GaussCDF(n int, u float64) float64 {
	l := Eigen(n)
	T := tail(l, 1e-11)
	g := func(t float64) float64 {
		if t == 0 {
			// the limit at 0 is -u + E f = -u (E f = trace M = 0)
			return -u
		}
		return imag(cmplx.Exp(complex(0, -t*u))*chf(l, t)) / t
	}
	m := int(T/0.004) + 1
	return 0.5 - Integrate(g, 0, T, m)/math.Pi
}

// GaussDensity returns the density of f(g) at u: (1/pi) int_0^infinity Re(e^{-itu} chf(t)) dt.
func GaussDensity(n int, u float64) float64 {
	l := Eigen(n)
	T := tail(l, 1e-11)
	g := func(t float64) float64 { return real(cmplx.Exp(complex(0, -t*u)) * chf(l, t)) }
	return Integrate(g, 0, T, int(T/0.004)+1) / math.Pi
}

// CDFGap returns the largest difference sup_u |Pr[f(x) <= u] - Pr[f(g) <= u]| for the cyclic sum, and the point
// where it is attained. The cube cdf is a step function, so the supremum is at an atom, from the left or the right.
func CDFGap(n int) (gap, at float64) {
	vals, probs := CubeLaw(n)
	c := 0.0
	for i, v := range vals {
		if math.Abs(v) > 6 {
			c += probs[i]
			continue
		}
		g := GaussCDF(n, v)
		if d := math.Abs(c - g); d > gap { // left limit
			gap, at = d, v
		}
		c += probs[i]
		if d := math.Abs(c - g); d > gap {
			gap, at = d, v
		}
	}
	return
}

// SampleCyclic returns m samples of f(g) for the Gaussian side, with a fixed seed.
func SampleCyclic(n, m int, seed uint64) []float64 {
	r := rand.New(rand.NewPCG(seed, 0x9e3779b97f4a7c15))
	out := make([]float64, m)
	g := make([]float64, n)
	for k := range out {
		for i := range g {
			g[i] = r.NormFloat64()
		}
		s := 0.0
		for i := range g {
			s += g[i] * g[(i+1)%n]
		}
		out[k] = s / math.Sqrt(float64(n))
	}
	return out
}

// ---- Constants of the smoothing arguments.

// MaxAbs returns the largest |p(t)| on a grid of m steps in [0, 1], for the polynomial with the coefficients c
// (c[i] for t^i).
func MaxAbs(c []float64, m int) float64 {
	p := func(t float64) float64 {
		s := 0.0
		for i := len(c) - 1; i >= 0; i-- {
			s = s*t + c[i]
		}
		return math.Abs(s)
	}
	best := 0.0
	for i := 0; i <= m; i++ {
		best = math.Max(best, p(float64(i)/float64(m)))
	}
	return best
}

// Deriv returns the coefficients of the derivative of a polynomial.
func Deriv(c []float64) []float64 {
	if len(c) <= 1 {
		return []float64{0}
	}
	d := make([]float64, len(c)-1)
	for i := 1; i < len(c); i++ {
		d[i-1] = float64(i) * c[i]
	}
	return d
}

// Step5 is q(t) = 1 - 10t^3 + 15t^4 - 6t^5, a step from 1 to 0 on [0, 1] with two continuous derivatives.
var Step5 = []float64{1, 0, 0, -10, 15, -6}

// Step7 is r(t) = 1 - 35t^4 + 84t^5 - 70t^6 + 20t^7, a step from 1 to 0 on [0, 1] with three continuous
// derivatives.
var Step7 = []float64{1, 0, 0, 0, -35, 84, -70, 20}

// SumsConst is (1 + 2 sqrt(2/pi))/6, the constant of the replacement bound for sums. It comes from
// E|x_i|^3 + E|Z|^3 <= (1 + 2 sqrt(2/pi)) E|x_i|^3, with E|Z|^3 = 2 sqrt(2/pi) and E|x_i|^3 >= 1.
func SumsConst() float64 { return (1 + 2*math.Sqrt(2/math.Pi)) / 6 }

// SumsCDF returns the constant C with sup_u |Pr[S <= u] - Phi(u)| <= C beta^(1/4) from the step Step5: the best
// eta in eta/sqrt(2 pi) + 60 K beta/eta^3, with K = SumsConst(), gives (4/3)(180 K sqrt(2 pi))^(1/4)/sqrt(2 pi).
func SumsCDF() float64 {
	k := SumsConst()
	s := math.Sqrt(2 * math.Pi)
	return 4.0 / 3 * math.Pow(180*k*s, 0.25) / s
}

// Opt34 returns min over eta > 0 of a eta + b/eta^3, which is (4/3) a^(3/4) (3b)^(1/4).
func Opt34(a, b float64) float64 { return 4.0 / 3 * math.Pow(a, 0.75) * math.Pow(3*b, 0.25) }

// Opt45 returns min over eta > 0 of a eta + b/eta^4, which is (5/4) a^(4/5) (4b)^(1/5).
func Opt45(a, b float64) float64 { return 5.0 / 4 * math.Pow(a, 0.8) * math.Pow(4*b, 0.2) }

// AbsH3 is E|H_3(Z)| = E|Z^3 - 3Z| = 8 Dens(sqrt 3) + 2 Dens(0).
func AbsH3() float64 { return 8*Dens(math.Sqrt(3)) + 2*Dens(0) }

// LipConst returns the constant L0 of the Lipschitz corollary: min over eta of 2 sqrt(2/pi) eta + c4 tau/(12
// eta^3) equals L0 tau^(1/4).
func LipConst() float64 { return Opt34(2*math.Sqrt(2/math.Pi), AbsH3()/12) }

// DegreeOneCDF returns the constant D with sup_u |Pr[F(x) <= u] - Phi(u)| <= D (sum a_i^4)^(1/5), for
// F = sum a_i x_i with sum a_i^2 = 1 and fourth moments at most 9, from the step Step7 and the theorem with
// 9^k/12 = 3/4: min over eta of eta/sqrt(2 pi) + (3/4) M4 A/eta^4.
func DegreeOneCDF() float64 {
	m4 := MaxAbs(Deriv(Deriv(Deriv(Deriv(Step7)))), 200000)
	return Opt45(1/math.Sqrt(2*math.Pi), 0.75*m4)
}

// ---- Constants of the bounded proposition.

// BoundedConsts returns the constants of the proof of the bounded proposition: c1 = 2 sqrt(Dens(1)/3) (the
// low-degree step), c2 = 2 c1, c3 = c2/sqrt(ln 81), and the largest value 6^(1/2) e^(-1/2) of e^(-x/12) sqrt(x).
func BoundedConsts() (c1, c2, c3, peak float64) {
	c1 = 2 * math.Sqrt(Dens(1)/3)
	c2 = 2 * c1
	c3 = c2 / math.Sqrt(math.Log(81))
	peak = math.Sqrt(6) * math.Exp(-0.5)
	return
}

// BoundedBound returns the bound 4(1-gamma)^(2k+2) + c2 3^k sqrt(eps k) of the proof, with
// k = floor(ln(1/eps)/ln 81).
func BoundedBound(eps, gamma float64) (k int, b float64) {
	k = int(math.Floor(math.Log(1/eps) / math.Log(81)))
	_, c2, _, _ := BoundedConsts()
	b = 4*math.Pow(1-gamma, float64(2*k+2)) + c2*math.Pow(3, float64(k))*math.Sqrt(eps*float64(k))
	return
}

// ---- Majority.

func binom(n, k int) *big.Int { return new(big.Int).Binomial(int64(n), int64(k)) }

// MajCoeff returns hat Maj_n(S) for a set S of size k, as 2^-n times the sum over j minus signs inside S and m
// minus signs outside S of C(k, j) C(n-k, m) (-1)^j sgn(n - 2(j + m)), for odd n.
func MajCoeff(n, k int) *big.Rat {
	s := new(big.Int)
	for j := 0; j <= k; j++ {
		for m := 0; m <= n-k; m++ {
			t := new(big.Int).Mul(binom(k, j), binom(n-k, m))
			if j%2 == 1 {
				t.Neg(t)
			}
			if n-2*(j+m) < 0 {
				t.Neg(t)
			}
			s.Add(s, t)
		}
	}
	return new(big.Rat).SetFrac(s, new(big.Int).Lsh(big.NewInt(1), uint(n)))
}

// MajInf returns the influence C(n-1, (n-1)/2)/2^(n-1) of each coordinate of Maj_n.
func MajInf(n int) *big.Rat {
	return new(big.Rat).SetFrac(binom(n-1, (n-1)/2), new(big.Int).Lsh(big.NewInt(1), uint(n-1)))
}

// ElemSym returns e_0(g), ..., e_n(g), the coefficients of prod_i (1 + g_i t).
func ElemSym(g []float64) []float64 {
	e := make([]float64, len(g)+1)
	e[0] = 1
	for i, x := range g {
		for k := i + 1; k >= 1; k-- {
			e[k] += x * e[k-1]
		}
	}
	return e
}

// ElemSymBig is ElemSym in big.Float with the precision prec, as a check.
func ElemSymBig(g []float64, prec uint) []*big.Float {
	e := make([]*big.Float, len(g)+1)
	for k := range e {
		e[k] = new(big.Float).SetPrec(prec)
	}
	e[0].SetInt64(1)
	for i, x := range g {
		bx := new(big.Float).SetPrec(prec).SetFloat64(x)
		for k := i + 1; k >= 1; k-- {
			t := new(big.Float).SetPrec(prec).Mul(bx, e[k-1])
			e[k].Add(e[k], t)
		}
	}
	return e
}

// MajNoisy returns the weights w_k = (1-gamma)^k hat Maj_n(k), so that F(g) = sum_k w_k e_k(g) is the Gaussian
// version of T_{1-gamma} Maj_n.
func MajNoisy(n int, gamma float64) []float64 {
	w := make([]float64, n+1)
	for k := 1; k <= n; k += 2 {
		c, _ := MajCoeff(n, k).Float64()
		w[k] = math.Pow(1-gamma, float64(k)) * c
	}
	return w
}

// Eval returns sum_k w_k e_k(g).
func Eval(w, g []float64) float64 {
	e := ElemSym(g)
	s := 0.0
	for k, x := range w {
		s += x * e[k]
	}
	return s
}

// Outside returns, for m samples of a standard Gaussian vector with a fixed seed, the means of dist(F, [-1, 1])^2
// and dist(F, [-1, 1]), the fraction of samples with |F| > 1, and the samples of F themselves.
func Outside(n int, gamma float64, m int, seed uint64) (d2, d1, frac float64, vals []float64) {
	w := MajNoisy(n, gamma)
	r := rand.New(rand.NewPCG(seed, 0x9e3779b97f4a7c15))
	g := make([]float64, n)
	vals = make([]float64, m)
	for s := 0; s < m; s++ {
		for i := range g {
			g[i] = r.NormFloat64()
		}
		f := Eval(w, g)
		vals[s] = f
		if a := math.Abs(f); a > 1 {
			d2 += (a - 1) * (a - 1)
			d1 += a - 1
			frac++
		}
	}
	d2 /= float64(m)
	d1 /= float64(m)
	frac /= float64(m)
	return
}
