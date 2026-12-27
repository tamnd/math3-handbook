package polyhedra

import "math"

// Ellipsoid is the set of the points Z + Lu with |u| ≤ 1, that is, (x−Z)ᵀM⁻¹(x−Z) ≤ 1 with M = LLᵀ.
type Ellipsoid struct {
	Z []float64
	M [][]float64
}

// Ball returns the ball with center 0 and radius r in Rⁿ.
func Ball(n int, r float64) Ellipsoid {
	e := Ellipsoid{Z: make([]float64, n), M: make([][]float64, n)}
	for i := range e.M {
		e.M[i] = make([]float64, n)
		e.M[i][i] = r * r
	}
	return e
}

// Step returns the ellipsoid of one step: it contains the half {x : cx ≤ cZ} of e. The dimension is at least 2.
func (e Ellipsoid) Step(c []float64) Ellipsoid {
	// region ellipsoid-step
	n := float64(len(c))
	d, q := make([]float64, len(c)), 0.0 // d = Mc and q = cMc
	for i := range c {
		for j := range c {
			d[i] += e.M[i][j] * c[j]
		}
		q += c[i] * d[i]
	}
	next := Ball(len(c), 0)
	for i := range c {
		next.Z[i] = e.Z[i] - d[i]/((n+1)*math.Sqrt(q))
		for j := range c {
			next.M[i][j] = n * n / (n*n - 1) * (e.M[i][j] - 2/(n+1)*d[i]*d[j]/q)
		}
	}
	return next
	// endregion
}

// Area returns the area of an ellipsoid in the plane.
func (e Ellipsoid) Area() float64 {
	return math.Pi * math.Sqrt(e.M[0][0]*e.M[1][1]-e.M[0][1]*e.M[1][0])
}

// Cut is one step of a run: the ellipsoid and the number of the first row that its center violates, −1 at the end.
type Cut struct {
	E   Ellipsoid
	Row int
}

// Run starts the ellipsoid method for {x : a_i x ≤ b_i} at the ball of radius r and stops at a center in the set or
// after limit steps.
func Run(a [][]float64, b []float64, r float64, limit int) []Cut {
	e := Ball(len(a[0]), r)
	var out []Cut
	for {
		row := -1
		for i := range a {
			s := 0.0
			for j := range a[i] {
				s += a[i][j] * e.Z[j]
			}
			if s > b[i] {
				row = i
				break
			}
		}
		out = append(out, Cut{e, row})
		if row < 0 || len(out) > limit {
			return out
		}
		e = e.Step(a[row])
	}
}

// Factor returns the quotient of the volumes of one step in Rⁿ: (n/(n+1))·(n²/(n²−1))^((n−1)/2), and 1/2 for n = 1.
func Factor(n int) float64 {
	if n == 1 {
		return 0.5
	}
	m := float64(n)
	return m / (m + 1) * math.Pow(m*m/(m*m-1), (m-1)/2)
}

// StepBound returns the bound of the theorem on the ellipsoid method: at most this many steps for a set in a ball
// of radius R that contains a ball of radius r.
func StepBound(n int, R, r float64) int {
	return int(math.Floor(2 * float64(n) * float64(n+1) * math.Log(R/r)))
}
