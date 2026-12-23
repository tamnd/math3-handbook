// Package entropy computes the examples of N16 Chapter 8: the entropy of
// probability vectors and Markov shifts, the Parry measure of a subshift of
// finite type, and three estimates of the entropy from one sequence, by
// blocks (alg:kse-block-entropy), by return times, and by the phrases of
// Lempel and Ziv (alg:kse-lempel-ziv). All entropies are in nats.
package entropy

import (
	"math"
	"math/rand/v2"
	"sort"
)

// H returns the entropy of the probability vector p.
func H(p ...float64) float64 {
	h := 0.0
	for _, t := range p {
		if t > 0 {
			h -= t * math.Log(t)
		}
	}
	return h
}

// Bits turns nats into bits.
func Bits(h float64) float64 { return h / math.Ln2 }

// Rate returns the entropy of the Markov shift with the stationary vector pi
// and the matrix p.
func Rate(pi []float64, p [][]float64) float64 {
	h := 0.0
	for i, row := range p {
		h += pi[i] * H(row...)
	}
	return h
}

// WordEntropy returns the entropy of the words of length n of the Markov
// shift, as a sum over all words.
func WordEntropy(pi []float64, p [][]float64, n int) float64 {
	h := 0.0
	var visit func(last, length int, m float64)
	visit = func(last, length int, m float64) {
		if m == 0 {
			return
		}
		if length == n {
			h -= m * math.Log(m)
			return
		}
		for j, t := range p[last] {
			visit(j, length+1, m*t)
		}
	}
	for i, t := range pi {
		visit(i, 1, t)
	}
	return h
}

// Markov returns n symbols of the Markov shift, started with the law pi.
func Markov(pi []float64, p [][]float64, n int, rng *rand.Rand) []byte {
	draw := func(law []float64) byte {
		u := rng.Float64()
		for i, t := range law {
			if u -= t; u < 0 {
				return byte(i)
			}
		}
		return byte(len(law) - 1)
	}
	x := make([]byte, n)
	x[0] = draw(pi)
	for i := 1; i < n; i++ {
		x[i] = draw(p[x[i-1]])
	}
	return x
}

// region block

// BlockEntropy returns the entropy of the frequencies of the words of
// length n in the sequence x.
func BlockEntropy(x []byte, n int) float64 {
	count := map[string]int{}
	total := len(x) - n + 1
	for i := range total {
		count[string(x[i:i+n])]++
	}
	h := 0.0
	for _, c := range count {
		h -= float64(c) * math.Log(float64(c)/float64(total))
	}
	return h / float64(total)
}

// endregion

// ReturnTimes returns, for each start i < starts, the least r >= 1 such that
// the word of length n at the place i comes again at the place i + r. The
// value is 0 if it does not come again in x.
func ReturnTimes(x []byte, n, starts int) []int {
	next := map[string]int{}
	times := make([]int, starts)
	for i := len(x) - n; i >= 0; i-- {
		w := string(x[i : i+n])
		if j, ok := next[w]; ok && i < starts {
			times[i] = j - i
		}
		next[w] = i
	}
	return times
}

// ReturnRate returns the mean of (log R_n)/n over the starts with a return
// in x, and the number of the starts without one.
func ReturnRate(x []byte, n, starts int) (rate float64, missing int) {
	sum := 0.0
	for _, r := range ReturnTimes(x, n, starts) {
		if r == 0 {
			missing++
		} else {
			sum += math.Log(float64(r))
		}
	}
	return sum / float64(n*(starts-missing)), missing
}

// region phrases

// Phrases returns the number of phrases of x. Each phrase is the shortest
// word that was not a phrase before.
func Phrases(x []byte) int {
	type step struct {
		phrase int
		symbol byte
	}
	number := map[step]int{}
	at, count := 0, 0
	for _, s := range x {
		next := number[step{at, s}]
		if next == 0 {
			count++
			number[step{at, s}] = count
		}
		at = next
	}
	if at != 0 {
		count++
	}
	return count
}

// endregion

// LempelZiv returns the estimate (c log c)/N from the c phrases of the N
// symbols of x.
func LempelZiv(x []byte) float64 {
	c := float64(Phrases(x))
	return c * math.Log(c) / float64(len(x))
}

// Parry returns the Perron value of the irreducible 0-1 matrix a, and the
// matrix and the stationary vector of its Parry measure.
func Parry(a [][]int) (lambda float64, p [][]float64, pi []float64) {
	k := len(a)
	r, l := make([]float64, k), make([]float64, k)
	for i := range k {
		r[i], l[i] = 1, 1
	}
	// Powers of a + 1 converge for each irreducible matrix a.
	for range 2000 {
		nr, nl := make([]float64, k), make([]float64, k)
		sr, sl := 0.0, 0.0
		for i := range k {
			nr[i], nl[i] = r[i], l[i]
			for j := range k {
				nr[i] += float64(a[i][j]) * r[j]
				nl[i] += float64(a[j][i]) * l[j]
			}
			sr, sl = sr+nr[i], sl+nl[i]
		}
		old := 0.0
		for i := range k {
			old += r[i]
		}
		lambda = sr/old - 1
		for i := range k {
			r[i], l[i] = nr[i]/sr, nl[i]/sl
		}
	}
	p, pi = make([][]float64, k), make([]float64, k)
	mass := 0.0
	for i := range k {
		p[i] = make([]float64, k)
		for j := range k {
			p[i][j] = float64(a[i][j]) * r[j] / (lambda * r[i])
		}
		pi[i] = l[i] * r[i]
		mass += pi[i]
	}
	for i := range k {
		pi[i] /= mass
	}
	return lambda, p, pi
}

// WordsFor returns the least number of words of length n of a coin that shows
// 1 with the probability p < 1/2, such that these words have the given mass.
func WordsFor(p, mass float64, n int) float64 {
	words, have, c := 0.0, 0.0, 1.0
	for j := 0; j <= n; j++ {
		one := math.Exp(float64(j)*math.Log(p) + float64(n-j)*math.Log1p(-p))
		if have+c*one >= mass {
			return words + math.Ceil((mass-have)/one)
		}
		have += c * one
		words += c
		c = c * float64(n-j) / float64(j+1)
	}
	return words
}

// RotationWords returns the number of words of length n of the rotation by a
// for the partition of the circle at 0 and 1 - a, by the count of the cells.
func RotationWords(a float64, n int) int {
	cuts := []float64{}
	for j := 0; j <= n; j++ {
		t := -float64(j) * a
		cuts = append(cuts, t-math.Floor(t))
	}
	sort.Float64s(cuts)
	words := map[string]bool{}
	for i, t := range cuts {
		end := 1.0
		if i+1 < len(cuts) {
			end = cuts[i+1]
		}
		x := (t + end) / 2
		w := make([]byte, n)
		for j := range w {
			y := x + float64(j)*a
			if y-math.Floor(y) >= 1-a {
				w[j] = 1
			}
		}
		words[string(w)] = true
	}
	return len(words)
}
