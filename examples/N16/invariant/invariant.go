// Package invariant computes the examples of N16 Chapter 5: the frequencies
// of words in a substitution system (alg:uqe-word-frequencies), exact orbits
// of a skew product of the torus, the star discrepancy of polynomials modulo
// 1, and the leading digits of the powers b^(n^2).
package invariant

import (
	"math/big"
	"math/bits"
	"slices"
	"strings"
)

// Substitution sends each letter to a word.
type Substitution map[byte]string

// ThueMorse and Fibonacci are the two examples of the chapter.
var (
	ThueMorse = Substitution{'0': "01", '1': "10"}
	Fibonacci = Substitution{'a': "ab", 'b': "a"}
)

// Apply returns the image of the word w.
func (z Substitution) Apply(w string) string {
	var b strings.Builder
	for i := range len(w) {
		b.WriteString(z[w[i]])
	}
	return b.String()
}

// Iterate returns the image of w after n steps.
func (z Substitution) Iterate(w string, n int) string {
	for range n {
		w = z.Apply(w)
	}
	return w
}

// Row returns the words of length len(w) that start in the image of w
// inside the image of its first letter.
func (z Substitution) Row(w string) []string {
	image := z.Apply(w)
	row := make([]string, len(z[w[0]]))
	for i := range row {
		row[i] = image[i : i+len(w)]
	}
	return row
}

// region frequencies

// WordCounts returns the number of places at which each word as long as w
// starts in the first block of the image of w after n steps.
func (z Substitution) WordCounts(w string, n int) map[string]int {
	count := map[string]int{w: 1}
	for range n {
		next := map[string]int{}
		for v, c := range count {
			for _, u := range z.Row(v) {
				next[u] += c
			}
		}
		count = next
	}
	return count
}

// endregion

// Squares returns the points n^2 a mod 1 for n = 1, ..., count, where the
// integer a stands for the number a / 2^64.
func Squares(a uint64, count int) []uint64 {
	x, y := uint64(0), uint64(0)
	points := make([]uint64, count)
	for i := range points {
		x, y = x+a, y+2*x+a
		points[i] = y
	}
	return points
}

// Fraction is the number (Hi 2^64 + Lo) / 2^128 of [0, 1).
type Fraction struct{ Hi, Lo uint64 }

// Fractional parts of sqrt 2 and pi to 128 binary places.
var (
	Root2 = Fraction{0x6a09e667f3bcc908, 0xb2fb1366ea957d3e}
	Pi    = Fraction{0x243f6a8885a308d3, 0x13198a2e03707344}
)

// Times returns m a mod 1 as a multiple of 2^-64.
func (a Fraction) Times(m uint64) uint64 {
	carry, _ := bits.Mul64(a.Lo, m)
	return a.Hi*m + carry
}

// Powers returns the points n^k a mod 1 for n = 1, ..., count. The number
// count^k must be less than 2^64.
func Powers(a Fraction, k, count int) []uint64 {
	points := make([]uint64, count)
	for i := range points {
		m := uint64(1)
		for range k {
			m *= uint64(i + 1)
		}
		points[i] = a.Times(m)
	}
	return points
}

// Discrepancy returns the star discrepancy of the points (alg:erg-discrepancy).
func Discrepancy(points []uint64) float64 {
	sorted := slices.Clone(points)
	slices.Sort(sorted)
	n, d := float64(len(sorted)), 0.0
	for i, p := range sorted {
		x := float64(p) / (1 << 64)
		d = max(d, float64(i+1)/n-x, x-float64(i)/n)
	}
	return d
}

// LeadingDigits returns the leading digits of b^(n^2) for n = 1, ..., count.
func LeadingDigits(b int64, count int) []int {
	base := big.NewInt(b)
	square := new(big.Int).Mul(base, base)
	odd := new(big.Int).Set(base) // b^(2n-1)
	p, scale, ten := big.NewInt(1), big.NewInt(1), big.NewInt(10)
	digits := make([]int, count)
	next, step := new(big.Int), new(big.Int)
	for i := range digits {
		p.Mul(p, odd) // b^(n^2)
		odd.Mul(odd, square)
		// Make scale the largest power of ten that is not larger than p.
		if gap := (p.BitLen() - scale.BitLen()) * 30102 / 100000; gap > 1 {
			scale.Mul(scale, step.Exp(ten, big.NewInt(int64(gap-1)), nil))
		}
		for next.Mul(scale, ten).Cmp(p) <= 0 {
			scale.Set(next)
		}
		digits[i] = int(step.Quo(p, scale).Int64())
	}
	return digits
}

// TrailingZeros returns the mean number of zeros at the end of the binary
// digits of 1, ..., count.
func TrailingZeros(count int) float64 {
	sum := 0
	for n := 1; n <= count; n++ {
		sum += bits.TrailingZeros(uint(n))
	}
	return float64(sum) / float64(count)
}

// AddOne is the odometer in base k on the first digits of a sequence.
func AddOne(x []int, k int) []int {
	y := slices.Clone(x)
	for i := range y {
		y[i]++
		if y[i] < k {
			break
		}
		y[i] = 0
	}
	return y
}

// BlockShares returns the shares of ones in the words A_i and B_i of
// eq:uqe-oxtoby for i = 0, ..., len(n).
func BlockShares(n []int64) (a, b []*big.Rat) {
	a, b = []*big.Rat{big.NewRat(0, 1)}, []*big.Rat{big.NewRat(1, 1)}
	mix := func(x, y *big.Rat, n int64) *big.Rat {
		s := new(big.Rat).Mul(x, big.NewRat(n, n+1))
		return s.Add(s, new(big.Rat).Mul(y, big.NewRat(1, n+1)))
	}
	for i, m := range n {
		a, b = append(a, mix(a[i], b[i], m)), append(b, mix(b[i], a[i], m))
	}
	return a, b
}
