// Package universal holds the programs of P5 Chapter 6: the estimator of
// Krichevsky and Trofimov, the parsing of Lempel and Ziv with its coder and
// decoder, a code for the integers, and the times back to a letter or a word.
//
// Letters are the numbers 0, ..., m-1. All logarithms have the base 2, so all
// lengths are in bits.
package universal

import (
	"math"
	"math/big"
	"math/bits"
	"strings"
)

// region estimator

// Estimate returns the product of the chances that the estimator gives to the
// bits of the word x, as an exact fraction.
func Estimate(x []int) *big.Rat {
	p := big.NewRat(1, 1)
	var seen [2]int64 // the numbers of zeros and ones so far
	for _, bit := range x {
		n := seen[0] + seen[1]
		p.Mul(p, big.NewRat(2*seen[bit]+1, 2*(n+1)))
		seen[bit]++
	}
	return p
}

// endregion

// Cost returns log 1/q(x) for the estimator with m letters that keeps one list
// of counts for each block of k letters before the next letter. The start value
// of each count is step. The first k letters use the shorter blocks.
func Cost(x []int, m, k int, step float64) float64 {
	counts := map[string][]int{}
	totals := map[string]int{}
	sum := 0.0
	for i, a := range x {
		past := key(x[max(0, i-k):i])
		c := counts[past]
		if c == nil {
			c = make([]int, m)
			counts[past] = c
		}
		sum -= math.Log2((float64(c[a]) + step) / (float64(totals[past]) + float64(m)*step))
		c[a]++
		totals[past]++
	}
	return sum
}

func key(w []int) string {
	var s strings.Builder
	for _, a := range w {
		s.WriteRune(rune(a))
	}
	return s.String()
}

// Regret returns the regret of the estimator for a word with a zeros and b
// ones, and the regret of the rule that starts each count with 1.
func Regret(a, b int) (half, one float64) {
	n := float64(a + b)
	best := 0.0 // n h(b/n)
	for _, k := range []float64{float64(a), float64(b)} {
		if k > 0 {
			best -= k * math.Log2(k/n)
		}
	}
	lg := func(x float64) float64 { v, _ := math.Lgamma(x); return v / math.Ln2 }
	fa, fb := float64(a), float64(b)
	half = lg(n+1) + math.Log2(math.Pi) - lg(fa+0.5) - lg(fb+0.5) - best
	one = lg(n+2) - lg(fa+1) - lg(fb+1) - best
	return half, one
}

// region parse

// Phrase is an old phrase, given by its number, and one new letter. The empty
// phrase has the number 0. The last phrase of a text can be an old phrase
// without a new letter, and then Letter is -1.
type Phrase struct{ Old, Letter int }

// Parse cuts the text x into phrases.
func Parse(x []int) []Phrase {
	type edge struct{ node, letter int }
	tree := map[edge]int{}
	var phrases []Phrase
	at := 0 // the number of the old phrase that we have read so far
	for _, a := range x {
		if next, ok := tree[edge{at, a}]; ok {
			at = next
			continue
		}
		phrases = append(phrases, Phrase{at, a})
		tree[edge{at, a}] = len(phrases)
		at = 0
	}
	if at > 0 {
		phrases = append(phrases, Phrase{at, -1})
	}
	return phrases
}

// endregion

// Lengths returns the lengths of the phrases.
func Lengths(phrases []Phrase) []int {
	l := make([]int, len(phrases)+1)
	for j, p := range phrases {
		l[j+1] = l[p.Old]
		if p.Letter >= 0 {
			l[j+1]++
		}
	}
	return l[1:]
}

// CeilLog returns the least whole number that is at least log k, for k >= 1.
func CeilLog(k int) int { return bits.Len(uint(k - 1)) }

// CodeLength returns the length of the code word for phrases over m letters.
func CodeLength(phrases []Phrase, m int) int {
	sum := 0
	for j, p := range phrases {
		sum += CeilLog(j + 1)
		if p.Letter >= 0 {
			sum += CeilLog(m)
		}
	}
	return sum
}

func number(out []byte, v, size int) []byte {
	for i := size - 1; i >= 0; i-- {
		out = append(out, byte(v>>i&1))
	}
	return out
}

// Encode returns the code word of the text x over m letters.
func Encode(x []int, m int) []byte {
	var out []byte
	for j, p := range Parse(x) {
		out = number(out, p.Old, CeilLog(j+1))
		if p.Letter >= 0 {
			out = number(out, p.Letter, CeilLog(m))
		}
	}
	return out
}

// region decode

// Decode reads the code word of a text with n letters over an alphabet of m
// letters. It returns the text and the number of the bits that it has read.
func Decode(in []byte, n, m int) ([]int, int) {
	read, x := 0, []int{}
	next := func(size int) (v int) {
		for ; size > 0; size-- {
			v = 2*v + int(in[read])
			read++
		}
		return v
	}
	starts, ends := []int{0}, []int{0} // phrase j is x[starts[j]:ends[j]]
	for len(x) < n {
		old := next(CeilLog(len(starts)))
		starts = append(starts, len(x))
		x = append(x, x[starts[old]:ends[old]]...)
		if len(x) < n {
			x = append(x, next(CeilLog(m)))
		}
		ends = append(ends, len(x))
	}
	return x, read
}

// endregion

// region integer

// Integer returns the code word of the integer k >= 1.
func Integer(k int) string {
	digits := func(v int) string { return new(big.Int).SetInt64(int64(v)).Text(2) }
	d := digits(k)
	e := digits(len(d))
	return strings.Repeat("0", len(e)-1) + e + d[1:]
}

// endregion

// ReadInteger reads one code word of Integer from the front of s. It returns
// the integer and the rest of s.
func ReadInteger(s string) (int, string) {
	z := strings.IndexByte(s, '1')
	value := func(t string) int {
		v, _ := new(big.Int).SetString(t, 2)
		return int(v.Int64())
	}
	size := value(s[z : 2*z+1])
	s = s[2*z+1:]
	return value("1" + s[:size-1]), s[size-1:]
}

// Returns lists, for each place of the letter a in x except the last one, the
// number of steps to the next place of a.
func Returns(x []int, a int) []int {
	last, r := -1, []int{}
	for i, b := range x {
		if b != a {
			continue
		}
		if last >= 0 {
			r = append(r, i-last)
		}
		last = i
	}
	return r
}

// Back returns the least r >= 1 such that the n letters from the place at on
// also stand r places earlier, or 0 if x has no such place.
func Back(x []int, at, n int) int {
	for r := 1; r <= at; r++ {
		same := true
		for i := at; i < at+n && same; i++ {
			same = x[i-r] == x[i]
		}
		if same {
			return r
		}
	}
	return 0
}

// Random is the generator SplitMix64. Its state is its seed at the start.
type Random uint64

// Next returns the next number in [0, 1).
func (g *Random) Next() float64 {
	*g += 0x9e3779b97f4a7c15
	z := uint64(*g)
	z = (z ^ z>>30) * 0xbf58476d1ce4e5b9
	z = (z ^ z>>27) * 0x94d049bb133111eb
	return float64((z^z>>31)>>11) / (1 << 53)
}

// Coin returns n bits, each of them 1 with the chance p.
func Coin(seed uint64, n int, p float64) []int {
	g := Random(seed)
	x := make([]int, n)
	for i := range x {
		if g.Next() < p {
			x[i] = 1
		}
	}
	return x
}

// Chain returns n letters of the stationary chain of Section 4.7. Its rows are
// (0.9, 0.1) and (0.4, 0.6), and its stationary law is (0.8, 0.2).
func Chain(seed uint64, n int) []int {
	g := Random(seed)
	one := [2]float64{0.1, 0.6}
	x := make([]int, n)
	chance := 0.2
	for i := range x {
		if g.Next() < chance {
			x[i] = 1
		}
		chance = one[x[i]]
	}
	return x
}
