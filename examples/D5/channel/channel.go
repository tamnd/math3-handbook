// Package channel holds the programs of D5 Coding Theory, Chapter 1 (Codes, distance and the noisy channel): the
// Hamming distance and weight, the size of a Hamming ball with big integers, nearest codeword decoding by search,
// the binary symmetric and erasure channels with a fixed seed, a search for the largest binary code with a given
// minimum distance, and the failure probabilities of the repetition and Hamming codes.
//
// A word of length n over an alphabet of q symbols is a slice of n ints in {0, ..., q-1}. The text prints the parts
// of these files between a line "// region <name>" and the next line "// endregion".
package channel

import (
	"math"
	"math/big"
	"math/bits"
	"math/rand/v2"
)

// Erased marks a symbol that the binary erasure channel has erased.
const Erased = -1

// NewRand returns the generator of the book: PCG with the seed (seed, 0).
func NewRand(seed uint64) *rand.Rand {
	return rand.New(rand.NewPCG(seed, 0))
}

// Dist returns the Hamming distance of x and y: the number of places where they differ. The words must have the
// same length.
func Dist(x, y []int) int {
	d := 0
	for i := range x {
		if x[i] != y[i] {
			d++
		}
	}
	return d
}

// Weight returns the Hamming weight of x: the number of places where it is not 0.
func Weight(x []int) int {
	w := 0
	for _, v := range x {
		if v != 0 {
			w++
		}
	}
	return w
}

// MinDistance returns the least distance between two different codewords, by checking all pairs. It returns 0 for
// a code with fewer than two words; two equal entries of the list count as distance 0.
func MinDistance(code [][]int) int {
	if len(code) < 2 {
		return 0
	}
	d := math.MaxInt
	for i := range code {
		for j := i + 1; j < len(code); j++ {
			d = min(d, Dist(code[i], code[j]))
		}
	}
	return d
}

// BallVolume returns V_q(n, r), the number of words of length n over q symbols at distance at most r from a fixed
// word, as an exact integer. A negative r gives 0, and r > n counts as n.
func BallVolume(q, n, r int) *big.Int {
	// region ball
	v := new(big.Int)
	term := big.NewInt(1) // C(n, i) (q-1)^i, starting at i = 0
	for i := 0; i <= min(r, n); i++ {
		v.Add(v, term)
		// C(n, i+1) (q-1)^(i+1) = C(n, i) (q-1)^i (n-i)(q-1)/(i+1), and the division is exact
		term.Mul(term, big.NewInt(int64((n-i)*(q-1))))
		term.Quo(term, big.NewInt(int64(i+1)))
	}
	return v
	// endregion
}

// Nearest returns the index of a codeword nearest to y, the least such index, and whether it is the only one.
// The code must not be empty.
func Nearest(code [][]int, y []int) (best int, unique bool) {
	// region nearest
	bestDist := math.MaxInt
	for i, c := range code {
		d := Dist(c, y)
		if d < bestDist {
			best, bestDist, unique = i, d, true
		} else if d == bestDist {
			unique = false
		}
	}
	return best, unique
	// endregion
}

// NearestErasures decodes a word y with erasures (entries Erased): it returns the index of a codeword nearest to y
// on the places that are not erased, the least such index, and whether it is the only one.
func NearestErasures(code [][]int, y []int) (best int, unique bool) {
	bestDist := math.MaxInt
	for i, c := range code {
		d := 0
		for k := range y {
			if y[k] != Erased && y[k] != c[k] {
				d++
			}
		}
		if d < bestDist {
			best, bestDist, unique = i, d, true
		} else if d == bestDist {
			unique = false
		}
	}
	return best, unique
}

// BSC sends the binary word x through the binary symmetric channel with crossover probability p: each bit is
// flipped with probability p, independently. It draws one number from rng for each bit, in order.
func BSC(x []int, p float64, rng *rand.Rand) []int {
	// region bsc
	y := make([]int, len(x))
	for i, b := range x {
		y[i] = b
		if rng.Float64() < p {
			y[i] = 1 - b
		}
	}
	return y
	// endregion
}

// BEC sends the binary word x through the binary erasure channel with erasure probability p: each bit is replaced
// by Erased with probability p, independently. It draws one number from rng for each bit, in order.
func BEC(x []int, p float64, rng *rand.Rand) []int {
	y := make([]int, len(x))
	for i, b := range x {
		y[i] = b
		if rng.Float64() < p {
			y[i] = Erased
		}
	}
	return y
}

// Repetition returns the binary repetition code of length n: the all-zero and the all-one word.
func Repetition(n int) [][]int {
	zero, one := make([]int, n), make([]int, n)
	for i := range one {
		one[i] = 1
	}
	return [][]int{zero, one}
}

// HammingEncode returns the codeword of the [7,4] Hamming code of A1, Section 4.7, for the data bits d: the data
// sit at the places 3, 5, 6 and 7 (indices 2, 4, 5, 6), and the check bits at the places 1, 2 and 4.
func HammingEncode(d [4]int) []int {
	w := make([]int, 7)
	w[2], w[4], w[5], w[6] = d[0], d[1], d[2], d[3]
	w[0] = (w[2] + w[4] + w[6]) % 2
	w[1] = (w[2] + w[5] + w[6]) % 2
	w[3] = (w[4] + w[5] + w[6]) % 2
	return w
}

// HammingData returns the data bits of a codeword of HammingEncode.
func HammingData(w []int) [4]int {
	return [4]int{w[2], w[4], w[5], w[6]}
}

// Hamming74 returns the 16 codewords of the [7,4] Hamming code, in the order of the data words 0000, 0001, ...,
// 1111 read as numbers with d[0] the highest bit.
func Hamming74() [][]int {
	code := make([][]int, 16)
	for m := range 16 {
		code[m] = HammingEncode([4]int{m >> 3 & 1, m >> 2 & 1, m >> 1 & 1, m & 1})
	}
	return code
}

// WeightDistribution returns A_0, ..., A_n: A_i is the number of codewords of weight i.
func WeightDistribution(code [][]int, n int) []int {
	a := make([]int, n+1)
	for _, c := range code {
		a[Weight(c)]++
	}
	return a
}

// MaxCode returns a largest binary code of length n (1 <= n <= 20) with minimum distance at least d >= 1, as a list
// of words, each word a number whose bit i is place i+1. It searches all codes that contain the zero word, which
// loses nothing: adding a fixed word to every codeword keeps all distances. The search adds words in increasing
// order and stops a branch when the words left cannot beat the best code found.
func MaxCode(n, d int) []uint32 {
	var words []uint32
	for w := uint32(1); w < 1<<n; w++ {
		if bits.OnesCount32(w) >= d {
			words = append(words, w)
		}
	}
	best := []uint32{0}
	cur := []uint32{0}
	var grow func(cand []uint32)
	grow = func(cand []uint32) {
		if len(cur) > len(best) {
			best = append([]uint32(nil), cur...)
		}
		for i, w := range cand {
			if len(cur)+len(cand)-i <= len(best) {
				return
			}
			var next []uint32
			for _, u := range cand[i+1:] {
				if bits.OnesCount32(u^w) >= d {
					next = append(next, u)
				}
			}
			cur = append(cur, w)
			grow(next)
			cur = cur[:len(cur)-1]
		}
	}
	grow(words)
	return best
}

// Entropy returns h_q(x) = x log_q(q-1) - x log_q x - (1-x) log_q(1-x) for 0 <= x <= 1, with 0 log 0 = 0. For q = 2
// it is the binary entropy function h(x).
func Entropy(q int, x float64) float64 {
	lq := math.Log(float64(q))
	v := x * math.Log(float64(q-1)) / lq
	if x > 0 {
		v -= x * math.Log(x) / lq
	}
	if x < 1 {
		v -= (1 - x) * math.Log(1-x) / lq
	}
	return v
}

// binomialTail returns the probability of at least k successes in n independent trials of probability p.
func binomialTail(n, k int, p float64) float64 {
	s := 0.0
	for i := max(k, 0); i <= n; i++ {
		s += float64(new(big.Int).Binomial(int64(n), int64(i)).Int64()) * math.Pow(p, float64(i)) *
			math.Pow(1-p, float64(n-i))
	}
	return s
}

// FailRepetition returns the probability that nearest codeword decoding of the binary repetition code of odd length
// n gives the wrong bit on the binary symmetric channel with crossover probability p: more than n/2 bits flip.
func FailRepetition(n int, p float64) float64 {
	return binomialTail(n, (n+1)/2, p)
}

// FailHamming returns the probability that nearest codeword decoding of the binary Hamming code of length
// n = 2^r - 1 fails on the binary symmetric channel with crossover probability p: two or more bits flip.
func FailHamming(r int, p float64) float64 {
	n := float64(int(1)<<r - 1)
	return 1 - math.Pow(1-p, n) - n*p*math.Pow(1-p, n-1)
}

// Scheme is a way to send 4 data bits: through the repetition code of length 3, one block per bit, or through the
// [7,4] Hamming code.
type Scheme int

const (
	Repeat3 Scheme = iota
	Hamming
)

// Simulate sends `words` random data words of 4 bits through the binary symmetric channel with crossover
// probability p, with the scheme s and the generator NewRand(seed), decodes each received word by nearest codeword
// decoding, and returns the number of data words that come out wrong. For each data word it draws the 4 data bits
// first, then the noise of the channel, bit after bit.
func Simulate(s Scheme, words int, p float64, seed uint64) int {
	rng := NewRand(seed)
	rep, ham := Repetition(3), Hamming74()
	fails := 0
	for range words {
		var d [4]int
		for k := range d {
			d[k] = rng.IntN(2)
		}
		var got [4]int
		switch s {
		case Repeat3:
			for k := range d {
				i, _ := Nearest(rep, BSC(rep[d[k]], p, rng))
				got[k] = i
			}
		case Hamming:
			i, _ := Nearest(ham, BSC(HammingEncode(d), p, rng))
			got = HammingData(ham[i])
		}
		if got != d {
			fails++
		}
	}
	return fails
}

// FailWord returns the probability that a data word of 4 bits comes out wrong with the scheme s on the binary
// symmetric channel with crossover probability p.
func FailWord(s Scheme, p float64) float64 {
	if s == Repeat3 {
		return 1 - math.Pow(1-FailRepetition(3, p), 4)
	}
	return FailHamming(3, p)
}
