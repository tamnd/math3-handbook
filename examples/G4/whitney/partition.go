// Package whitney computes the examples of G4, Chapter 4: a smooth partition of unity on the circle from bump
// functions on three arcs (alg:pou-partition), the degree modulo 2 and the integer degree of a map of the circle by
// counting preimages of a value (alg:pou-degree), and the tangent directions of a trefoil knot, along which a
// projection to a plane is not an immersion.
package whitney

import "math"

// region partition

// Flat is the function g(t) = exp(-1/t) for t > 0 and 0 for t <= 0, smooth with all derivatives 0 at 0.
func Flat(t float64) float64 {
	if t <= 0 {
		return 0
	}
	return math.Exp(-1 / t)
}

// Step is the smooth step h(t) = g(t)/(g(t) + g(1 - t)): 0 for t <= 0, 1 for t >= 1, increasing in between.
func Step(t float64) float64 {
	a, b := Flat(t), Flat(1-t)
	return a / (a + b)
}

// AngleDist returns the angle in [0, pi] between the points of the circle with the angles s and t.
func AngleDist(s, t float64) float64 {
	d := math.Mod(math.Abs(s-t), 2*math.Pi)
	if d > math.Pi {
		d = 2*math.Pi - d
	}
	return d
}

// Arcs is a cover of the circle by open arcs of half-width W about the angles C, with bumps that are 1 within the
// angle R1 of their centre and 0 beyond the angle R2, where R1 < R2 < W.
type Arcs struct {
	C         []float64
	R1, R2, W float64
}

// Bump returns the bump beta_k(t) = h((R2^2 - d^2)/(R2^2 - R1^2)) of the arc k, with d the angle to its centre.
func (a Arcs) Bump(k int, t float64) float64 {
	d := AngleDist(t, a.C[k])
	return Step((a.R2*a.R2 - d*d) / (a.R2*a.R2 - a.R1*a.R1))
}

// Partition returns the values psi_k(t) = beta_k(t) / sum_j beta_j(t) of the partition of unity at the angle t.
func (a Arcs) Partition(t float64) []float64 {
	psi := make([]float64, len(a.C))
	sum := 0.0
	for k := range a.C {
		psi[k] = a.Bump(k, t)
		sum += psi[k]
	}
	for k := range psi {
		psi[k] /= sum
	}
	return psi
}

// Check evaluates the partition at m equally spaced angles. It returns the largest error |sum_k psi_k - 1| and
// whether each psi_k vanishes at the test angles at least R2 away from its centre, so outside its arc.
func (a Arcs) Check(m int) (maxErr float64, supportsOK bool) {
	supportsOK = true
	for i := 0; i < m; i++ {
		t := 2 * math.Pi * float64(i) / float64(m)
		psi := a.Partition(t)
		sum := 0.0
		for k, p := range psi {
			sum += p
			if AngleDist(t, a.C[k]) >= a.R2 && p != 0 {
				supportsOK = false
			}
		}
		maxErr = math.Max(maxErr, math.Abs(sum-1))
	}
	return maxErr, supportsOK
}

// ThreeArcs is the cover of the chapter: centres 0, 2pi/3, 4pi/3, with R1 = 1.1, R2 = 1.3 and W = 1.4.
func ThreeArcs() Arcs {
	return Arcs{C: []float64{0, 2 * math.Pi / 3, 4 * math.Pi / 3}, R1: 1.1, R2: 1.3, W: 1.4}
}

// endregion
