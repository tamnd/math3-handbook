// Package impsamp holds the importance samplers of C13, Chapter 4: the plain and the self-normalized estimator,
// the effective sample size, exponential tilting for sums of coin tosses, Siegmund's algorithm for the ruin
// probability of a random walk, defensive mixtures and multiple importance sampling with the balance heuristic.
package impsamp

import (
	"math"
	"math/rand/v2"

	"github.com/tamnd/math3-handbook/examples/C13/mcint"
)

// Plain is the importance sampling estimator of pi(f) from n draws x of the proposal: the average of w(x) f(x),
// where w = pi/q is the importance weight.
func Plain(n int, draw func() float64, w, f func(float64) float64) mcint.Welford {
	var acc mcint.Welford
	// region plain
	for range n {
		x := draw()
		acc.Add(w(x) * f(x))
	}
	// endregion
	return acc
}

// SelfNormalized returns the self-normalized estimate sum w_i f_i / sum w_i from the weights ws and the values fs,
// with the standard error sqrt(sum w_i^2 (f_i - est)^2) / sum w_i of the central limit theorem.
func SelfNormalized(ws, fs []float64) (est, se float64) {
	// region selfnorm
	var sw, swf float64
	for i, w := range ws {
		sw += w
		swf += w * fs[i]
	}
	est = swf / sw
	var s2 float64
	for i, w := range ws {
		d := w * (fs[i] - est)
		s2 += d * d
	}
	se = math.Sqrt(s2) / sw
	// endregion
	return est, se
}

// ESS is the effective sample size (sum w)^2 / sum w^2 of the weights ws.
func ESS(ws []float64) float64 {
	var s, s2 float64
	for _, w := range ws {
		s += w
		s2 += w * w
	}
	return s * s / s2
}

// NormalTail is P(Z > a) for a standard normal Z.
func NormalTail(a float64) float64 { return mcint.NormalTail(a) }

// NormalPdf is the standard normal density.
func NormalPdf(x float64) float64 { return math.Exp(-x*x/2) / math.Sqrt(2*math.Pi) }

// ShiftedTail estimates P(Z > a) from n draws of the proposal N(mu, 1). The weight is
// phi(x)/phi(x - mu) = exp(-mu x + mu^2/2).
func ShiftedTail(a, mu float64, n int, r *rand.Rand) mcint.Welford {
	return Plain(n,
		func() float64 { return mu + r.NormFloat64() },
		func(x float64) float64 { return math.Exp(-mu*x + mu*mu/2) },
		func(x float64) float64 {
			if x > a {
				return 1
			}
			return 0
		})
}

// ShiftedSecondMoment is the second moment E_q[(w 1{X > a})^2] = e^(mu^2) P(Z > a + mu) of one term of
// ShiftedTail.
func ShiftedSecondMoment(a, mu float64) float64 {
	return math.Exp(mu*mu) * NormalTail(a+mu)
}

// BestShift is the shift mu > 0 that minimizes ShiftedSecondMoment(a, mu). It solves
// 2 mu P(Z > a + mu) = phi(a + mu) by bisection; the left side minus the right side is negative at mu = 0 and
// positive at mu = a + 1.
func BestShift(a float64) float64 {
	g := func(mu float64) float64 { return 2*mu*NormalTail(a+mu) - NormalPdf(a+mu) }
	lo, hi := 0.0, a+1
	for range 200 {
		m := (lo + hi) / 2
		if g(m) < 0 {
			lo = m
		} else {
			hi = m
		}
	}
	return (lo + hi) / 2
}

// ExpTail estimates P(Z > a) from n draws of the proposal a + E/lambda, with E standard exponential. The proposal
// lives on (a, infinity), so every draw counts.
func ExpTail(a, lambda float64, n int, r *rand.Rand) mcint.Welford {
	return Plain(n,
		func() float64 { return a + r.ExpFloat64()/lambda },
		func(x float64) float64 { return NormalPdf(x) / (lambda * math.Exp(-lambda*(x-a))) },
		func(float64) float64 { return 1 })
}

// ExpSecondMoment is the second moment of one term of ExpTail, in closed form:
// e^(lambda^2/4 - lambda a) erfc(a - lambda/2) / (4 lambda sqrt(pi)).
func ExpSecondMoment(a, lambda float64) float64 {
	return math.Exp(lambda*lambda/4-lambda*a) * math.Erfc(a-lambda/2) / (4 * lambda * math.Sqrt(math.Pi))
}

// BinomialTail is P(S >= k) for S binomial with n trials and success probability p, summed with logarithms.
func BinomialTail(n, k int, p float64) float64 {
	s := 0.0
	for j := k; j <= n; j++ {
		s += math.Exp(logChoose(n, j) + float64(j)*math.Log(p) + float64(n-j)*math.Log1p(-p))
	}
	return s
}

func logChoose(n, j int) float64 {
	a, _ := math.Lgamma(float64(n + 1))
	b, _ := math.Lgamma(float64(j + 1))
	c, _ := math.Lgamma(float64(n - j + 1))
	return a - b - c
}

// CoinRate is the rate I(a) = a log(a/p) + (1 - a) log((1 - a)/(1 - p)) of a coin with success probability p.
func CoinRate(a, p float64) float64 {
	return a*math.Log(a/p) + (1-a)*math.Log((1-a)/(1-p))
}

// TiltedCoins estimates P(S_n >= k) for n coins with success probability p, from runs of n coins with success
// probability p1. One run with S successes returns the likelihood ratio (p/p1)^S ((1-p)/(1-p1))^(n-S) if S >= k
// and 0 otherwise. The tilt with mean a = k/n uses p1 = a.
func TiltedCoins(n, k int, p, p1 float64, runs int, r *rand.Rand) mcint.Welford {
	var acc mcint.Welford
	lu, ld := math.Log(p/p1), math.Log((1-p)/(1-p1))
	for range runs {
		s := 0
		for range n {
			if r.Float64() < p1 {
				s++
			}
		}
		if s >= k {
			acc.Add(math.Exp(float64(s)*lu + float64(n-s)*ld))
		} else {
			acc.Add(0)
		}
	}
	return acc
}

// TiltedSecondMoment is the exact second moment of one term of TiltedCoins: the sum over j >= k of
// C(n, j) p^(2j) (1-p)^(2(n-j)) / (p1^j (1-p1)^(n-j)).
func TiltedSecondMoment(n, k int, p, p1 float64) float64 {
	s := 0.0
	for j := k; j <= n; j++ {
		fj := float64(j)
		s += math.Exp(logChoose(n, j) + fj*(2*math.Log(p)-math.Log(p1)) +
			float64(n-j)*(2*math.Log1p(-p)-math.Log1p(-p1)))
	}
	return s
}

// Siegmund runs the walk with increments from the tilted law until it passes u, and returns e^(-gamma S_tau).
// Its mean is the ruin probability P(sup_n S_n > u) of the walk with the original increments.
func Siegmund(u, gamma float64, tilted func() float64) float64 {
	// region siegmund
	s := 0.0
	for s <= u {
		s += tilted()
	}
	return math.Exp(-gamma * s)
	// endregion
}

// UniformGamma is the root gamma > 0 of E e^(gamma X) = 1 for X uniform on [-c, b], with c > b > 0, that is of
// (e^(gamma b) - e^(-gamma c)) / (gamma (b + c)) = 1. It uses bisection on [1e-6, 50].
func UniformGamma(c, b float64) float64 {
	h := func(g float64) float64 { return (math.Exp(g*b)-math.Exp(-g*c))/(g*(b+c)) - 1 }
	lo, hi := 1e-6, 50.0
	for range 200 {
		m := (lo + hi) / 2
		if h(m) < 0 {
			lo = m
		} else {
			hi = m
		}
	}
	return (lo + hi) / 2
}

// UniformTilted draws from the density proportional to e^(gamma x) on [-c, b], by the inverse of its
// distribution function.
func UniformTilted(c, b, gamma float64, r *rand.Rand) float64 {
	e0, e1 := math.Exp(-gamma*c), math.Exp(gamma*b)
	return math.Log(e0+r.Float64()*(e1-e0)) / gamma
}

// CrudeRuin is the fraction of n walks with increments from draw that pass u within the first steps steps.
func CrudeRuin(u float64, steps, n int, draw func() float64) mcint.Welford {
	var acc mcint.Welford
	for range n {
		s, hit := 0.0, 0.0
		for range steps {
			s += draw()
			if s > u {
				hit = 1
				break
			}
		}
		acc.Add(hit)
	}
	return acc
}

// Density is a law on the line with a density that we can evaluate and a way to draw from it.
type Density struct {
	Pdf  func(float64) float64
	Draw func(*rand.Rand) float64
}

// Normal is the normal law with mean m and standard deviation s.
func Normal(m, s float64) Density {
	return Density{
		Pdf:  func(x float64) float64 { return NormalPdf((x-m)/s) / s },
		Draw: func(r *rand.Rand) float64 { return m + s*r.NormFloat64() },
	}
}

// Defensive estimates pi(f) from n draws of the defensive mixture a pi + (1 - a) q, with the weight
// pi(x) / (a pi(x) + (1 - a) q(x)), which is at most 1/a.
func Defensive(n int, a float64, pi, q Density, f func(float64) float64, r *rand.Rand) mcint.Welford {
	var acc mcint.Welford
	// region defensive
	for range n {
		var x float64
		if r.Float64() < a {
			x = pi.Draw(r)
		} else {
			x = q.Draw(r)
		}
		p := pi.Pdf(x)
		acc.Add(p / (a*p + (1-a)*q.Pdf(x)) * f(x))
	}
	// endregion
	return acc
}

// Balance estimates the integral of g from ns[j] draws of each proposal qs[j], with the balance heuristic: each
// draw x adds g(x) / sum_k ns[k] q_k(x).
func Balance(ns []int, qs []Density, g func(float64) float64, r *rand.Rand) float64 {
	sum := 0.0
	// region balance
	for j, q := range qs {
		for range ns[j] {
			x := q.Draw(r)
			d := 0.0
			for k, qk := range qs {
				d += float64(ns[k]) * qk.Pdf(x)
			}
			sum += g(x) / d
		}
	}
	// endregion
	return sum
}
