// Package blackscholes prices European options in the model of Black and
// Scholes: prices and Greeks in closed form, implied volatility by Newton's
// method guarded by bisection, simulation under the martingale measure with
// and without a control variate, delta hedging in discrete time, and call
// prices for all strikes from the forward equation of Dupire for a local
// volatility. It goes with Chapter 11 of volume P6, Stochastic Calculus.
//
// The generator is SplitMix64 with the Box-Muller transform, the same as in
// examples/P6/girsanov, so that the figure programs of the chapter can draw
// the same paths.
package blackscholes

import (
	"math"
)

// Source is a SplitMix64 generator.
type Source struct {
	state uint64
	spare float64
	full  bool
}

// NewSource returns a generator with the given seed.
func NewSource(seed uint64) *Source {
	return &Source{state: seed}
}

// Uint64 returns the next 64 random bits.
func (s *Source) Uint64() uint64 {
	s.state += 0x9e3779b97f4a7c15
	z := s.state
	z = (z ^ (z >> 30)) * 0xbf58476d1ce4e5b9
	z = (z ^ (z >> 27)) * 0x94d049bb133111eb
	return z ^ (z >> 31)
}

// Uniform returns a number in the open interval (0, 1).
func (s *Source) Uniform() float64 {
	return (float64(s.Uint64()>>11) + 0.5) / (1 << 53)
}

// Normal returns the next standard normal number. Box-Muller turns two
// uniforms into two normals, and Normal returns them one after the other.
func (s *Source) Normal() float64 {
	if s.full {
		s.full = false
		return s.spare
	}
	u, v := s.Uniform(), s.Uniform()
	r := math.Sqrt(-2 * math.Log(u))
	s.spare, s.full = r*math.Sin(2*math.Pi*v), true
	return r * math.Cos(2*math.Pi*v)
}

// MeanSE returns the sample mean of xs and its standard error.
func MeanSE(xs []float64) (mean, se float64) {
	var sum, sum2 float64
	for _, x := range xs {
		sum += x
		sum2 += x * x
	}
	n := float64(len(xs))
	mean = sum / n
	return mean, math.Sqrt((sum2/n - mean*mean) / (n - 1))
}

// SD returns the sample standard deviation of xs.
func SD(xs []float64) float64 {
	_, se := MeanSE(xs)
	return se * math.Sqrt(float64(len(xs)))
}

// Phi is the standard normal distribution function.
func Phi(x float64) float64 {
	return 0.5 * math.Erfc(-x/math.Sqrt2)
}

// Density is the standard normal density.
func Density(x float64) float64 {
	return math.Exp(-x*x/2) / math.Sqrt(2*math.Pi)
}

// D returns d1 and d2 for the stock price s, the strike k, the time to
// maturity t > 0, the rate r and the volatility sigma > 0.
func D(s, k, t, r, sigma float64) (d1, d2 float64) {
	v := sigma * math.Sqrt(t)
	d1 = (math.Log(s/k) + (r+sigma*sigma/2)*t) / v
	return d1, d1 - v
}

// Call returns the price of the European call by the formula of Black and
// Scholes.
func Call(s, k, t, r, sigma float64) float64 {
	// region call
	d1, d2 := D(s, k, t, r, sigma)
	return s*Phi(d1) - k*math.Exp(-r*t)*Phi(d2)
	// endregion
}

// Put returns the price of the European put.
func Put(s, k, t, r, sigma float64) float64 {
	d1, d2 := D(s, k, t, r, sigma)
	return k*math.Exp(-r*t)*Phi(-d2) - s*Phi(-d1)
}

// Digital returns the price of the claim 1{S_T > k}.
func Digital(s, k, t, r, sigma float64) float64 {
	_, d2 := D(s, k, t, r, sigma)
	return math.Exp(-r*t) * Phi(d2)
}

// Greeks returns the delta, the gamma, the vega and the theta of the call.
// The theta is the derivative in the calendar time, at a fixed maturity.
func Greeks(s, k, t, r, sigma float64) (delta, gamma, vega, theta float64) {
	d1, d2 := D(s, k, t, r, sigma)
	delta = Phi(d1)
	gamma = Density(d1) / (s * sigma * math.Sqrt(t))
	vega = s * Density(d1) * math.Sqrt(t)
	theta = -s*Density(d1)*sigma/(2*math.Sqrt(t)) - r*k*math.Exp(-r*t)*Phi(d2)
	return
}

// Bachelier returns the price of the call when r = 0 and S_T = s + sn B_T,
// for the normal volatility sn > 0.
func Bachelier(s, k, t, sn float64) float64 {
	v := sn * math.Sqrt(t)
	d := (s - k) / v
	return (s-k)*Phi(d) + v*Density(d)
}

// Binomial returns the state price q of the rise and the price of the call
// with the strike k in one period with r = 0, for a stock at s that goes to
// up or down, with down < s < up.
func Binomial(s, up, down, k float64) (q, call float64) {
	q = (s - down) / (up - down)
	return q, q*math.Max(up-k, 0) + (1-q)*math.Max(down-k, 0)
}

// ImpliedVol returns the volatility sigma with Call(s, k, t, r, sigma) =
// price, for a price strictly between max(s - k e^{-rt}, 0) and s. It keeps a
// bracket [lo, hi] of the root, takes Newton steps inside it, and bisects
// when a Newton step leaves the bracket.
func ImpliedVol(price, s, k, t, r float64) float64 {
	lo, hi := 0.0, 1.0
	for Call(s, k, t, r, hi) < price && hi < 1e6 {
		lo, hi = hi, 2*hi
	}
	sigma := 0.5 * (lo + hi)
	// region implied
	for i := 0; i < 100 && hi-lo > 1e-15; i++ {
		c := Call(s, k, t, r, sigma)
		if c > price {
			hi = sigma
		} else {
			lo = sigma
		}
		_, _, vega, _ := Greeks(s, k, t, r, sigma)
		next := sigma - (c-price)/vega
		if !(next > lo && next < hi) {
			next = 0.5 * (lo + hi)
		}
		if math.Abs(next-sigma) < 1e-14 {
			return next
		}
		sigma = next
	}
	// endregion
	return sigma
}

// Simulate draws n values of S_T = s exp((r - sigma^2/2) t + sigma sqrt(t) Z)
// under the martingale measure. It returns the samples of the discounted
// payoff e^{-rt} (S_T - k)^+ and of the same payoff with the control variate
// e^{-rt} S_T - s, whose mean is 0, with the coefficient fitted on the
// sample.
func Simulate(src *Source, n int, s, k, t, r, sigma float64) (plain, controlled []float64) {
	plain = make([]float64, n)
	control := make([]float64, n)
	disc := math.Exp(-r * t)
	for i := range plain {
		st := s * math.Exp((r-sigma*sigma/2)*t+sigma*math.Sqrt(t)*src.Normal())
		plain[i] = disc * math.Max(st-k, 0)
		control[i] = disc*st - s
	}
	mp, _ := MeanSE(plain)
	mc, _ := MeanSE(control)
	var cov, vc float64
	for i := range plain {
		cov += (plain[i] - mp) * (control[i] - mc)
		vc += (control[i] - mc) * (control[i] - mc)
	}
	b := cov / vc
	controlled = make([]float64, n)
	for i := range plain {
		controlled[i] = plain[i] - b*control[i]
	}
	return plain, controlled
}

// HedgePath follows one path of the stock under P, with the mean return mu,
// at n + 1 equally spaced dates of [0, t]. At each date but the last it holds
// the delta of the call for the volatility sigma and puts the rest of the
// portfolio in the bond. It returns the stock prices, the values of the
// portfolio and the prices v(t_i, S_{t_i}) of the call at the dates.
func HedgePath(src *Source, n int, s, k, t, r, mu, sigma float64) (stock, value, price []float64) {
	h := t / float64(n)
	stock = make([]float64, n+1)
	value = make([]float64, n+1)
	price = make([]float64, n+1)
	stock[0], value[0], price[0] = s, Call(s, k, t, r, sigma), Call(s, k, t, r, sigma)
	// region hedge
	for i := 0; i < n; i++ {
		delta, _, _, _ := Greeks(stock[i], k, t-float64(i)*h, r, sigma)
		bond := value[i] - delta*stock[i]
		stock[i+1] = stock[i] * math.Exp((mu-sigma*sigma/2)*h+sigma*math.Sqrt(h)*src.Normal())
		value[i+1] = delta*stock[i+1] + bond*math.Exp(r*h)
		if i+1 < n {
			price[i+1] = Call(stock[i+1], k, t-float64(i+1)*h, r, sigma)
		} else {
			price[n] = math.Max(stock[n]-k, 0)
		}
	}
	// endregion
	return stock, value, price
}

// HedgeErrors returns, for paths paths, the error V_T - (S_T - k)^+ of the
// delta hedge rebalanced at n dates.
func HedgeErrors(src *Source, paths, n int, s, k, t, r, mu, sigma float64) []float64 {
	out := make([]float64, paths)
	for j := range out {
		_, value, price := HedgePath(src, n, s, k, t, r, mu, sigma)
		out[j] = value[n] - price[n]
	}
	return out
}

// CEV is the local volatility 0.2 sqrt(100/x) of the chapter, so that the
// stock moves by sigma(x) x = 2 sqrt(x).
func CEV(x float64) float64 {
	return 0.2 * math.Sqrt(100/x)
}

// Dupire solves the forward equation of Dupire,
//
//	dC/dT = (1/2) sigma(K)^2 K^2 C_KK - r K C_K,  C(0, K) = (s - K)^+,
//
// on the strikes K = j dk, j = 0, ..., m, with dk = kmax/m, by explicit steps
// of the length t/steps. The boundary values are C = s at K = 0 and C = 0 at
// K = kmax. It returns the strikes and the call prices at the maturity t.
func Dupire(s, r, t, kmax float64, m, steps int, sigma func(float64) float64) (strikes, calls []float64) {
	dk, dt := kmax/float64(m), t/float64(steps)
	strikes = make([]float64, m+1)
	calls = make([]float64, m+1)
	a := make([]float64, m+1)
	for j := range strikes {
		strikes[j] = float64(j) * dk
		calls[j] = math.Max(s-strikes[j], 0)
		if j > 0 {
			v := sigma(strikes[j]) * strikes[j]
			a[j] = v * v / 2
		}
	}
	next := make([]float64, m+1)
	for n := 0; n < steps; n++ {
		next[0], next[m] = s, 0
		for j := 1; j < m; j++ {
			second := (calls[j+1] - 2*calls[j] + calls[j-1]) / (dk * dk)
			first := (calls[j+1] - calls[j-1]) / (2 * dk)
			next[j] = calls[j] + dt*(a[j]*second-r*strikes[j]*first)
		}
		calls, next = next, calls
	}
	return strikes, calls
}

// LocalVolMC draws n values of the discounted payoff e^{-rt} (S_t - k)^+ for
// dS = r S dt + sigma(S) S dB, by the Euler scheme with the given steps. A
// path that reaches 0 stays there.
func LocalVolMC(src *Source, n, steps int, s, k, t, r float64, sigma func(float64) float64) []float64 {
	h := t / float64(steps)
	out := make([]float64, n)
	for i := range out {
		x := s
		for j := 0; j < steps; j++ {
			z := src.Normal()
			if x > 0 {
				x += r*x*h + sigma(x)*x*math.Sqrt(h)*z
				if x < 0 {
					x = 0
				}
			}
		}
		out[i] = math.Exp(-r*t) * math.Max(x-k, 0)
	}
	return out
}
