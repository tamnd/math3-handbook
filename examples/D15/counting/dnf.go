package counting

import (
	"math"
	"math/rand/v2"
	"sort"
)

// Clause is a conjunction of literals. Pos and Neg are the masks of the
// variables that appear plain and negated; they must not meet.
type Clause struct {
	Pos, Neg uint64
}

// Sat reports whether the assignment a, a mask of the true variables,
// satisfies the clause.
func (c Clause) Sat(a uint64) bool { return a&c.Pos == c.Pos && a&c.Neg == 0 }

// Width returns the number of literals of the clause.
func (c Clause) Width() int { return popcount(c.Pos) + popcount(c.Neg) }

func popcount(x uint64) int {
	n := 0
	for ; x != 0; x &= x - 1 {
		n++
	}
	return n
}

// DNF is a formula in disjunctive normal form over the variables 0, ..., N-1.
type DNF struct {
	N       int
	Clauses []Clause
}

// Count returns the number of satisfying assignments, by trying all 2^N of
// them.
func (f DNF) Count() int64 {
	var n int64
	for a := uint64(0); a < 1<<uint(f.N); a++ {
		for _, c := range f.Clauses {
			if c.Sat(a) {
				n++
				break
			}
		}
	}
	return n
}

// Sizes returns |S_j| = 2^(N - width) for each clause, and their sum.
func (f DNF) Sizes() ([]int64, int64) {
	var s []int64
	var t int64
	for _, c := range f.Clauses {
		x := int64(1) << uint(f.N-c.Width())
		s = append(s, x)
		t += x
	}
	return s, t
}

// klSampler draws the pairs (j, a) of the estimator of Karp and Luby.
type klSampler struct {
	f   DNF
	cum []int64
	tot int64
}

func newKL(f DNF) *klSampler {
	s, t := f.Sizes()
	k := &klSampler{f: f, tot: t}
	var acc int64
	for _, x := range s {
		acc += x
		k.cum = append(k.cum, acc)
	}
	return k
}

// region kl-trial
// trial draws a clause j with the chance |S_j|/sum, a uniform assignment a in
// S_j, and reports whether j is the first clause that a satisfies.
func (k *klSampler) trial(rng *rand.Rand) bool {
	u := rng.Int64N(k.tot)
	j := sort.Search(len(k.cum), func(i int) bool { return k.cum[i] > u })
	c := k.f.Clauses[j]
	free := (uint64(1)<<uint(k.f.N) - 1) &^ (c.Pos | c.Neg)
	a := c.Pos | (rng.Uint64() & free)
	for i := 0; i < j; i++ {
		if k.f.Clauses[i].Sat(a) {
			return false
		}
	}
	return true
}

// endregion

// KarpLuby returns the estimate sum * (hits/n) from n trials.
func KarpLuby(f DNF, n int, rng *rand.Rand) float64 {
	k := newKL(f)
	hit := 0
	for i := 0; i < n; i++ {
		if k.trial(rng) {
			hit++
		}
	}
	return float64(k.tot) * float64(hit) / float64(n)
}

// KLTrials returns the numbers N = ceil(4m/eps^2) of trials in one run and
// 2k+1, the least odd number that is at least 8 ln(1/delta), of runs for the
// median.
func KLTrials(m int, eps, delta float64) (int, int) {
	n := int(math.Ceil(4 * float64(m) / (eps * eps)))
	r := int(math.Ceil(8 * math.Log(1/delta)))
	if r%2 == 0 {
		r++
	}
	return n, r
}

// KarpLubyMedian returns the median of 2k+1 runs of KarpLuby with N trials
// each, as in thm:cntg-karp-luby.
func KarpLubyMedian(f DNF, eps, delta float64, rng *rand.Rand) float64 {
	n, r := KLTrials(len(f.Clauses), eps, delta)
	z := make([]float64, r)
	for i := range z {
		z[i] = KarpLuby(f, n, rng)
	}
	sort.Float64s(z)
	return z[r/2]
}

// RandomDNF returns a formula with n variables and m clauses, each with 1 to
// w literals on distinct variables.
func RandomDNF(n, m, w int, rng *rand.Rand) DNF {
	f := DNF{N: n}
	for j := 0; j < m; j++ {
		var c Clause
		k := 1 + rng.IntN(w)
		for _, v := range rng.Perm(n)[:k] {
			if rng.IntN(2) == 0 {
				c.Pos |= 1 << uint(v)
			} else {
				c.Neg |= 1 << uint(v)
			}
		}
		f.Clauses = append(f.Clauses, c)
	}
	return f
}
