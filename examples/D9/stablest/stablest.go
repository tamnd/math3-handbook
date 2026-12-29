// Package stablest has the programs of D9 Chapter 10. It computes the Gaussian quadrant probability Lambda_rho(a, b)
// in two independent ways, its derivatives and the matrix of Section 10.3, and the function of the semigroup proof of
// Section 10.4 for two intervals on the line. It gives the quotient of the cut test of Section 10.7 with the point of
// its minimum, and it builds the balanced functions of the table of Section 10.1 on 15 bits.
package stablest

import (
	"math"
	"math/big"

	"github.com/tamnd/math3-handbook/examples/D9/noise"
	"github.com/tamnd/math3-handbook/examples/D9/walsh"
)

// Phi is the distribution function of N(0, 1).
func Phi(x float64) float64 { return 0.5 * math.Erfc(-x/math.Sqrt2) }

// PhiInv is the inverse of Phi on (0, 1). It is -Inf at 0 and +Inf at 1.
func PhiInv(p float64) float64 {
	if p < 0.5 {
		return -math.Sqrt2 * math.Erfcinv(2*p)
	}
	return math.Sqrt2 * math.Erfcinv(2*(1-p))
}

// Density is the density phi of N(0, 1).
func Density(x float64) float64 { return math.Exp(-x*x/2) / math.Sqrt(2*math.Pi) }

// Density2 is the density of the standard bivariate normal law with correlation rho at (s, t).
func Density2(rho, s, t float64) float64 {
	q := 1 - rho*rho
	return math.Exp(-(s*s-2*rho*s*t+t*t)/(2*q)) / (2 * math.Pi * math.Sqrt(q))
}

// gauss returns the nodes and weights of the Gauss-Legendre rule with m points on [-1, 1], by Newton's method on the
// Legendre polynomial P_m.
func gauss(m int) (x, w []float64) {
	x, w = make([]float64, m), make([]float64, m)
	for i := range m {
		z := math.Cos(math.Pi * (float64(i) + 0.75) / (float64(m) + 0.5))
		var dp float64
		for range 100 {
			p0, p1 := 1.0, z
			for k := 2; k <= m; k++ {
				p0, p1 = p1, ((2*float64(k)-1)*z*p1-(float64(k)-1)*p0)/float64(k)
			}
			dp = float64(m) * (z*p1 - p0) / (z*z - 1)
			dz := p1 / dp
			z -= dz
			if math.Abs(dz) < 1e-16 {
				break
			}
		}
		x[i], w[i] = z, 2/((1-z*z)*dp*dp)
	}
	return x, w
}

var gx, gw = gauss(20)

// integrate applies the Gauss-Legendre rule with 20 points on each of k equal pieces of [lo, hi].
func integrate(f func(float64) float64, lo, hi float64, k int) float64 {
	h := (hi - lo) / float64(k)
	s := 0.0
	for j := range k {
		c := lo + h*(float64(j)+0.5)
		for i, xi := range gx {
			s += gw[i] * f(c+h/2*xi)
		}
	}
	return s * h / 2
}

// Lambda returns Lambda_rho(a, b) = Pr[U <= Phi^{-1}(a), V <= Phi^{-1}(b)] for a rho-correlated normal pair (U, V), with
// -1 < rho < 1 and a, b in [0, 1]. It uses the formula of Section 10.2 with the angle u = arcsin r:
// Lambda_rho(a, b) = ab + (1/(2 pi)) int_0^{arcsin rho} exp(-(s^2 - 2 s t sin u + t^2)/(2 cos^2 u)) du.
// The integrand lies in [0, 1], and its peak near u = pi/2 for s close to t is narrow, so the rule uses 64 pieces.
func Lambda(rho, a, b float64) float64 { return LambdaPieces(rho, a, b, 64) }

// LambdaPieces is Lambda with the rule on k pieces of [0, arcsin rho].
func LambdaPieces(rho, a, b float64, k int) float64 {
	if a <= 0 || b <= 0 {
		return 0
	}
	if a >= 1 {
		return b
	}
	if b >= 1 {
		return a
	}
	s, t := PhiInv(a), PhiInv(b)
	switch {
	case math.IsInf(s, -1) || math.IsInf(t, -1):
		return 0
	case math.IsInf(s, 1):
		return b
	case math.IsInf(t, 1):
		return a
	}
	f := func(u float64) float64 {
		c := math.Cos(u)
		return math.Exp(-(s*s - 2*s*t*math.Sin(u) + t*t) / (2 * c * c))
	}
	return a*b + integrate(f, 0, math.Asin(rho), k)/(2*math.Pi)
}

// LambdaByX returns Lambda_rho(a, b) by the second formula int_{-inf}^s phi(x) Phi((t - rho x)/sqrt(1 - rho^2)) dx,
// cut at x = -12; the part left out is at most Phi(-12) < 2e-32. It is a check of Lambda by an independent route.
func LambdaByX(rho, a, b float64) float64 {
	s, t := PhiInv(a), PhiInv(b)
	if s <= -12 {
		return 0
	}
	q := math.Sqrt(1 - rho*rho)
	f := func(x float64) float64 { return Density(x) * Phi((t-rho*x)/q) }
	return integrate(f, -12, s, 200)
}

// Partial returns the partial derivative of Lambda_rho in a, Phi((t - rho s)/sqrt(1 - rho^2)).
func Partial(rho, a, b float64) float64 {
	s, t := PhiInv(a), PhiInv(b)
	return Phi((t - rho*s) / math.Sqrt(1-rho*rho))
}

// Hessian returns the second derivatives J_aa, J_ab, J_bb of J = Lambda_rho at (a, b) in (0, 1)^2 by the formulas
// of Section 10.3: J_ab = phi_2(s, t)/(phi(s) phi(t)), J_aa = -rho phi_2(s, t)/phi(s)^2, J_bb = -rho phi_2(s, t)/phi(t)^2.
func Hessian(rho, a, b float64) (aa, ab, bb float64) {
	s, t := PhiInv(a), PhiInv(b)
	d, ps, pt := Density2(rho, s, t), Density(s), Density(t)
	return -rho * d / (ps * ps), d / (ps * pt), -rho * d / (pt * pt)
}

// Matrix returns the matrix M = [[J_aa, rho J_ab], [rho J_ab, J_bb]] of Section 10.3 and its two eigenvalues, the
// larger one first.
func Matrix(rho, a, b float64) (m [2][2]float64, hi, lo float64) {
	aa, ab, bb := Hessian(rho, a, b)
	m = [2][2]float64{{aa, rho * ab}, {rho * ab, bb}}
	tr, det := aa+bb, aa*bb-rho*rho*ab*ab
	disc := math.Sqrt(math.Max(tr*tr/4-det, 0))
	return m, tr/2 + disc, tr/2 - disc
}

// IntervalNoise returns U_r 1_[lo, hi] at x, the probability that r x + sqrt(1 - r^2) W lies in [lo, hi].
func IntervalNoise(r, lo, hi, x float64) float64 {
	q := math.Sqrt(1 - r*r)
	return Phi((hi-r*x)/q) - Phi((lo-r*x)/q)
}

// FlowValue returns Psi(t) = E[J(f_t(G), g_t(G'))] for f = 1_[f0, f1] and g = 1_[g0, g1] on the line, with
// f_t = U_{e^{-t}} f, t > 0, and J = Lambda_rho. The pair is G and G' = rho G + sqrt(1 - rho^2) W. The program sums
// over a square grid with the step h on [-8, 8]^2 in (G, W); the mass outside the square is below 2e-15. It uses
// Lambda on 8 pieces, which is enough for |rho| <= 1/2.
func FlowValue(rho, t, f0, f1, g0, g1, h float64) float64 {
	r := math.Exp(-t)
	q := math.Sqrt(1 - rho*rho)
	m := int(math.Round(16 / h))
	w := make([]float64, m+1)
	for i := range w {
		w[i] = Density(-8+float64(i)*h) * h
	}
	s := 0.0
	for i := 0; i <= m; i++ {
		x := -8 + float64(i)*h
		fx := IntervalNoise(r, f0, f1, x)
		for j := 0; j <= m; j++ {
			y := rho*x + q*(-8+float64(j)*h)
			s += w[i] * w[j] * LambdaPieces(rho, fx, IntervalNoise(r, g0, g1, y), 8)
		}
	}
	return s
}

// IntervalPair returns Pr[G in [f0, f1], G' in [g0, g1]] for a rho-correlated pair, the value Psi(0) of the flow.
func IntervalPair(rho, f0, f1, g0, g1 float64) float64 {
	q := math.Sqrt(1 - rho*rho)
	f := func(x float64) float64 { return Density(x) * (Phi((g1-rho*x)/q) - Phi((g0-rho*x)/q)) }
	return integrate(f, f0, f1, 200)
}

// Quotient returns (arccos(rho)/pi) / ((1 - rho)/2), the quotient of the two acceptance probabilities of the cut
// test of Section 10.7.
func Quotient(rho float64) float64 { return (math.Acos(rho) / math.Pi) / ((1 - rho) / 2) }

// GoemansWilliamson returns the angle theta* in (pi/2, pi) with 1 - cos theta = theta sin theta, found by bisection
// on k(theta) = 1 - cos theta - theta sin theta, which increases there, with an interval [lo, hi] of length below
// 1e-15 that holds theta*. It also returns rho* = cos theta* and the smallest quotient q* = 2 theta*/(pi (1 - cos theta*)).
func GoemansWilliamson() (lo, hi, rho, q float64) {
	k := func(x float64) float64 { return 1 - math.Cos(x) - x*math.Sin(x) }
	lo, hi = math.Pi/2, math.Pi
	for hi-lo > 1e-15 {
		mid := (lo + hi) / 2
		if k(mid) < 0 {
			lo = mid
		} else {
			hi = mid
		}
	}
	th := (lo + hi) / 2
	return lo, hi, math.Cos(th), 2 * th / (math.Pi * (1 - math.Cos(th)))
}

// Psi returns ln ln(1/eps) / ln(1/eps), the rate of the theorem of Section 10.5.
func Psi(eps float64) float64 {
	l := math.Log(1 / eps)
	return math.Log(l) / l
}

// A balanced function of the table of Section 10.1, on 15 bits.
type Entry struct {
	Name   string
	Values []int64
}

// Table returns the functions of the table: the dictator, the majority of 15, the cycle of 15 majorities of three
// neighbours, and the halfspaces sgn(w x_1 + x_2 + ... + x_15) for w = 5, 9 and 13. All are odd, so balanced.
func Table() []Entry {
	const n = 15
	ones := func(w int64) []int64 {
		a := make([]int64, n)
		for i := range a {
			a[i] = 1
		}
		a[0] = w
		return a
	}
	cycle := func(x int) int64 {
		bit := func(i int) int64 { return 1 - 2*int64(x>>(i%n)&1) }
		var s int64
		for i := range n {
			if bit(i)+bit(i+1)+bit(i+2) > 0 {
				s++
			} else {
				s--
			}
		}
		if s > 0 {
			return 1
		}
		return -1
	}
	return []Entry{
		{"dictator", walsh.Values(n, func(x int) int64 { return 1 - 2*int64(x&1) })},
		{"weight 13", walsh.Values(n, noise.Halfspace(0, ones(13)))},
		{"weight 9", walsh.Values(n, noise.Halfspace(0, ones(9)))},
		{"weight 5", walsh.Values(n, noise.Halfspace(0, ones(5)))},
		{"cycle", walsh.Values(n, cycle)},
		{"majority", walsh.Values(n, walsh.Majority(n))},
	}
}

// MaxInfluence returns the largest influence of a function with values 1 and -1.
func MaxInfluence(v []int64) *big.Rat {
	m := new(big.Rat)
	for _, r := range noise.Influences(v) {
		if r.Cmp(m) > 0 {
			m = r
		}
	}
	return m
}

// Mean returns E f.
func Mean(v []int64) *big.Rat {
	var s int64
	for _, x := range v {
		s += x
	}
	return big.NewRat(s, int64(len(v)))
}

// LowDegreeInfluences returns Inf_i^{<=k}[f], the sum of hat f(S)^2 over the sets S with i in S and |S| <= k.
func LowDegreeInfluences(v []int64, k int) []*big.Rat {
	c := walsh.Coefficients(v)
	n := noise.Dim(v)
	r := make([]*big.Rat, n)
	for i := range r {
		r[i] = new(big.Rat)
	}
	for s, cs := range c {
		size := 0
		for i := range n {
			if s>>i&1 == 1 {
				size++
			}
		}
		if size == 0 || size > k {
			continue
		}
		sq := new(big.Rat).Mul(cs, cs)
		for i := range n {
			if s>>i&1 == 1 {
				r[i].Add(r[i], sq)
			}
		}
	}
	return r
}
