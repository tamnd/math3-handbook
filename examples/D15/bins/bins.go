// Package bins has the programs of D15 Chapter 2. It computes the birthday probability and the mean of the coupon
// collector exactly, the exact tails of binomial sums and the Chernoff bounds of Section 2.2, the median trick of
// Section 2.3, the Poisson law of Section 2.5, and the layers of the proof for two choices of Section 2.7. It throws
// m balls into n bins with one choice, with d choices, and with one choice in each half and ties to the left.
package bins

import (
	"math"
	"math/big"
	"math/rand/v2"
)

// Birthday returns the probability that k people, each with one of days equally likely birthdays, independently,
// include two with the same birthday.
func Birthday(k, days int) *big.Rat {
	q := big.NewRat(1, 1)
	for i := 0; i < k; i++ {
		q.Mul(q, big.NewRat(int64(days-i), int64(days)))
	}
	return new(big.Rat).Sub(big.NewRat(1, 1), q)
}

// Harmonic returns H_n = 1 + 1/2 + ... + 1/n.
func Harmonic(n int) *big.Rat {
	h := new(big.Rat)
	for i := 1; i <= n; i++ {
		h.Add(h, big.NewRat(1, int64(i)))
	}
	return h
}

// CouponMean returns n H_n, the mean number of draws until all n kinds are seen.
func CouponMean(n int) *big.Rat {
	return new(big.Rat).Mul(big.NewRat(int64(n), 1), Harmonic(n))
}

// CouponTail returns P(T > t) for the coupon collector with n kinds, by inclusion and exclusion over the kinds that
// are missing after t draws.
func CouponTail(n, t int) *big.Rat {
	s := new(big.Rat)
	b := big.NewInt(1)
	for j := 1; j <= n; j++ {
		b.Mul(b, big.NewInt(int64(n-j+1)))
		b.Quo(b, big.NewInt(int64(j)))
		q := new(big.Rat).SetFrac(new(big.Int).Exp(big.NewInt(int64(n-j)), big.NewInt(int64(t)), nil),
			new(big.Int).Exp(big.NewInt(int64(n)), big.NewInt(int64(t)), nil))
		q.Mul(q, new(big.Rat).SetInt(b))
		if j%2 == 1 {
			s.Add(s, q)
		} else {
			s.Sub(s, q)
		}
	}
	return s
}

// BinomPMF returns the law of Bin(n, p) as n + 1 exact numbers.
func BinomPMF(n int, p *big.Rat) []*big.Rat {
	// p = a/b and 1 - p = c/b, so P(X = k) = C(n, k) a^k c^(n-k)/b^n.
	a, b := p.Num(), p.Denom()
	c := new(big.Int).Sub(b, a)
	pa := make([]*big.Int, n+1)
	pc := make([]*big.Int, n+1)
	pa[0], pc[0] = big.NewInt(1), big.NewInt(1)
	for k := 1; k <= n; k++ {
		pa[k] = new(big.Int).Mul(pa[k-1], a)
		pc[k] = new(big.Int).Mul(pc[k-1], c)
	}
	den := new(big.Int).Exp(b, big.NewInt(int64(n)), nil)
	f := make([]*big.Rat, n+1)
	bin := big.NewInt(1)
	for k := 0; k <= n; k++ {
		if k > 0 {
			bin.Mul(bin, big.NewInt(int64(n-k+1)))
			bin.Quo(bin, big.NewInt(int64(k)))
		}
		x := new(big.Int).Mul(bin, pa[k])
		x.Mul(x, pc[n-k])
		f[k] = new(big.Rat).SetFrac(x, den)
	}
	return f
}

// UpperTails returns P(X >= a) for a = 0, ..., n + 1, from a law f on {0, ..., n}.
func UpperTails(f []*big.Rat) []*big.Rat {
	n := len(f) - 1
	t := make([]*big.Rat, n+2)
	t[n+1] = new(big.Rat)
	for a := n; a >= 0; a-- {
		t[a] = new(big.Rat).Add(t[a+1], f[a])
	}
	return t
}

// F returns a rational number as a float64.
func F(r *big.Rat) float64 {
	x, _ := r.Float64()
	return x
}

// Chernoff returns the bound (e^delta/(1 + delta)^(1 + delta))^mu of thm:bins-chernoff, for delta > 0.
func Chernoff(mu, delta float64) float64 {
	return math.Exp(mu * (delta - (1+delta)*math.Log1p(delta)))
}

// ChernoffLower returns the bound (e^(-delta)/(1 - delta)^(1 - delta))^mu of the lower tail, for 0 < delta < 1.
func ChernoffLower(mu, delta float64) float64 {
	return math.Exp(mu * (-delta - (1-delta)*math.Log1p(-delta)))
}

// Throw puts m balls into n bins. Each ball looks at d bins, chosen independently and uniformly at random with
// replacement, and goes into one with the fewest balls; a tie goes to the bin that was chosen first. With d = 1 each
// ball goes into a uniform random bin. Throw returns the loads.
func Throw(n, m, d int, r *rand.Rand) []int32 {
	loads := make([]int32, n)
	for range m {
		best := r.IntN(n)
		for j := 1; j < d; j++ {
			c := r.IntN(n)
			if loads[c] < loads[best] {
				best = c
			}
		}
		loads[best]++
	}
	return loads
}

// ThrowLeft puts m balls into n bins, n even, split into a left half 0, ..., n/2 - 1 and a right half. Each ball
// chooses one bin uniformly in each half and goes into the one with fewer balls; a tie goes to the left.
func ThrowLeft(n, m int, r *rand.Rand) []int32 {
	loads := make([]int32, n)
	h := n / 2
	for range m {
		a := r.IntN(h)
		b := h + r.IntN(h)
		if loads[b] < loads[a] {
			loads[b]++
		} else {
			loads[a]++
		}
	}
	return loads
}

// MaxLoad returns the largest load.
func MaxLoad(loads []int32) int {
	m := int32(0)
	for _, x := range loads {
		m = max(m, x)
	}
	return int(m)
}

// Counts returns c with c[k] the number of bins with load k, for k = 0, ..., MaxLoad.
func Counts(loads []int32) []int {
	c := make([]int, MaxLoad(loads)+1)
	for _, x := range loads {
		c[x]++
	}
	return c
}

// AtLeast returns nu with nu[i] the number of bins with load at least i, for i = 0, ..., MaxLoad.
func AtLeast(loads []int32) []int {
	c := Counts(loads)
	nu := make([]int, len(c))
	s := 0
	for i := len(c) - 1; i >= 0; i-- {
		s += c[i]
		nu[i] = s
	}
	return nu
}

// Betas returns the layers of the proof of thm:bins-two-choices for n balls in n bins: b[0] = beta_6 = n/(2e) and
// b[k] = beta_{6+k} = e beta_{5+k}^2/n, while the layer stays at least 1e-9.
func Betas(n float64) []float64 {
	b := []float64{n / (2 * math.E)}
	for b[len(b)-1] > 1e-9 {
		x := b[len(b)-1]
		b = append(b, math.E*x*x/n)
	}
	return b
}

// IStar returns the first i >= 6 with n p_i < 2 ln n, where p_i = (beta_i/n)^2.
func IStar(n float64) int {
	for k, x := range Betas(n) {
		if x*x/n < 2*math.Log(n) {
			return 6 + k
		}
	}
	return -1
}

// MedianFail returns P(Bin(2k + 1, 1/4) >= k + 1), the largest probability that the median of 2k + 1 copies is
// bad when each copy is bad with probability at most 1/4.
func MedianFail(k int) *big.Rat {
	return UpperTails(BinomPMF(2*k+1, big.NewRat(1, 4)))[k+1]
}

// PoissonPMF returns e^(-lambda) lambda^k/k!.
func PoissonPMF(lambda float64, k int) float64 {
	lg, _ := math.Lgamma(float64(k + 1))
	return math.Exp(-lambda + float64(k)*math.Log(lambda) - lg)
}

// PoissonCDF returns P(Poisson(lambda) <= k).
func PoissonCDF(lambda float64, k int) float64 {
	s := 0.0
	for j := 0; j <= k; j++ {
		s += PoissonPMF(lambda, j)
	}
	return s
}

// LowerK returns k = ceil(ln n/ln ln n), whether k! <= n/(2e ln n) (the inequality of exr:bins-lower-constants),
// and whether k! <= n/(e ln 2n) (the condition eq:bins-lower-condition in the proof of cor:bins-max-load-lower).
func LowerK(n float64) (k int, a, b bool) {
	k = int(math.Ceil(math.Log(n) / math.Log(math.Log(n))))
	lg, _ := math.Lgamma(float64(k + 1))
	a = lg <= math.Log(n)-math.Log(2*math.E*math.Log(n))
	b = lg <= math.Log(n)-math.Log(math.E*math.Log(2*n))
	return k, a, b
}

// Rho returns n/(e ln 2n), the right side of eq:bins-lower-condition.
func Rho(n float64) float64 {
	return n / (math.E * math.Log(2*n))
}

// EmptyMean returns n(1 - 1/n)^m, the mean number of empty bins after m balls.
func EmptyMean(n, m int) float64 {
	return float64(n) * math.Pow(1-1/float64(n), float64(m))
}

// Empty returns the number of empty bins.
func Empty(loads []int32) int {
	z := 0
	for _, x := range loads {
		if x == 0 {
			z++
		}
	}
	return z
}
