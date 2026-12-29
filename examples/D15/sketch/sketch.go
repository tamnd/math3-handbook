// Package sketch has the programs of D15 Chapter 6. It computes the moments of the stream of Section 6.1, the
// sign families over the fields with 2^u elements of Section 6.3, the Count-Min sketch and Count Sketch of
// Section 6.4, the summary of Misra and Gries of Section 6.5, the estimate of distinct items from the k smallest
// hash values of Section 6.6, and the exact laws of the Morris counter of Section 6.7.
package sketch

import (
	"math"
	"math/big"
	"math/rand/v2"
	"sort"
)

// Opening is the stream of Section 6.1, with the letters a, ..., e for the items 1, ..., 5.
const Opening = "abacadbaeabcadabacae"

// Items returns the stream of a string of letters as items 1, 2, ... (a = 1).
func Items(s string) []int {
	out := make([]int, len(s))
	for j, c := range s {
		out[j] = int(c-'a') + 1
	}
	return out
}

// Freq returns the frequency vector f[1..n] of a stream of items in {1, ..., n}; f[0] is unused.
func Freq(stream []int, n int) []int64 {
	f := make([]int64, n+1)
	for _, x := range stream {
		f[x]++
	}
	return f
}

// Moment returns F_k = sum of f_i^k for k >= 1, and the number of nonzero f_i for k = 0, exactly.
func Moment(f []int64, k int) *big.Int {
	s := new(big.Int)
	for _, v := range f {
		if v == 0 {
			continue
		}
		if k == 0 {
			s.Add(s, big.NewInt(1))
			continue
		}
		s.Add(s, new(big.Int).Exp(big.NewInt(v), big.NewInt(int64(k)), nil))
	}
	return s
}

// MaxFreq returns F_infinity, the largest frequency.
func MaxFreq(f []int64) int64 {
	m := int64(0)
	for _, v := range f {
		m = max(m, v)
	}
	return m
}

// Field is the field with 2^W elements: bit strings of length W, added by exclusive or, and multiplied as
// polynomials over the field with two elements modulo the irreducible polynomial Mod of degree W.
type Field struct {
	W   uint
	Mod uint64 // includes the bit x^W
}

// Mul returns a b in the field, by shifts and additions.
func (F Field) Mul(a, b uint64) uint64 {
	r := uint64(0)
	for b != 0 {
		if b&1 == 1 {
			r ^= a
		}
		b >>= 1
		a <<= 1
		if a>>F.W&1 == 1 {
			a ^= F.Mod
		}
	}
	return r
}

// XPow2 returns x^(2^j) in the field, by squaring j times. For a prime W, the polynomial Mod is irreducible
// exactly when x^(2^W) = x and Mod has no root in the field with two elements (the test of Rabin).
func (F Field) XPow2(j uint) uint64 {
	a := uint64(2)
	for range j {
		a = F.Mul(a, a)
	}
	return a
}

// GF8 is the field with 8 elements modulo x^3 + x + 1, and GF16 the field with 2^16 elements modulo
// x^16 + x^12 + x^3 + x + 1. GF31 is the field with 2^31 elements modulo x^31 + x^3 + 1.
var (
	GF8  = Field{3, 0b1011}
	GF16 = Field{16, 1<<16 | 1<<12 | 1<<3 | 1<<1 | 1}
	GF31 = Field{31, 1<<31 | 1<<3 | 1}
)

// Eval returns c[0] + c[1] x + ... + c[len(c)-1] x^(len(c)-1) in the field, by the rule of Horner.
func (F Field) Eval(c []uint64, x uint64) uint64 {
	v := uint64(0)
	for i := len(c) - 1; i >= 0; i-- {
		v = F.Mul(v, x) ^ c[i]
	}
	return v
}

// Sign returns the sign (-1)^(lowest bit of h_w(x)) of the polynomial family, for the seed w with the coefficients c.
func (F Field) Sign(c []uint64, x uint64) int64 {
	if F.Eval(c, x)&1 == 1 {
		return -1
	}
	return 1
}

// region ams
// AMS returns Z = sum of s_i f_i for the signs s_i of the seed c, with the item i at the field element i.
func AMS(F Field, c []uint64, f []int64) int64 {
	z := int64(0)
	for i := 1; i < len(f); i++ {
		z += F.Sign(c, uint64(i)) * f[i]
	}
	return z
}

// endregion ams

// AllSeeds calls fn for each of the q^4 seeds of the family of polynomials of degree less than 4.
func AllSeeds(F Field, fn func(c []uint64)) {
	q := uint64(1) << F.W
	c := make([]uint64, 4)
	for c[0] = 0; c[0] < q; c[0]++ {
		for c[1] = 0; c[1] < q; c[1]++ {
			for c[2] = 0; c[2] < q; c[2]++ {
				for c[3] = 0; c[3] < q; c[3]++ {
					fn(c)
				}
			}
		}
	}
}

// RandSeed returns a uniform seed of 4 field elements.
func RandSeed(F Field, r *rand.Rand) []uint64 {
	c := make([]uint64, 4)
	for j := range c {
		c[j] = r.Uint64() & (1<<F.W - 1)
	}
	return c
}

// Median returns the median of an odd number of values.
func Median(v []float64) float64 {
	w := append([]float64(nil), v...)
	sort.Float64s(w)
	return w[len(w)/2]
}

// AMSEstimate returns the median of g means of l values Z^2, each with its own random seed.
func AMSEstimate(F Field, f []int64, g, l int, r *rand.Rand) float64 {
	means := make([]float64, g)
	for j := range means {
		s := 0.0
		for range l {
			z := float64(AMS(F, RandSeed(F, r), f))
			s += z * z
		}
		means[j] = s / float64(l)
	}
	return Median(means)
}

// Universal is the function x -> ((a x + b) mod P) mod W with 1 <= a < P, of D12 Chapter 4.
type Universal struct{ A, B, P, W uint64 }

// At returns the cell of x.
func (h Universal) At(x uint64) uint64 { return (h.A*x + h.B) % h.P % h.W }

// RandUniversal draws a function of the family with the prime p and w cells.
func RandUniversal(p, w uint64, r *rand.Rand) Universal {
	return Universal{1 + r.Uint64N(p-1), r.Uint64N(p), p, w}
}

// region countmin
// CountMin is the table of the Count-Min sketch: one row of counters for each function.
type CountMin struct {
	H []Universal
	C [][]int64
}

// NewCountMin makes an empty table with the functions h.
func NewCountMin(h []Universal) *CountMin {
	cm := &CountMin{H: h, C: make([][]int64, len(h))}
	for r := range h {
		cm.C[r] = make([]int64, h[r].W)
	}
	return cm
}

// Add adds c copies of the item x.
func (cm *CountMin) Add(x uint64, c int64) {
	for r, h := range cm.H {
		cm.C[r][h.At(x)] += c
	}
}

// Estimate returns the least of the counters of x.
func (cm *CountMin) Estimate(x uint64) int64 {
	e := int64(math.MaxInt64)
	for r, h := range cm.H {
		e = min(e, cm.C[r][h.At(x)])
	}
	return e
}

// endregion countmin

// ParitySign returns (-1)^Y_S for the parity bit Y_S = <S, b> mod 2 of D4 Chapter 11, where S is the binary
// form of x >= 1 and b holds the random bits.
func ParitySign(x, b uint64) int64 {
	if bitsOnes(x&b)%2 == 1 {
		return -1
	}
	return 1
}

func bitsOnes(v uint64) int {
	n := 0
	for ; v != 0; v &= v - 1 {
		n++
	}
	return n
}

// CountSketch has one row for each pair of a cell function and a sign seed.
type CountSketch struct {
	H []Universal
	S []uint64
	C [][]int64
}

// NewCountSketch makes an empty Count Sketch.
func NewCountSketch(h []Universal, s []uint64) *CountSketch {
	cs := &CountSketch{H: h, S: s, C: make([][]int64, len(h))}
	for r := range h {
		cs.C[r] = make([]int64, h[r].W)
	}
	return cs
}

// Add adds c copies of x; c may be negative.
func (cs *CountSketch) Add(x uint64, c int64) {
	for r, h := range cs.H {
		cs.C[r][h.At(x)] += ParitySign(x, cs.S[r]) * c
	}
}

// Estimate returns the median over the rows of the signed counters of x.
func (cs *CountSketch) Estimate(x uint64) float64 {
	v := make([]float64, len(cs.H))
	for r, h := range cs.H {
		v[r] = float64(ParitySign(x, cs.S[r]) * cs.C[r][h.At(x)])
	}
	return Median(v)
}

// region misragries
// MisraGries runs the summary with k counters on the stream and returns the counters; an item without a
// counter has the estimate 0. It also returns the number of steps that lower all counters.
func MisraGries(stream []int, k int) (map[int]int64, int) {
	T := map[int]int64{}
	dec := 0
	for _, x := range stream {
		switch {
		case T[x] > 0:
			T[x]++
		case len(T) < k:
			T[x] = 1
		default:
			dec++
			for y := range T {
				T[y]--
				if T[y] == 0 {
					delete(T, y)
				}
			}
		}
	}
	return T, dec
}

// endregion misragries

// BoyerMoore is the majority vote: one candidate and one counter.
func BoyerMoore(stream []int) (cand int, count int64) {
	for _, x := range stream {
		switch {
		case count == 0:
			cand, count = x, 1
		case x == cand:
			count++
		default:
			count--
		}
	}
	return cand, count
}

// SplitMix returns a 64-bit hash of x with the key; it stands in for a fully random function.
func SplitMix(key, x uint64) uint64 {
	z := key ^ (x * 0x9e3779b97f4a7c15)
	z = (z ^ z>>30) * 0xbf58476d1ce4e5b9
	z = (z ^ z>>27) * 0x94d049bb133111eb
	return z ^ z>>31
}

// Unit maps a 64-bit hash to a number in (0, 1).
func Unit(h uint64) float64 { return (float64(h>>11) + 0.5) / (1 << 53) }

// region kmv
// KMV runs the sketch with k values on the stream. It keeps the k smallest distinct hash values seen so far, in
// increasing order, and at the end returns (k - 1)/V_(k), or the number of distinct values if there are fewer
// than k.
func KMV(items []int, k int, key uint64) float64 {
	v := make([]float64, 0, k+1)
	for _, x := range items {
		h := Unit(SplitMix(key, uint64(x)))
		if len(v) == k && h >= v[k-1] {
			continue
		}
		j := sort.SearchFloat64s(v, h)
		if j < len(v) && v[j] == h {
			continue // a repeated item
		}
		v = append(v, 0)
		copy(v[j+1:], v[j:])
		v[j] = h
		if len(v) > k {
			v = v[:k]
		}
	}
	if len(v) < k {
		return float64(len(v))
	}
	return float64(k-1) / v[k-1]
}

// endregion kmv

// region morris
// MorrisStep adds 1 to the counter x with probability 2^-x (for x < 63).
func MorrisStep(x int, r *rand.Rand) int {
	if x < 63 && r.Uint64N(uint64(1)<<x) == 0 {
		return x + 1
	}
	return x
}

// endregion morris

// MorrisLaw returns the exact law of X after n steps from X = 0, as rationals p[0..n].
func MorrisLaw(n int) []*big.Rat {
	p := make([]*big.Rat, n+1)
	for x := range p {
		p[x] = new(big.Rat)
	}
	p[0].SetInt64(1)
	for range n {
		q := make([]*big.Rat, n+1)
		for x := range q {
			q[x] = new(big.Rat)
		}
		for x := 0; x <= n; x++ {
			if p[x].Sign() == 0 {
				continue
			}
			up := new(big.Rat).SetFrac(big.NewInt(1), new(big.Int).Lsh(big.NewInt(1), uint(x)))
			stay := new(big.Rat).Sub(big.NewRat(1, 1), up)
			q[x].Add(q[x], new(big.Rat).Mul(p[x], stay))
			if x+1 <= n {
				q[x+1].Add(q[x+1], new(big.Rat).Mul(p[x], up))
			}
		}
		p = q
	}
	return p
}

// MorrisBaseLaw returns the exact law after n steps of the counter that adds 1 with probability (1 + a)^-x.
func MorrisBaseLaw(n int, a *big.Rat) []*big.Rat {
	b := new(big.Rat).Add(big.NewRat(1, 1), a)
	p := make([]*big.Rat, n+1)
	for x := range p {
		p[x] = new(big.Rat)
	}
	p[0].SetInt64(1)
	for range n {
		q := make([]*big.Rat, n+1)
		for x := range q {
			q[x] = new(big.Rat)
		}
		up := big.NewRat(1, 1)
		for x := 0; x <= n; x++ {
			if p[x].Sign() != 0 {
				stay := new(big.Rat).Sub(big.NewRat(1, 1), up)
				q[x].Add(q[x], new(big.Rat).Mul(p[x], stay))
				if x+1 <= n {
					q[x+1].Add(q[x+1], new(big.Rat).Mul(p[x], up))
				}
			}
			up = new(big.Rat).Quo(up, b)
		}
		p = q
	}
	return p
}

// MomentPow returns E[b^(j X)] for the law p.
func MomentPow(p []*big.Rat, b *big.Rat, j int) *big.Rat {
	s := new(big.Rat)
	t := big.NewRat(1, 1)
	bj := big.NewRat(1, 1)
	for range j {
		bj.Mul(bj, b)
	}
	for x := range p {
		s.Add(s, new(big.Rat).Mul(p[x], t))
		t = new(big.Rat).Mul(t, bj)
	}
	return s
}

// Zipf returns a stream of N items from the law P(i) proportional to 1/i on {1, ..., n}.
func Zipf(n, N int, r *rand.Rand) []int {
	cum := make([]float64, n+1)
	for i := 1; i <= n; i++ {
		cum[i] = cum[i-1] + 1/float64(i)
	}
	out := make([]int, N)
	for j := range out {
		u := r.Float64() * cum[n]
		out[j] = sort.SearchFloat64s(cum[1:], u) + 1
		if out[j] > n {
			out[j] = n
		}
	}
	return out
}

// Entropy returns the binary entropy H(a) = -a log2 a - (1 - a) log2(1 - a).
func Entropy(a float64) float64 {
	return -a*math.Log2(a) - (1-a)*math.Log2(1-a)
}

// Ball returns the number of words of length N within distance r of a fixed word.
func Ball(N, r int) *big.Int {
	s := new(big.Int)
	for j := 0; j <= r; j++ {
		s.Add(s, new(big.Int).Binomial(int64(N), int64(j)))
	}
	return s
}
