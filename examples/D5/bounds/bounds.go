// Package bounds has the programs of D5, Chapter 4. It computes the classic
// bounds on the size of a code, builds codes greedily, and finds A_2(n, d) for
// small n with a clique search. A binary word of length n is a uint64, and a
// column over F_p is an integer whose base p digits are its entries.
package bounds

import (
	"math"
	"math/big"
	"math/bits"
	"sort"
)

// Volume returns V_q(n, r), the number of words of length n at distance at
// most r from a fixed word over an alphabet with q letters.
func Volume(q, n, r int) *big.Int {
	sum := new(big.Int)
	for i := 0; i <= r && i <= n; i++ {
		term := new(big.Int).Binomial(int64(n), int64(i))
		term.Mul(term, power(q-1, i))
		sum.Add(sum, term)
	}
	return sum
}

func power(q, n int) *big.Int {
	return new(big.Int).Exp(big.NewInt(int64(q)), big.NewInt(int64(n)), nil)
}

// Singleton returns q^(n-d+1), an upper bound for A_q(n, d).
func Singleton(q, n, d int) *big.Int { return power(q, n-d+1) }

// HammingBound returns the integer part of q^n / V_q(n, t) with
// t = (d-1)/2 rounded down, an upper bound for A_q(n, d).
func HammingBound(q, n, d int) *big.Int {
	return new(big.Int).Quo(power(q, n), Volume(q, n, (d-1)/2))
}

// Plotkin returns the integer part of d/(d - (1-1/q)n), an upper bound for
// A_q(n, d). It reports false when d <= (1-1/q)n, where the bound says nothing.
func Plotkin(q, n, d int) (int, bool) {
	den := q*d - (q-1)*n
	if den <= 0 {
		return 0, false
	}
	return q * d / den, true
}

// GilbertVarshamov returns q^n / V_q(n, d-1) rounded up, a lower bound for
// A_q(n, d).
func GilbertVarshamov(q, n, d int) *big.Int {
	quo, rem := new(big.Int).QuoRem(power(q, n), Volume(q, n, d-1), new(big.Int))
	if rem.Sign() > 0 {
		quo.Add(quo, big.NewInt(1))
	}
	return quo
}

// Lexicode goes through the binary words of length n in increasing order and
// keeps each word at distance at least d from all words kept before.
func Lexicode(n, d int) []uint64 {
	// region lexicode
	var code []uint64
	for x := uint64(0); x < 1<<n; x++ {
		keep := true
		for _, c := range code {
			if bits.OnesCount64(x^c) < d {
				keep = false
				break
			}
		}
		if keep {
			code = append(code, x)
		}
	}
	return code
	// endregion
}

// region varshamov

// Varshamov returns columns over F_p with r entries such that every d-1 of
// them are independent, for d >= 2. It takes the r unit vectors first. Then
// it adds the smallest column outside all spans of d-2 earlier columns, until
// there are n columns or none is left. Column h has the entries h mod p,
// h/p mod p, and so on.
func Varshamov(p, r, d, n int) []int {
	size := 1
	for i := 0; i < r; i++ {
		size *= p
	}
	// need[x] is the least number of chosen columns that combine to x.
	need := make([]int, size)
	for x := range need {
		need[x] = d - 1 // this many or more
	}
	need[0] = 0
	var cols []int
	add := func(h int) {
		cols = append(cols, h)
		old := append([]int(nil), need...)
		for x := range old {
			y := x
			for a := 1; a < p; a++ {
				y = addColumns(p, y, h)
				need[y] = min(need[y], old[x]+1)
			}
		}
	}
	for h := 1; h < size && len(cols) < n; h *= p {
		add(h)
	}
	for h := 1; h < size && len(cols) < n; h++ {
		if need[h] > d-2 {
			add(h)
		}
	}
	return cols
}

// endregion

// addColumns adds two columns digit by digit modulo p.
func addColumns(p, x, y int) int {
	sum, place := 0, 1
	for x > 0 || y > 0 {
		sum += (x%p + y%p) % p * place
		x, y, place = x/p, y/p, place*p
	}
	return sum
}

// MinDistance returns the least distance of two words of the list.
func MinDistance(code []uint64) int {
	best := 65
	for i, x := range code {
		for _, y := range code[:i] {
			best = min(best, bits.OnesCount64(x^y))
		}
	}
	return best
}

// Entropy returns the q-ary entropy function h_q(x) for 0 <= x <= 1.
func Entropy(q int, x float64) float64 {
	sum := x * math.Log(float64(q-1))
	if x > 0 {
		sum -= x * math.Log(x)
	}
	if x < 1 {
		sum -= (1 - x) * math.Log(1-x)
	}
	return sum / math.Log(float64(q))
}

// Curves holds the limits of the bounds at one relative distance.
type Curves struct {
	GV                                 float64 // lower bound
	Singleton, Hamming, Plotkin, Elias float64 // upper bounds
	MRRW                               float64 // upper bound, only for q = 2
}

// CurvesAt returns the curves for 0 < delta < 1 - 1/q.
func CurvesAt(q int, delta float64) Curves {
	// region curves
	theta := 1 - 1/float64(q)
	c := Curves{
		GV:        1 - Entropy(q, delta),
		Singleton: 1 - delta,
		Hamming:   1 - Entropy(q, delta/2),
		Plotkin:   1 - delta/theta,
		Elias:     1 - Entropy(q, theta-math.Sqrt(theta*(theta-delta))),
		MRRW:      math.NaN(),
	}
	if q == 2 {
		c.MRRW = Entropy(2, 0.5-math.Sqrt(delta*(1-delta)))
	}
	return c
	// endregion
}

// LargestCode returns a largest set of binary words of length n with all
// distances at least d, for n <= 9. We may shift a code, so it contains 0. The
// other words form a clique in the graph that joins two words at distance at
// least d. The search colours the candidates greedily: a clique has at most
// one word of each colour.
func LargestCode(n, d int) []uint64 {
	var words []uint64
	for x := uint64(1); x < 1<<n; x++ {
		if bits.OnesCount64(x) >= d {
			words = append(words, x)
		}
	}
	best := []uint64{0}
	var grow func(chosen, cand []uint64)
	grow = func(chosen, cand []uint64) {
		if len(chosen) > len(best) {
			best = append([]uint64(nil), chosen...)
		}
		// Each class has words that are pairwise at distance less than d.
		var classes [][]uint64
	next:
		for _, x := range cand {
			for i, class := range classes {
				ok := true
				for _, y := range class {
					if bits.OnesCount64(x^y) >= d {
						ok = false
						break
					}
				}
				if ok {
					classes[i] = append(class, x)
					continue next
				}
			}
			classes = append(classes, []uint64{x})
		}
		sort.SliceStable(classes, func(i, j int) bool { return len(classes[i]) > len(classes[j]) })
		var rest [][]uint64
		for i := len(classes) - 1; i >= 0; i-- {
			class := classes[i]
			for len(class) > 0 {
				if len(chosen)+i+1 <= len(best) {
					return
				}
				x := class[len(class)-1]
				class = class[:len(class)-1]
				rest = append(classes[:i:i], class)
				var next []uint64
				for _, c := range rest {
					for _, y := range c {
						if bits.OnesCount64(x^y) >= d {
							next = append(next, y)
						}
					}
				}
				grow(append(chosen[:len(chosen):len(chosen)], x), next)
			}
		}
	}
	grow([]uint64{0}, words)
	return best
}
