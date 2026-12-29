package polyhedra

import "math"

// Ellipsoid is the set {x : (x - C)^T Q^{-1} (x - C) <= 1}, where Q is
// symmetric and positive definite.
type Ellipsoid struct {
	C []float64
	Q [][]float64
}

// Ball returns the ball of radius r about the origin of R^n.
func Ball(n int, r float64) Ellipsoid {
	e := Ellipsoid{C: make([]float64, n), Q: make([][]float64, n)}
	for i := range e.Q {
		e.Q[i] = make([]float64, n)
		e.Q[i][i] = r * r
	}
	return e
}

// region cut
// Cut returns the ellipsoid of the half-ellipsoid lemma that contains
// {x in E : <c, x> <= <c, C>}. For n = 1 it is the half itself.
func (e Ellipsoid) Cut(c []float64) Ellipsoid {
	n := len(e.C)
	qc := make([]float64, n)
	for i := range qc {
		for j := range c {
			qc[i] += e.Q[i][j] * c[j]
		}
	}
	s := 0.0
	for i := range c {
		s += c[i] * qc[i]
	}
	s = math.Sqrt(s)
	b := make([]float64, n)
	for i := range b {
		b[i] = qc[i] / s
	}
	f := Ellipsoid{C: make([]float64, n), Q: make([][]float64, n)}
	nf := float64(n)
	for i := range f.C {
		f.C[i] = e.C[i] - b[i]/(nf+1)
		f.Q[i] = make([]float64, n)
		for j := range f.Q[i] {
			if n == 1 {
				f.Q[i][j] = e.Q[i][j] / 4
			} else {
				f.Q[i][j] = nf * nf / (nf*nf - 1) * (e.Q[i][j] - 2/(nf+1)*b[i]*b[j])
			}
		}
	}
	return f
}

// endregion

// VolumeRatio returns vol(E')/vol(E) for the ellipsoid E' of Cut: 1/2 for
// n = 1, and n/(n+1) * (n^2/(n^2-1))^((n-1)/2) for n >= 2.
func VolumeRatio(n int) float64 {
	if n == 1 {
		return 0.5
	}
	nf := float64(n)
	return nf / (nf + 1) * math.Pow(nf*nf/(nf*nf-1), (nf-1)/2)
}

// region feasible
// Feasible runs the central-cut ellipsoid method on A x <= b from the ball of
// radius r about the origin, for at most maxSteps steps. A step cuts with the
// first row that the center violates. It returns the ellipsoids E_0, E_1, ...
// and ok = true when the last center satisfies all rows.
func Feasible(A [][]float64, b []float64, r float64, maxSteps int) ([]Ellipsoid, bool) {
	e := Ball(len(A[0]), r)
	trace := []Ellipsoid{e}
	for k := 0; k <= maxSteps; k++ {
		viol := -1
		for i, a := range A {
			s := 0.0
			for j := range a {
				s += a[j] * e.C[j]
			}
			if s > b[i] {
				viol = i
				break
			}
		}
		if viol < 0 {
			return trace, true
		}
		if k == maxSteps {
			break
		}
		e = e.Cut(A[viol])
		trace = append(trace, e)
	}
	return trace, false
}

// endregion
