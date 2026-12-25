// Package entropy computes entropies of laws and of joint tables, and it
// makes a letter with a given law from fair coin flips.
package entropy

import (
	"math"
	"math/rand/v2"
)

// region entropy

// H is the entropy of the law p in bits. A letter with chance 0 adds nothing.
func H(p []float64) float64 {
	sum := 0.0
	for _, px := range p {
		if px > 0 {
			sum += px * math.Log2(1/px)
		}
	}
	return sum
}

// endregion

// Binary is the binary entropy function h(p).
func Binary(p float64) float64 { return H([]float64{p, 1 - p}) }

// Table is the joint law of X (the rows) and Y (the columns).
type Table [][]float64

// Rows is the law of X, and Columns is the law of Y.
func (t Table) Rows() []float64 {
	p := make([]float64, len(t))
	for x, row := range t {
		for _, pxy := range row {
			p[x] += pxy
		}
	}
	return p
}

func (t Table) Columns() []float64 {
	p := make([]float64, len(t[0]))
	for _, row := range t {
		for y, pxy := range row {
			p[y] += pxy
		}
	}
	return p
}

// Joint is H(X, Y).
func (t Table) Joint() float64 {
	sum := 0.0
	for _, row := range t {
		sum += H(row)
	}
	return sum
}

// GivenColumn is H(X | Y = y).
func (t Table) GivenColumn(y int) float64 {
	total := t.Columns()[y]
	q := make([]float64, len(t))
	for x, row := range t {
		q[x] = row[y] / total
	}
	return H(q)
}

// GivenColumns is H(X | Y), the mean of GivenColumn over the law of Y.
func (t Table) GivenColumns() float64 {
	sum := 0.0
	for y, py := range t.Columns() {
		if py > 0 {
			sum += py * t.GivenColumn(y)
		}
	}
	return sum
}

// region walk

// Walk makes a letter x with the chance w[x]/total, where total is the sum
// of the weights, and says how many fair flips it used.
func Walk(w []int, flip func() int) (letter, flips int) {
	total := 0
	rest := make([]int, len(w))
	for x := range w {
		total += w[x]
		rest[x] = w[x]
	}
	node := 0 // our place among the free nodes and leaves of this depth
	for depth := 0; ; depth++ {
		for x := range rest {
			if rest[x] >= total { // the digit of p(x) at this place is 1
				rest[x] -= total
				if node == 0 {
					return x, depth
				}
				node--
			}
			rest[x] *= 2
		}
		node = 2*node + flip()
	}
}

// endregion

// MeanFlips is the mean number of flips of Walk: the sum of k/2^k over the
// digits 1 of all the chances w[x]/total. It stops after 200 places.
func MeanFlips(w []int) float64 {
	total := 0
	for _, wx := range w {
		total += wx
	}
	mean := 0.0
	for _, rest := range w {
		weight := 1.0
		for k := range 200 {
			if rest >= total {
				rest -= total
				mean += float64(k) * weight
			}
			rest *= 2
			weight /= 2
		}
	}
	return mean
}

// region text

// Letters counts the letters a to z of a text. Capitals count as small
// letters, and all other signs are left out.
func Letters(text string) (count [26]int, total int) {
	for _, c := range text {
		if 'A' <= c && c <= 'Z' {
			c += 'a' - 'A'
		}
		if 'a' <= c && c <= 'z' {
			count[c-'a']++
			total++
		}
	}
	return count, total
}

// Sampled draws n independent letters with the law p, and returns the
// entropy of the frequencies in this sample.
func Sampled(p []float64, n int, rng *rand.Rand) float64 {
	freq := make([]float64, len(p))
	for range n {
		u, x := rng.Float64(), 0
		for x < len(p)-1 && u >= p[x] {
			u -= p[x]
			x++
		}
		freq[x] += 1 / float64(n)
	}
	return H(freq)
}

// endregion

// Address is the speech of Abraham Lincoln at Gettysburg, 19 November 1863.
const Address = `Four score and seven years ago our fathers brought forth on this
continent, a new nation, conceived in Liberty, and dedicated to the
proposition that all men are created equal.

Now we are engaged in a great civil war, testing whether that nation, or any
nation so conceived and so dedicated, can long endure. We are met on a great
battle-field of that war. We have come to dedicate a portion of that field, as
a final resting place for those who here gave their lives that that nation
might live. It is altogether fitting and proper that we should do this.

But, in a larger sense, we can not dedicate -- we can not consecrate -- we can
not hallow -- this ground. The brave men, living and dead, who struggled here,
have consecrated it, far above our poor power to add or detract. The world will
little note, nor long remember what we say here, but it can never forget what
they did here. It is for us the living, rather, to be dedicated here to the
unfinished work which they who fought here have thus far so nobly advanced. It
is rather for us to be here dedicated to the great task remaining before us --
that from these honored dead we take increased devotion to that cause for which
they gave the last full measure of devotion -- that we here highly resolve that
these dead shall not have died in vain -- that this nation, under God, shall
have a new birth of freedom -- and that government of the people, by the
people, for the people, shall not perish from the earth.`
