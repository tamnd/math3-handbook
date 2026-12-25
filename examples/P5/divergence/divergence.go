// Package divergence computes the examples of P5 Chapter 2 on relative
// entropy, mutual information and data processing.
//
// It has the divergence of two laws, the mutual information of a table, the
// information that a function of independent fair bits keeps after noise, the
// least error of a test between two coins as an exact sum of binomial terms,
// and the law of largest entropy for one given mean.
//
// All logarithms have the base 2, so all results are in bits.
package divergence

import (
	"math"
	"math/big"
	"math/bits"
)

// D returns the divergence of the law p from the law q, which have the same
// length. It is +Inf if q is 0 at a place where p is positive.
func D(p, q []float64) float64 {
	s := 0.0
	for i, a := range p {
		if a == 0 {
			continue
		}
		if q[i] == 0 {
			return math.Inf(1)
		}
		s += a * math.Log2(a/q[i])
	}
	return s
}

// Coins returns the divergence of a coin with the chance a from a coin with
// the chance b.
func Coins(a, b float64) float64 {
	return D([]float64{a, 1 - a}, []float64{b, 1 - b})
}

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
func H2(a float64) float64 { return Entropy([]float64{a, 1 - a}) }

// Star returns the chance that exactly one of two independent events with the
// chances a and b occurs.
func Star(a, b float64) float64 { return a*(1-b) + b*(1-a) }

// Marginals returns the laws of the row and of the column of the joint law t.
func Marginals(t [][]float64) (row, col []float64) {
	row = make([]float64, len(t))
	col = make([]float64, len(t[0]))
	for x, r := range t {
		for y, v := range r {
			row[x] += v
			col[y] += v
		}
	}
	return row, col
}

// Information returns the mutual information of the row and the column of the
// joint law t.
func Information(t [][]float64) float64 {
	row, col := Marginals(t)
	var p, q []float64
	for x, r := range t {
		for y, v := range r {
			p = append(p, v)
			q = append(q, row[x]*col[y])
		}
	}
	return D(p, q)
}

// FunctionInformation returns I(f(X); Y) for n fair bits X with n at most 5,
// where Y is X after noise that flips each bit with the chance p. Bit x of
// the number f is the value of the function at the word x.
func FunctionInformation(n int, f uint64, p float64) float64 {
	size := 1 << n
	w := make([]float64, n+1)
	for d := range w {
		w[d] = math.Pow(p, float64(d)) * math.Pow(1-p, float64(n-d))
	}
	left := 0.0
	for y := range size {
		a := 0.0
		for x := range size {
			if f>>x&1 == 1 {
				a += w[bits.OnesCount(uint(x^y))]
			}
		}
		left += H2(min(a, 1))
	}
	return H2(float64(bits.OnesCount64(f))/float64(size)) - left/float64(size)
}

// All returns the information of all functions of n fair bits, with n at most
// 4. The place f of the result belongs to the function with the number f.
func All(n int, p float64) []float64 {
	res := make([]float64, 1<<(1<<n))
	for f := range res {
		res[f] = FunctionInformation(n, uint64(f), p)
	}
	return res
}

// LeastError returns the least probability under n tosses of a coin with the
// chance num/den > 1/2, over all sets of words whose probability under n
// tosses of a fair coin is at least 1 - eps. The result is an exact fraction.
//
// All words have the same probability under the fair coin. So the best set
// takes the words with the fewest heads, until it is large enough.
func LeastError(n int, num, den int64, eps *big.Rat) *big.Rat {
	need := new(big.Rat).Sub(big.NewRat(1, 1), eps)
	need.Mul(need, new(big.Rat).SetInt(new(big.Int).Lsh(big.NewInt(1), uint(n))))
	left, rem := new(big.Int).QuoRem(need.Num(), need.Denom(), new(big.Int))
	if rem.Sign() > 0 {
		left.Add(left, big.NewInt(1))
	}
	sum := new(big.Int)
	for k := 0; left.Sign() > 0; k++ {
		c := new(big.Int).Binomial(int64(n), int64(k))
		if c.Cmp(left) > 0 {
			c.Set(left)
		}
		left.Sub(left, c)
		c.Mul(c, new(big.Int).Exp(big.NewInt(num), big.NewInt(int64(k)), nil))
		c.Mul(c, new(big.Int).Exp(big.NewInt(den-num), big.NewInt(int64(n-k)), nil))
		sum.Add(sum, c)
	}
	return new(big.Rat).SetFrac(sum, new(big.Int).Exp(big.NewInt(den), big.NewInt(int64(n)), nil))
}

// Log2 returns the logarithm of a positive fraction, which may be too small
// for a float64.
func Log2(r *big.Rat) float64 {
	return log2Int(r.Num()) - log2Int(r.Denom())
}

func log2Int(a *big.Int) float64 {
	m := new(big.Float)
	e := new(big.Float).SetInt(a).MantExp(m)
	f, _ := m.Float64()
	return math.Log2(f) + float64(e)
}

// SteinBounds returns the two bounds of Stein's lemma for the logarithm of
// one over the least error under q, for n samples and the error eps under p.
func SteinBounds(p, q []float64, n int, eps float64) (lower, upper float64) {
	d := D(p, q)
	v := 0.0
	for i, a := range p {
		if a > 0 {
			l := math.Log2(a/q[i]) - d
			v += a * l * l
		}
	}
	m := float64(n)
	lower = m*d - math.Sqrt(v*m/eps)
	upper = m*d + math.Sqrt(2*v*m/(1-eps)) + math.Log2(2/(1-eps))
	return lower, upper
}

// Variation returns the total variation between n tosses of two coins with
// the chances a and b.
func Variation(n int, a, b float64) float64 {
	s := 0.0
	l, _ := math.Lgamma(float64(n + 1))
	for k := range n + 1 {
		i, _ := math.Lgamma(float64(k + 1))
		j, _ := math.Lgamma(float64(n - k + 1))
		c := l - i - j
		x := float64(k)
		y := float64(n - k)
		s += math.Abs(math.Exp(c+x*math.Log(a)+y*math.Log(1-a)) - math.Exp(c+x*math.Log(b)+y*math.Log(1-b)))
	}
	return s / 2
}

// Tilted returns the law with the weights 2^(lambda f(x)) and its mean of f.
func Tilted(f []float64, lambda float64) (p []float64, mean float64) {
	p = make([]float64, len(f))
	top := math.Inf(-1)
	for _, v := range f {
		top = max(top, lambda*v)
	}
	z := 0.0
	for i, v := range f {
		p[i] = math.Exp2(lambda*v - top)
		z += p[i]
	}
	for i, v := range f {
		p[i] /= z
		mean += p[i] * v
	}
	return p, mean
}

// LargestEntropy returns the law of largest entropy on the places of f among
// the laws with the mean alpha of f, and its number lambda. The mean must lie
// strictly between the least and the largest value of f.
func LargestEntropy(f []float64, alpha float64) (p []float64, lambda float64) {
	lo, hi := -1.0, 1.0
	for _, m := Tilted(f, lo); m > alpha; _, m = Tilted(f, lo) {
		lo *= 2
	}
	for _, m := Tilted(f, hi); m < alpha; _, m = Tilted(f, hi) {
		hi *= 2
	}
	for range 100 {
		lambda = (lo + hi) / 2
		if _, m := Tilted(f, lambda); m < alpha {
			lo = lambda
		} else {
			hi = lambda
		}
	}
	p, _ = Tilted(f, lambda)
	return p, lambda
}
