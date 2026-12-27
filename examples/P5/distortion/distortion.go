// Package distortion holds the programs of P5 Chapter 11: the error of a
// random table, Blahut's iteration for the rate distortion function with a
// lower bound in each step, quantizers for a normal variable, and the mean
// error of a small table of words.
//
// A distortion function is a table d with one row for each source letter and
// one column for each answer. All logarithms have the base 2.
package distortion

import (
	"math"
	"math/bits"
	"math/rand/v2"
)

// H returns the binary entropy of p.
func H(p float64) float64 {
	if p <= 0 || p >= 1 {
		return 0
	}
	return -p*math.Log2(p) - (1-p)*math.Log2(1-p)
}

// TableError returns the mean distance of a word of n bits to the closest of
// 2^logM random words. It adds the chances (1 - V)^M, where V is the share of
// the words in a ball.
func TableError(n int, logM float64) float64 {
	top, _ := math.Lgamma(float64(n + 1))
	ball := math.Inf(-1) // ln V
	sum := 0.0
	for t := range n {
		a, _ := math.Lgamma(float64(t + 1))
		b, _ := math.Lgamma(float64(n - t + 1))
		term := top - a - b - float64(n)*math.Ln2
		// The terms grow up to the middle and fall after it.
		if ball > term {
			ball += math.Log1p(math.Exp(term - ball))
		} else {
			ball = term + math.Log1p(math.Exp(ball-term))
		}
		if ball >= 0 {
			break // V = 1 up to rounding
		}
		loss := ball // ln(-ln(1 - V)), which is close to ln V for small V
		if ball > -30 {
			loss = math.Log(-math.Log1p(-math.Exp(ball)))
		}
		sum += math.Exp(-math.Exp(logM*math.Ln2 + loss))
	}
	return sum
}

// region step

// Step returns the law after r in the iteration for the source p, the table d
// and the slope -s. It also returns F(r) and a lower bound for the least
// value of F.
func Step(p []float64, d [][]float64, s float64, r []float64) (next []float64, value, low float64) {
	c := make([]float64, len(r)) // the factors
	for x, row := range d {
		z := 0.0
		for a, w := range r {
			z += w * math.Exp2(-s*row[a])
		}
		value -= p[x] * math.Log2(z)
		for a := range r {
			c[a] += p[x] * math.Exp2(-s*row[a]) / z
		}
	}
	next = make([]float64, len(r))
	most := 0.0
	for a, w := range r {
		next[a] = w * c[a]
		most = max(most, c[a])
	}
	return next, value, value - math.Log2(most)
}

// endregion

// Solve starts with the uniform law and makes steps until the two bounds
// differ by at most tol. It returns the last law, a point of the curve for the
// slope -s, the value of F and the number of steps. The point is the
// mean distortion and the information of the channel that belongs to the law.
func Solve(p []float64, d [][]float64, s, tol float64) (r []float64, dist, info, value float64, steps int) {
	r = make([]float64, len(d[0]))
	for a := range r {
		r[a] = 1 / float64(len(r))
	}
	for ; ; steps++ {
		next, v, low := Step(p, d, s, r)
		if v-low <= tol {
			dist, info = Point(p, d, s, r)
			return r, dist, info, v, steps
		}
		r = next
	}
}

// Point returns the mean distortion and the mutual information of the channel
// that belongs to the law r and the slope -s.
func Point(p []float64, d [][]float64, s float64, r []float64) (dist, info float64) {
	out, _, _ := Step(p, d, s, r)
	for x, row := range d {
		z := 0.0
		for a, w := range r {
			z += w * math.Exp2(-s*row[a])
		}
		for a, w := range r {
			q := w * math.Exp2(-s*row[a]) / z
			if q > 0 {
				dist += p[x] * q * row[a]
				info += p[x] * q * math.Log2(q/out[a])
			}
		}
	}
	return dist, info
}

// Cell returns the chance of the interval from a to b under the standard
// normal law, the integral of x over it and the integral of x*x.
func Cell(a, b float64) (chance, first, second float64) {
	phi := func(x float64) float64 { return math.Exp(-x*x/2) / math.Sqrt(2*math.Pi) }
	edge := func(x float64) float64 {
		if math.IsInf(x, 0) {
			return 0
		}
		return x * phi(x)
	}
	if a > 0 { // far to the right erfc is exact, and a difference is not
		chance = (math.Erfc(a/math.Sqrt2) - math.Erfc(b/math.Sqrt2)) / 2
	} else {
		chance = (math.Erfc(-b/math.Sqrt2) - math.Erfc(-a/math.Sqrt2)) / 2
	}
	return chance, phi(a) - phi(b), chance + edge(a) - edge(b)
}

// Grid rounds a standard normal variable to the middle of its cell in a grid
// with the given width; 0 is an edge of the grid. It returns the entropy of
// the cell number and the mean squared error.
func Grid(width float64) (entropy, err float64) {
	for k := 0; float64(k)*width < 12; k++ {
		a := float64(k) * width
		p, m, s := Cell(a, a+width)
		if p <= 0 {
			break
		}
		c := a + width/2
		entropy -= 2 * p * math.Log2(p) // the cells come in pairs
		err += 2 * (s - 2*c*m + c*c*p)
	}
	return entropy, err
}

// Loss returns the number of bits that a rate loses against the bound for a
// standard normal variable at the same squared error.
func Loss(rate, err float64) float64 { return rate + math.Log2(err)/2 }

// Lloyd takes increasing points and gives each its cell, the numbers that are
// closest to it. It returns the means of the cells under the standard normal
// law and the mean squared error of the old points.
func Lloyd(points []float64) (next []float64, err float64) {
	next = make([]float64, len(points))
	a := math.Inf(-1)
	for i, c := range points {
		b := math.Inf(1)
		if i+1 < len(points) {
			b = (c + points[i+1]) / 2
		}
		p, m, s := Cell(a, b)
		err += s - 2*c*m + c*c*p
		next[i] = c // an empty cell keeps its point
		if p > 0 {
			next[i] = m / p
		}
		a = b
	}
	return next, err
}

// Random returns m words of n fair bits.
func Random(r *rand.Rand, n, m int) []uint {
	t := make([]uint, m)
	for i := range t {
		t[i] = r.UintN(1 << n)
	}
	return t
}

// Span returns all sums modulo 2 of the given words.
func Span(basis ...uint) []uint {
	t := []uint{0}
	for _, b := range basis {
		for _, w := range t {
			t = append(t, w^b)
		}
	}
	return t
}

// MeanError returns the mean share of wrong bits if each word of n bits is
// replaced by the closest word of the table.
func MeanError(n int, table []uint) float64 {
	sum := 0
	for v := range uint(1) << n {
		best := n
		for _, w := range table {
			best = min(best, bits.OnesCount(v^w))
		}
		sum += best
	}
	return float64(sum) / float64(n) / float64(uint(1)<<n)
}
