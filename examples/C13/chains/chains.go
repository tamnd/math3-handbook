// Package chains holds the programs of C13, Chapter 6: the AR(1) chain on the real line, its one-step
// minorization on an interval [-c, c], the split chain of Nummelin with its regeneration times, cycle estimates
// of π(f), the hitting time of a set with the bound of Foster's argument, and the Doeblin coupling of a chain on
// [0, 1] whose invariant law and distances are known in closed form. Every random function takes its own
// *rand.Rand, so a fixed seed gives a fixed result.
package chains

import (
	"math"
	"math/rand/v2"
)

// NormCDF is the standard normal distribution function Φ.
func NormCDF(x float64) float64 { return 0.5 * math.Erfc(-x/math.Sqrt2) }

// normPDF is the density at y of the normal law with mean m and standard deviation s.
func normPDF(y, m, s float64) float64 {
	z := (y - m) / s
	return math.Exp(-z*z/2) / (s * math.Sqrt(2*math.Pi))
}

// AR1 is the chain X_{n+1} = ρ X_n + sqrt(1 - ρ²) Z_{n+1} with i.i.d. standard normal Z_n and -1 < ρ < 1.
// Its kernel is P(x, ·) = N(ρx, 1 - ρ²).
type AR1 struct{ Rho float64 }

// S is the standard deviation sqrt(1 - ρ²) of one step.
func (a AR1) S() float64 { return math.Sqrt(1 - a.Rho*a.Rho) }

// Step draws one step from x.
func (a AR1) Step(x float64, r *rand.Rand) float64 { return a.Rho*x + a.S()*r.NormFloat64() }

// Density is the density at y of P(x, ·).
func (a AR1) Density(x, y float64) float64 { return normPDF(y, a.Rho*x, a.S()) }

// region minorization

// MinorDensity is g(y), the density at y of the normal law N(0, 1 - ρ²) moved out to |y| + |ρ| c. For |x| <= c,
// (y - ρx)² <= (|y| + |ρ| c)², so P(x, dy) >= g(y) dy: the measure g(y) dy is ε ν with ν = g/ε.
func (a AR1) MinorDensity(c, y float64) float64 {
	return normPDF(math.Abs(y)+math.Abs(a.Rho)*c, 0, a.S())
}

// MinorEps is ε = ∫ g = 2 Φ(-|ρ| c / sqrt(1 - ρ²)), the constant of the minorization on [-c, c].
func (a AR1) MinorEps(c float64) float64 { return 2 * NormCDF(-math.Abs(a.Rho)*c/a.S()) }

// SampleNu draws from ν = g/ε. If Z is standard normal given |Z| > |ρ|c/s, then T = s|Z| has the density
// proportional to exp(-T²/(2s²)) on T > |ρ|c, and y = sign(Z)(T - |ρ|c) has the density g/ε.
func (a AR1) SampleNu(c float64, r *rand.Rand) float64 {
	s := a.S()
	lim := math.Abs(a.Rho) * c / s
	for {
		z := r.NormFloat64()
		if math.Abs(z) > lim {
			return math.Copysign(s*math.Abs(z)-math.Abs(a.Rho)*c, z)
		}
	}
}

// SampleResidual draws from R(x, ·) = (P(x, ·) - ε ν)/(1 - ε) for |x| <= c, by rejection: draw y from P(x, ·)
// and keep it with the probability 1 - g(y)/p(x, y), which lies in [0, 1].
func (a AR1) SampleResidual(x, c float64, r *rand.Rand) float64 {
	for {
		y := a.Step(x, r)
		if r.Float64() >= a.MinorDensity(c, y)/a.Density(x, y) {
			return y
		}
	}
}

// endregion

// region split

// SplitStep makes one step of the split chain with C = [-c, c] from (x, y): it draws X' from ν if x is in C and
// y = 1, from R(x, ·) if x is in C and y = 0, and from P(x, ·) otherwise; then it draws the coin Y' with the
// probability ε of 1 if X' is in C, and Y' = 0 off C.
func (a AR1) SplitStep(x float64, y bool, c, eps float64, r *rand.Rand) (float64, bool) {
	var nx float64
	switch {
	case math.Abs(x) <= c && y:
		nx = a.SampleNu(c, r)
	case math.Abs(x) <= c:
		nx = a.SampleResidual(x, c, r)
	default:
		nx = a.Step(x, r)
	}
	return nx, math.Abs(nx) <= c && r.Float64() < eps
}

// SplitPath runs the split chain for n steps from X_0 = x0, with the coin Y_0 drawn as above. It returns
// X_0, ..., X_{n-1} and the regeneration times below n: the times k + 1 with X_k in C and Y_k = 1.
func (a AR1) SplitPath(x0, c float64, n int, r *rand.Rand) ([]float64, []int) {
	eps := a.MinorEps(c)
	path := make([]float64, n)
	var regen []int
	x, y := x0, math.Abs(x0) <= c && r.Float64() < eps
	for k := range n {
		path[k] = x
		if y && k+1 < n {
			regen = append(regen, k+1)
		}
		x, y = a.SplitStep(x, y, c, eps, r)
	}
	return path, regen
}

// Cycles runs the split chain from x0 until k complete cycles after the first regeneration time are seen. Cycle
// j runs from T_j to T_{j+1} - 1. It returns the lengths T_{j+1} - T_j and the cycle sums of f, for j = 1..k.
func (a AR1) Cycles(x0, c float64, f func(float64) float64, k int, r *rand.Rand) ([]int, []float64) {
	// region cycles
	eps := a.MinorEps(c)
	lengths := make([]int, 0, k)
	sums := make([]float64, 0, k)
	x, y := x0, math.Abs(x0) <= c && r.Float64() < eps
	started := false
	n, s := 0, 0.0
	for len(lengths) < k {
		if started {
			n++
			s += f(x)
		}
		if y { // the next time is a regeneration time
			if started {
				lengths = append(lengths, n)
				sums = append(sums, s)
			}
			started, n, s = true, 0, 0
		}
		x, y = a.SplitStep(x, y, c, eps, r)
	}
	return lengths, sums
	// endregion
}

// endregion

// RatioEstimate is the cycle estimate Σ sums / Σ lengths of π(f) with its standard error
// sqrt(Σ (Z_j - θ L_j)²) / Σ L_j, from the central limit theorem for the i.i.d. pairs (L_j, Z_j).
func RatioEstimate(lengths []int, sums []float64) (theta, se float64) {
	sl, sz := 0.0, 0.0
	for j := range lengths {
		sl += float64(lengths[j])
		sz += sums[j]
	}
	theta = sz / sl
	q := 0.0
	for j := range lengths {
		d := sums[j] - theta*float64(lengths[j])
		q += d * d
	}
	return theta, math.Sqrt(q) / sl
}

// region drift

// FoldedMean is E|m + s Z| for a standard normal Z and s > 0.
func FoldedMean(m, s float64) float64 {
	return s*math.Sqrt(2/math.Pi)*math.Exp(-m*m/(2*s*s)) + m*(1-2*NormCDF(-m/s))
}

// PV is (PV)(x) = E|ρx + sZ| for V(x) = |x|.
func (a AR1) PV(x float64) float64 { return FoldedMean(a.Rho*x, a.S()) }

// Gap is b = c - PV(c), the gap of V(x) = |x| off C = [-c, c]: PV(x) - V(x) <= -b for |x| > c, since
// PV(x) - x decreases on x >= 0 and PV is even.
func (a AR1) Gap(c float64) float64 { return c - a.PV(c) }

// HitTime is the first n >= 0 with |X_n| <= c, for the chain started at x.
func (a AR1) HitTime(x, c float64, r *rand.Rand) int {
	n := 0
	for math.Abs(x) > c {
		x = a.Step(x, r)
		n++
	}
	return n
}

// ReturnTime is the first n >= 1 with |X_n| <= c, for the chain started at x.
func (a AR1) ReturnTime(x, c float64, r *rand.Rand) int { return 1 + a.HitTime(a.Step(x, r), c, r) }

// endregion

// region doeblin

// The kernel Lin on [0, 1] is P(x, dy) = (1 + x y)/(1 + x/2) dy. For y < 1/2 the density decreases in x, and for
// y >= 1/2 it increases, so its infimum over x is g(y) = (1 + y)/(3/2) for y < 1/2 and 1 for y >= 1/2. The mass
// of g is ε = 11/12, and P(x, ·) >= g for every x: the Doeblin condition with m = 1.
const LinEps = 11.0 / 12

// LinDensity is the density at y of P(x, ·).
func LinDensity(x, y float64) float64 { return (1 + x*y) / (1 + x/2) }

// LinG is the common part g(y) of all P(x, ·).
func LinG(y float64) float64 {
	if y < 0.5 {
		return (1 + y) / 1.5
	}
	return 1
}

// LinStep draws from P(x, ·): the uniform law with the probability 1/(1 + x/2), and the density 2y otherwise.
func LinStep(x float64, r *rand.Rand) float64 {
	if r.Float64()*(1+x/2) < 1 {
		return r.Float64()
	}
	return math.Sqrt(r.Float64())
}

// LinNu draws from ν = g/ε: with the probability 5/11 from the density (1 + y)/(5/8) on [0, 1/2), by inversion,
// and otherwise from the uniform law on [1/2, 1].
func LinNu(r *rand.Rand) float64 {
	if r.Float64()*11 < 5 {
		return -1 + math.Sqrt(1+1.25*r.Float64())
	}
	return 0.5 + 0.5*r.Float64()
}

// LinResidual draws from (P(x, ·) - g)/(1 - ε) by rejection from P(x, ·).
func LinResidual(x float64, r *rand.Rand) float64 {
	for {
		y := LinStep(x, r)
		if r.Float64() >= LinG(y)/LinDensity(x, y) {
			return y
		}
	}
}

// Couple runs two copies from x and x2 with the coins of the Doeblin condition: at each step a coin with the
// probability ε of heads is tossed; on heads both copies move to one draw from ν and stay together; on tails each
// moves by its own residual kernel. It returns the paths up to n steps and the meeting time (n + 1 if none).
func Couple(x, x2 float64, n int, r *rand.Rand) ([]float64, []float64, int) {
	// region couple
	p, q := []float64{x}, []float64{x2}
	meet := n + 1
	for k := 1; k <= n; k++ {
		switch {
		case meet <= n:
			x = LinStep(x, r)
			x2 = x
		case r.Float64() < LinEps:
			x = LinNu(r)
			x2 = x
			meet = k
		default:
			x, x2 = LinResidual(x, r), LinResidual(x2, r)
		}
		p, q = append(p, x), append(q, x2)
	}
	return p, q, meet
	// endregion
}

// CoupleTime is the meeting time of Couple, without the paths. Its law is geometric: P(T > n) = (1 - ε)^n.
func CoupleTime(x, x2 float64, r *rand.Rand) int {
	for k := 1; ; k++ {
		if r.Float64() < LinEps {
			return k
		}
		x, x2 = LinResidual(x, r), LinResidual(x2, r)
	}
}

// LinPi is the invariant density (4 + 2y)/5 of Lin. The kernel is reversible with respect to it, since
// π(x) P(x, y) = (4/5)(1 + x y) is symmetric.
func LinPi(y float64) float64 { return (4 + 2*y) / 5 }

// LinTV is d_TV(P^n(x, ·), π) = ∫ (p_n - π)^+ for n >= 1. The density of μP is A + B y with A = μ(1/(1 + x/2))
// and B = μ(x/(1 + x/2)), so the density p_n of P^n(x, ·) stays linear, and (A, B) moves by the matrix of the
// integrals I_k = ∫_0^1 x^k/(1 + x/2) dx.
func LinTV(x float64, n int) float64 {
	l := math.Log(1.5)
	i0, i1, i2 := 2*l, 2-4*l, -3+8*l
	A, B := 1/(1+x/2), x/(1+x/2)
	for k := 1; k < n; k++ {
		A, B = A*i0+B*i1, A*i1+B*i2
	}
	al, be := A-0.8, B-0.4 // d(y) = al + be y has integral 0 on [0, 1]
	if be == 0 {
		return math.Max(al, 0)
	}
	y0 := math.Min(math.Max(-al/be, 0), 1)
	// integral of d over the part of [0, 1] where d > 0
	F := func(u, v float64) float64 { return al*(v-u) + be*(v*v-u*u)/2 }
	if be > 0 {
		return F(y0, 1)
	}
	return F(0, y0)
}

// LinLambda2 is the second eigenvalue I_0 + I_2 - 1 = 10 log(3/2) - 4 of the matrix of LinTV; the first is 1.
func LinLambda2() float64 { return 10*math.Log(1.5) - 4 }

// endregion

// Periodic is the chain on [0, 1] ∪ [2, 3] that jumps from [0, 1] to a uniform point of [2, 3] and back.
func Periodic(x float64, r *rand.Rand) float64 {
	if x <= 1 {
		return 2 + r.Float64()
	}
	return r.Float64()
}
