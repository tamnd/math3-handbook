// Package stochastic holds the models of Chapter 5 of C23: the standard stochastic epidemic, run
// from its definition and by Sellke's construction, the exact law of its final size, the
// extinction probability, the normal law of a large outbreak, and the SIR and SIS Markov chains.
package stochastic

import (
	"container/heap"
	"math"
	"math/big"
	"math/rand/v2"
	"sort"
)

// Law is the law of the infectious time I.
type Law struct {
	Mean, Var float64
	Laplace   func(theta float64) float64 // phi(theta) = E exp(-theta I)
	Draw      func(r *rand.Rand) float64
}

// Exponential is the exponential law with the given mean.
func Exponential(mean float64) Law {
	return Law{mean, mean * mean,
		func(theta float64) float64 { return 1 / (1 + theta*mean) },
		func(r *rand.Rand) float64 { return mean * r.ExpFloat64() }}
}

// Constant is the law of the constant time c.
func Constant(c float64) Law {
	return Law{c, 0,
		func(theta float64) float64 { return math.Exp(-theta * c) },
		func(r *rand.Rand) float64 { return c }}
}

// Gamma2 is the gamma law with shape 2 and the given mean.
func Gamma2(mean float64) Law {
	return Law{mean, mean * mean / 2,
		func(theta float64) float64 { return 1 / ((1 + theta*mean/2) * (1 + theta*mean/2)) },
		func(r *rand.Rand) float64 { return mean / 2 * (r.ExpFloat64() + r.ExpFloat64()) }}
}

// region sellke
// FinalSize runs Sellke's construction once. There are n susceptible and m infected persons
// at the start, and the rate per pair is lambda/n. It returns the number of the n susceptible
// persons who are infected in the end.
func FinalSize(n, m int, lambda float64, law Law, r *rand.Rand) int {
	q := make([]float64, n) // the thresholds, in increasing order
	for i := range q {
		q[i] = r.ExpFloat64()
	}
	sort.Float64s(q)
	sum := 0.0 // the sum of the infectious times of the first k+m infected persons
	for j := 0; j < m; j++ {
		sum += law.Draw(r)
	}
	k := 0
	for k < n && q[k] <= lambda/float64(n)*sum {
		sum += law.Draw(r)
		k++
	}
	return k
}

// endregion

// event is a contact at a time, from an infectious person to another person.
type event struct {
	t  float64
	to int
}

type events []event

func (e events) Len() int           { return len(e) }
func (e events) Less(i, j int) bool { return e[i].t < e[j].t }
func (e events) Swap(i, j int)      { e[i], e[j] = e[j], e[i] }
func (e *events) Push(x any)        { *e = append(*e, x.(event)) }
func (e *events) Pop() any {
	old := *e
	x := old[len(old)-1]
	*e = old[:len(old)-1]
	return x
}

// Direct runs the standard epidemic from its definition, in time. Persons 0, ..., m-1 are
// infected at the time 0. An infected person waits a latent time (0 if latent is nil) and is
// then infectious for a time with the law law. While it is infectious, it meets each other
// person at the points of a Poisson process of rate lambda/n. It returns the number of the n
// susceptible persons who are infected in the end.
func Direct(n, m int, lambda float64, law Law, latent *Law, r *rand.Rand) int {
	total := n + m
	infected := make([]bool, total)
	h := &events{}
	start := func(j int, t float64) {
		infected[j] = true
		if latent != nil {
			t += latent.Draw(r)
		}
		end := t + law.Draw(r)
		rate := lambda * float64(total-1) / float64(n)
		for s := t + r.ExpFloat64()/rate; s < end; s += r.ExpFloat64() / rate {
			to := r.IntN(total - 1)
			if to >= j {
				to++
			}
			heap.Push(h, event{s, to})
		}
	}
	for j := 0; j < m; j++ {
		start(j, 0)
	}
	count := 0
	for h.Len() > 0 {
		e := heap.Pop(h).(event)
		if !infected[e.to] {
			count++
			start(e.to, e.t)
		}
	}
	return count
}

// region exactlaw
// ExactLaw solves the triangular system of the exact law in rational arithmetic and returns
// P_0, ..., P_n. The function w must give w(l) = 1/phi(lambda (n-l)/n) as a rational number.
func ExactLaw(n, m int, w func(l int) *big.Rat) []*big.Rat {
	p := make([]*big.Rat, n+1)
	for l := 0; l <= n; l++ {
		wl := w(l)
		pw := new(big.Rat).SetInt64(1) // wl^(k+m), from k = 0
		for i := 0; i < m; i++ {
			pw.Mul(pw, wl)
		}
		s := new(big.Rat).SetInt(binom(n, l))
		for k := 0; k < l; k++ {
			t := new(big.Rat).SetInt(binom(n-k, l-k))
			s.Sub(s, t.Mul(t.Mul(t, p[k]), pw))
			pw.Mul(pw, wl)
		}
		p[l] = s.Quo(s, pw) // now pw = wl^(l+m)
	}
	return p
}

// endregion

// ExpW is w(l) of ExactLaw for an exponential infectious time with a rational mean.
func ExpW(n int, lambda, mean *big.Rat) func(l int) *big.Rat {
	return func(l int) *big.Rat {
		x := new(big.Rat).Mul(lambda, mean)
		x.Mul(x, big.NewRat(int64(n-l), int64(n)))
		return x.Add(x, big.NewRat(1, 1))
	}
}

func binom(n, k int) *big.Int { return new(big.Int).Binomial(int64(n), int64(k)) }

// ExactLawFloat solves the same system in floating point numbers.
func ExactLawFloat(n, m int, lambda float64, law Law) []float64 {
	p := make([]float64, n+1)
	for l := 0; l <= n; l++ {
		wl := 1 / law.Laplace(lambda*float64(n-l)/float64(n))
		s := fbinom(n, l)
		for k := 0; k < l; k++ {
			s -= fbinom(n-k, l-k) * p[k] * math.Pow(wl, float64(k+m))
		}
		p[l] = s / math.Pow(wl, float64(l+m))
	}
	return p
}

func fbinom(n, k int) float64 {
	f, _ := new(big.Float).SetInt(binom(n, k)).Float64()
	return f
}

// ReedFrost returns the law of the final size of the Reed-Frost chain binomial model: n
// susceptible and m infected persons, and the probability p that a given pair has no contact in
// one generation.
func ReedFrost(n, m int, p float64) []float64 {
	law := make([]float64, n+1)
	type state struct{ s, i int }
	now := map[state]float64{{n, m}: 1}
	for len(now) > 0 {
		next := map[state]float64{}
		for st, pr := range now {
			if st.i == 0 {
				law[n-st.s] += pr
				continue
			}
			a := 1 - math.Pow(p, float64(st.i)) // the probability that a susceptible is infected
			for x := 0; x <= st.s; x++ {
				b := fbinom(st.s, x) * math.Pow(a, float64(x)) * math.Pow(1-a, float64(st.s-x))
				next[state{st.s - x, x}] += pr * b
			}
		}
		now = next
	}
	return law
}

// region extinction
// Extinction returns the smallest root in [0, 1] of phi(lambda (1-s)) = s: the probability
// that the branching process with the offspring law Poisson(lambda I) dies out.
func Extinction(lambda float64, law Law) float64 {
	s := 0.0
	for range 10000000 {
		t := law.Laplace(lambda * (1 - s))
		if math.Abs(t-s) < 1e-15 {
			return t
		}
		s = t
	}
	return s
}

// endregion

// Fraction returns the root z in (0, 1) of 1 - z = exp(-r0 (z + mu)), for mu > 0, or for
// mu = 0 and r0 > 1.
func Fraction(r0, mu float64) float64 {
	f := func(z float64) float64 { return 1 - z - math.Exp(-r0*(z+mu)) }
	lo, hi := 1e-9, 1.0
	if mu > 0 {
		lo = 0
	}
	for range 200 {
		mid := (lo + hi) / 2
		if f(mid) > 0 {
			lo = mid
		} else {
			hi = mid
		}
	}
	return (lo + hi) / 2
}

// region clt
// Variance returns the variance of the normal limit of sqrt(n) (T/n - z), for the rate lambda,
// the law of I, and m/n -> mu.
func Variance(lambda float64, law Law, mu float64) float64 {
	r0 := lambda * law.Mean
	z := Fraction(r0, mu)
	rho := 1 - z
	num := rho*z + lambda*lambda*rho*rho*(z+mu)*law.Var
	return num / ((1 - r0*rho) * (1 - r0*rho))
}

// endregion
