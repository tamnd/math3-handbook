// Package networks holds the programs of P5 Chapter 12: the pentagon of a
// channel with two senders, convex hulls of pairs of rates, and the rates of
// superposition codes for two receivers.
//
// All logarithms have the base 2, so rates are in bits for each step.
package networks

import (
	"math"
	"slices"
)

// Entropy returns the entropy of the law p in bits.
func Entropy(p []float64) float64 {
	h := 0.0
	for _, q := range p {
		if q > 0 {
			h -= q * math.Log2(q)
		}
	}
	return h
}

// H returns the binary entropy of p.
func H(p float64) float64 { return Entropy([]float64{p, 1 - p}) }

// Star returns a*b, the noise of two binary symmetric channels in a row.
func Star(a, b float64) float64 { return a*(1-b) + (1-a)*b }

// Capacity returns log(1 + t) / 2.
func Capacity(t float64) float64 { return math.Log2(1+t) / 2 }

// region bounds

// Bounds returns the numbers a, b and c of the channel w for independent
// inputs with the laws p1 and p2. Here w[x1][x2][y] is the chance of y.
func Bounds(w [][][]float64, p1, p2 []float64) (a, b, c float64) {
	size := len(w[0][0])
	out := make([]float64, size) // the law of Y
	given2 := make([][]float64, len(p2))
	for x2 := range p2 {
		given2[x2] = make([]float64, size)
	}
	var h1, h2, h12 float64 // H(Y|X1), H(Y|X2), H(Y|X1,X2)
	for x1, q1 := range p1 {
		given1 := make([]float64, size)
		for x2, q2 := range p2 {
			for y, v := range w[x1][x2] {
				given1[y] += q2 * v
				given2[x2][y] += q1 * v
				out[y] += q1 * q2 * v
			}
			h12 += q1 * q2 * Entropy(w[x1][x2])
		}
		h1 += q1 * Entropy(given1)
	}
	for x2, q2 := range p2 {
		h2 += q2 * Entropy(given2[x2])
	}
	return h2 - h12, h1 - h12, Entropy(out) - h12
}

// endregion

// Point is a pair of rates.
type Point struct{ R1, R2 float64 }

// Corners returns the five corners of the pentagon with the bounds a, b, c.
func Corners(a, b, c float64) []Point {
	return []Point{{0, 0}, {a, 0}, {a, c - a}, {c - b, b}, {0, b}}
}

// Hull returns the corners of the convex hull, against the clock, from the
// point with the least R1.
func Hull(points []Point) []Point {
	p := slices.Clone(points)
	slices.SortFunc(p, func(s, t Point) int {
		if s.R1 != t.R1 {
			if s.R1 < t.R1 {
				return -1
			}
			return 1
		}
		if s.R2 < t.R2 {
			return -1
		}
		if s.R2 > t.R2 {
			return 1
		}
		return 0
	})
	p = slices.Compact(p)
	if len(p) < 3 {
		return p
	}
	half := func(p []Point) []Point {
		var h []Point
		for _, q := range p {
			for len(h) > 1 && turn(h[len(h)-2], h[len(h)-1], q) <= 1e-12 {
				h = h[:len(h)-1]
			}
			h = append(h, q)
		}
		return h[:len(h)-1]
	}
	low := half(p)
	slices.Reverse(p)
	return append(low, half(p)...)
}

// turn is positive if the way from a to b to c turns to the left.
func turn(a, b, c Point) float64 {
	return (b.R1-a.R1)*(c.R2-a.R2) - (b.R2-a.R2)*(c.R1-a.R1)
}

// Reach returns the largest u*R1 + v*R2 on the points.
func Reach(points []Point, u, v float64) float64 {
	best := math.Inf(-1)
	for _, p := range points {
		best = max(best, u*p.R1+v*p.R2)
	}
	return best
}

// Region returns the hull of the pentagons of a channel with two input bits,
// for all pairs of laws on a grid with m steps.
func Region(w [][][]float64, m int) []Point {
	var all []Point
	for i := range m + 1 {
		for j := range m + 1 {
			s, t := float64(i)/float64(m), float64(j)/float64(m)
			a, b, c := Bounds(w, []float64{1 - s, s}, []float64{1 - t, t})
			all = append(all, Corners(a, b, c)...)
		}
	}
	return Hull(all)
}

// Clouds returns the rates of superposition codes with clouds of the radius
// beta, for binary symmetric channels with the noises p1 and p2.
func Clouds(beta, p1, p2 float64) Point {
	return Point{H(Star(beta, p1)) - H(p1), 1 - H(Star(beta, p2))}
}

// Split returns the rates of two normal receivers with the noise powers n1
// and n2, if the near one gets the part alpha of the power p.
func Split(alpha, p, n1, n2 float64) Point {
	return Point{Capacity(alpha * p / n1), Capacity((1 - alpha) * p / (alpha*p + n2))}
}

// region search

// Search returns the hull of the rates of superposition codes with two
// clouds. The strong channel loses a 1 with the chance e, and the weak one is
// binary symmetric with the noise p. In the two clouds the letter 1 has the
// chances s and t, and the second cloud has the weight u/m.
func Search(e, p float64, m int) []Point {
	strong := make([]float64, m+1) // I(X;Y) if 1 has the chance i/m
	for i := range strong {
		x := float64(i) / float64(m)
		strong[i] = H(x*(1-e)) - x*H(e)
	}
	all := []Point{{0, 0}}
	for i := range m + 1 {
		for j := i; j <= m; j++ {
			s, t := float64(i)/float64(m), float64(j)/float64(m)
			for k := range m + 1 {
				u := float64(k) / float64(m)
				r1 := (1-u)*strong[i] + u*strong[j]
				r2 := H(Star((1-u)*s+u*t, p)) - (1-u)*H(Star(s, p)) - u*H(Star(t, p))
				all = append(all, Point{r1, r2}, Point{0, r2})
			}
		}
	}
	return Hull(all)
}

// endregion

// Largest returns the largest R1 of a point of the hull with the given R2,
// or 0 if there is none.
func Largest(hull []Point, r2 float64) float64 {
	best := 0.0
	for i, p := range hull {
		q := hull[(i+1)%len(hull)]
		if p.R2 > q.R2 {
			p, q = q, p
		}
		if r2 < p.R2 || r2 > q.R2 {
			continue
		}
		if p.R2 == q.R2 {
			best = max(best, p.R1, q.R1)
			continue
		}
		t := (r2 - p.R2) / (q.R2 - p.R2)
		best = max(best, (1-t)*p.R1+t*q.R1)
	}
	return best
}

// Feedback runs the scheme for the adder with feedback on two words of bits.
// It returns the number of places with the sum 1 and the number of all steps,
// if log 3 bits go through each step of the second part.
func Feedback(a, b []int) (ones, steps int) {
	for i := range a {
		if a[i]+b[i] == 1 {
			ones++
		}
	}
	return ones, len(a) + int(math.Ceil(float64(ones)/math.Log2(3)))
}
