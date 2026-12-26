// Package coding holds the programs of P5 Chapter 5: the test of Sardinas and
// Patterson, codes with given lengths, Huffman's lengths for D digits, and an
// arithmetic coder and decoder with integers of w bits and exact carries.
//
// All logarithms have the base 2, so all results are in bits.
package coding

import (
	"math"
	"math/big"
	"slices"
	"strings"
)

// region rests

// Rests returns the rests of the code in the order in which they are found,
// and true if no rest is a code word, so if the code is uniquely decodable.
func Rests(code []string) (rests []string, ok bool) {
	add := func(long, short string) { // the rest of long after short
		r, found := strings.CutPrefix(long, short)
		if found && r != "" && !slices.Contains(rests, r) {
			rests = append(rests, r)
		}
	}
	for _, c := range code {
		for _, d := range code {
			add(d, c)
		}
	}
	for i := 0; i < len(rests); i++ { // the list grows inside the loop
		for _, c := range code {
			add(c, rests[i])
			add(rests[i], c)
		}
	}
	for _, r := range rests {
		if slices.Contains(code, r) {
			return rests, false
		}
	}
	return rests, true
}

// endregion

// KraftSum returns the sum of the numbers D^(-l) over the given lengths.
func KraftSum(lengths []int, D int64) *big.Rat {
	s := new(big.Rat)
	for _, l := range lengths {
		q := new(big.Int).Exp(big.NewInt(D), big.NewInt(int64(l)), nil)
		s.Add(s, new(big.Rat).SetFrac(big.NewInt(1), q))
	}
	return s
}

// Words returns a prefix-free code with the given lengths over the digits
// 0, ..., D-1, for D at most 10. It returns nil if the sum of Kraft exceeds 1.
func Words(lengths []int, D int) []string {
	if KraftSum(lengths, int64(D)).Cmp(big.NewRat(1, 1)) > 0 {
		return nil
	}
	order := make([]int, len(lengths))
	for i := range order {
		order[i] = i
	}
	slices.SortStableFunc(order, func(i, j int) int { return lengths[i] - lengths[j] })
	words := make([]string, len(lengths))
	left, last := new(big.Int), 0 // the left end is left / D^last
	for _, i := range order {
		for ; last < lengths[i]; last++ {
			left.Mul(left, big.NewInt(int64(D)))
		}
		s := left.Text(D)
		words[i] = strings.Repeat("0", last-len(s)) + s
		left.Add(left, big.NewInt(1))
	}
	return words
}

// Huffman returns lengths of Huffman's code with D digits for the weights p,
// and the sum of the weights of the joined letters. Of equal weights it joins
// the letters that were made last if late is true, and first if it is false.
func Huffman(p []float64, D int, late bool) (lengths []int, joined float64) {
	type item struct {
		weight  float64
		number  int
		letters []int
	}
	if len(p) == 1 {
		return []int{1}, p[0]
	}
	var items []item
	for i, w := range p {
		items = append(items, item{w, i, []int{i}})
	}
	for (len(items)-1)%(D-1) != 0 { // the letters that fill the alphabet
		items = append(items, item{0, len(items), nil})
	}
	lengths = make([]int, len(p))
	for next := len(items); len(items) > 1; next++ {
		slices.SortFunc(items, func(a, b item) int {
			switch {
			case a.weight < b.weight:
				return -1
			case a.weight > b.weight:
				return 1
			case late:
				return b.number - a.number
			}
			return a.number - b.number
		})
		union := item{number: next}
		for _, x := range items[:D] {
			union.weight += x.weight
			union.letters = append(union.letters, x.letters...)
		}
		for _, i := range union.letters {
			lengths[i]++
		}
		joined += union.weight
		items = append(items[D:], union)
	}
	return lengths, joined
}

// Mean returns the mean of the lengths for the law p.
func Mean(p []float64, lengths []int) float64 {
	s := 0.0
	for i, w := range p {
		s += w * float64(lengths[i])
	}
	return s
}

// Entropy returns the entropy of the law p in bits.
func Entropy(p []float64) float64 {
	s := 0.0
	for _, w := range p {
		if w > 0 {
			s -= w * math.Log2(w)
		}
	}
	return s
}

// Shannon returns the lengths of the Shannon code of the law p.
func Shannon(p []float64) []int {
	l := make([]int, len(p))
	for i, w := range p {
		l[i] = int(math.Ceil(-math.Log2(w)))
	}
	return l
}

// Block returns the law of a block of n letters with the law p.
func Block(p []float64, n int) []float64 {
	q := []float64{1}
	for range n {
		var r []float64
		for _, a := range q {
			for _, b := range p {
				r = append(r, a*b)
			}
		}
		q = r
	}
	return q
}
