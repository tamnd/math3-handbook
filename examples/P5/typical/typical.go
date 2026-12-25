// Package typical computes the examples of P5 Chapter 4 on typical words, the
// least set of words with a given probability, types and entropy rates.
//
// The sums over words of coins use exact whole numbers, so the numbers of
// words are exact up to the last logarithm.
//
// All logarithms have the base 2, so all results are in bits.
package typical

import (
	"math"
	"math/big"
)

// Entropy returns the entropy of the law p.
func Entropy(p []float64) float64 {
	s := 0.0
	for _, a := range p {
		if a > 0 {
			s -= a * math.Log2(a)
		}
	}
	return s
}

// H2 returns the entropy of a coin with the chance a.
func H2(a float64) float64 {
	return Entropy([]float64{a, 1 - a})
}

// Varentropy returns the variance of log 1/p(X) for a letter X with the law p.
func Varentropy(p []float64) float64 {
	h, s := Entropy(p), 0.0
	for _, a := range p {
		if a > 0 {
			d := -math.Log2(a) - h
			s += a * d * d
		}
	}
	return s
}

// Log2 returns the logarithm of the positive whole number m.
func Log2(m *big.Int) float64 {
	shift := max(m.BitLen()-64, 0)
	f, _ := new(big.Float).SetInt(new(big.Int).Rsh(m, uint(shift))).Float64()
	return math.Log2(f) + float64(shift)
}

// power returns b^n.
func power(b, n int64) *big.Int {
	return new(big.Int).Exp(big.NewInt(b), big.NewInt(n), nil)
}

// wordWeight returns b^n times the probability of one word of n bits with k
// ones, if a bit is 1 with the chance a/b.
func wordWeight(n, k, a, b int64) *big.Int {
	return new(big.Int).Mul(power(a, k), power(b-a, n-k))
}

// ceilDiv returns x/y for x >= 0 and y > 0, rounded up, as a new number.
func ceilDiv(x, y *big.Int) *big.Int {
	q, r := new(big.Int).QuoRem(x, y, new(big.Int))
	if r.Sign() > 0 {
		q.Add(q, big.NewInt(1))
	}
	return q
}

// region band
// Band returns the logarithm of the number of words of n bits with lo to hi
// ones, and their probability if a bit is 1 with the chance a/b.
func Band(n, lo, hi, a, b int64) (logSize, prob float64) {
	size, weight := new(big.Int), new(big.Int)
	for k := lo; k <= hi; k++ {
		c := new(big.Int).Binomial(n, k)
		size.Add(size, c)
		weight.Add(weight, c.Mul(c, wordWeight(n, k, a, b)))
	}
	prob, _ = new(big.Rat).SetFrac(weight, power(b, n)).Float64()
	return Log2(size), prob
}

// endregion

// region least
// LogLeast returns log N, where N is the least number of words of n bits that
// have the probability 1 - da/db together. A bit is 1 with the chance
// a/b < 1/2. It also returns the number of ones in the last words of the set.
func LogLeast(n, a, b, da, db int64) (float64, int64) {
	// The set needs the weight ceil((db - da) b^n / db) in units of 1/b^n.
	need := ceilDiv(new(big.Int).Mul(big.NewInt(db-da), power(b, n)), big.NewInt(db))
	size := new(big.Int)
	for k := int64(0); ; k++ {
		c := new(big.Int).Binomial(n, k)
		one := wordWeight(n, k, a, b)
		all := new(big.Int).Mul(c, one)
		if all.Cmp(need) >= 0 {
			return Log2(size.Add(size, ceilDiv(need, one))), k
		}
		need.Sub(need, all)
		size.Add(size, c)
	}
}

// endregion

// TypicalOnes returns the least and the largest number of ones in the words of
// the typical set with the distance eps, for the coin with the chance a.
func TypicalOnes(n int64, a, eps float64) (lo, hi int64) {
	lo, hi = -1, -1
	for k := range n + 1 {
		f := float64(k) / float64(n)
		if e := -f*math.Log2(a) - (1-f)*math.Log2(1-a); math.Abs(e-H2(a)) <= eps {
			if lo < 0 {
				lo = k
			}
			hi = k
		}
	}
	return lo, hi
}

// SourceCodingBounds returns the two bounds of the source coding theorem for
// the logarithm of the least number of words with the probability 1 - delta.
func SourceCodingBounds(n int64, p []float64, delta float64) (lo, hi float64) {
	nh, nv := float64(n)*Entropy(p), float64(n)*Varentropy(p)
	return nh - math.Sqrt(2*nv/(1-delta)) - math.Log2(2/(1-delta)), nh + math.Sqrt(nv/delta)
}

// Tail returns the number that a standard normal variable exceeds with the
// probability delta.
func Tail(delta float64) float64 {
	return math.Sqrt2 * math.Erfinv(1-2*delta)
}

// SecondOrder returns the approximation nH + sqrt(nV) Tail(delta).
func SecondOrder(n int64, p []float64, delta float64) float64 {
	return float64(n)*Entropy(p) + math.Sqrt(float64(n)*Varentropy(p))*Tail(delta)
}

// LogBall returns the logarithm of the number of words of n bits with at most
// r ones.
func LogBall(n, r int64) float64 {
	size := new(big.Int)
	for k := range r + 1 {
		size.Add(size, new(big.Int).Binomial(n, k))
	}
	return Log2(size)
}

// ClassSize returns the number of words in which letter i occurs k[i] times.
func ClassSize(k ...int64) *big.Int {
	n, size := int64(0), big.NewInt(1)
	for _, m := range k {
		n += m
		size.Mul(size, new(big.Int).Binomial(n, m))
	}
	return size
}

// TypeLaw returns the type with the numbers k.
func TypeLaw(k ...int64) []float64 {
	n := int64(0)
	for _, m := range k {
		n += m
	}
	p := make([]float64, len(k))
	for i, m := range k {
		p[i] = float64(m) / float64(n)
	}
	return p
}

// WordEntropies returns H(Y_n | Y^{n-1}) and H(Y_n | Y^{n-1}, X_1) for n from
// 1 to most. X is the chain with the start law mu and the matrix p, and the
// letter y comes from the state x with the chance see[x][y].
func WordEntropies(mu []float64, p, see [][]float64, most int) (upper, lower []float64) {
	var total func(alpha []float64, left int) float64
	// alpha[x] is the probability of the letters so far together with the
	// present state x. The result is the sum of -q log q over all words that
	// have left more letters.
	total = func(alpha []float64, left int) float64 {
		if left == 0 {
			q := 0.0
			for _, a := range alpha {
				q += a
			}
			if q <= 0 {
				return 0
			}
			return -q * math.Log2(q)
		}
		s := 0.0
		for y := range see[0] {
			next := make([]float64, len(alpha))
			for x, a := range alpha {
				for z := range next {
					next[z] += a * see[x][y] * p[x][z]
				}
			}
			s += total(next, left-1)
		}
		return s
	}
	before, beforeGiven := 0.0, 0.0
	for n := 1; n <= most; n++ {
		h, given := total(mu, n), 0.0
		for x, m := range mu {
			start := make([]float64, len(mu))
			start[x] = 1
			given += m * total(start, n)
		}
		upper = append(upper, h-before)
		lower = append(lower, given-beforeGiven)
		before, beforeGiven = h, given
	}
	return upper, lower
}
